"""List what a reader would trip on in a draft. It lists places; a person decides.

usage: python check_text.py DRAFT [--base OLD] [--pack pack.md]
       python check_text.py pack.md      the pack alone: is its prose a quarter of the full text
       DRAFT and OLD: .docx, .qmd (includes are followed) or .md
  --base  the author's version. Only sentences that are not in it are searched
          for words, because the author's own words are left alone.
  --pack  takes the target length and the object limit from the pack's header, and
          compares questions and headings with the pack's two tables.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from manuscript import length, read, sentences, source, warn_missing  # noqa: E402

WORDS = [
    (r"從圖 ?\d+ ?可見|圖 ?\d+ ?呈現了|一目了然|相當直覺|不言而喻", "空話，直接說看到什麼"),
    (r"值得注意的是|接下來不妨|讓我們|不難發現", "旁白，刪掉"),
    (r"方面，", "標籤式開頭，直接說主張"),
    (r"進行|予以|加以", "直接用動詞"),
    (r"視為|藉由|係因|唯獨|惟(?=[，有獨])|亦(?!即)", "太文言，換成平常的字"),
    (r"賣點|驗收|說明書|腳手架|濃縮包|kill leaf", "構思用語，不進正文"),
    (r"如前所述|上述|前述|第[一二三四五六七八九十\d]+節", "指到別處，改成直接重講"),
    (r"\b(delve|crucial|leverag\w+|underscor\w+|testament|landscape|nuanced)\b", "machine-text word"),
    (r"，(?:而)?不是[^，。]{1,20}。?$|, not [^,.]{1,40}\.?$", "「……，不是 Y」的句尾，一節最多一次"),
    (r"It (can be seen|is worth noting) that|as noted above", "empty opener"),
]
NUM = r"(?:one|two|three|four|five|six|seven|eight|nine|ten|[\d.,]+ ?%?)"
SIZE = (r"[一二兩三四五六七八九十\d.]+ ?倍|(?<!第)[一二兩三四五六七八九十]成(?!分(?!數)|不變|長(?!者|輩)|員(?!工)|績)|分之[一二三四]|一半|過半|大多|多半|多數|幾乎|(?<!越)接近|相近|差不多"
        r"|都在[^，。]{0,14}(?:以內|之內|以上|以下)|(?:不到|不超過|超過|至少|最多) ?[\d.]+|遠[高低大小多少]於|全部|逐漸|明顯"
        r"|\b(?:twice|half|most|nearly|almost|close to|gradually|all of the|thirds?|quarters?|fifths?)\b"
        rf"|\b{NUM} in (?:every )?{NUM}\b|\b(?:fewer|less|more|lower|higher) than (?:about )?{NUM}|\bat (?:least|most) {NUM}"
        rf"|\bbetween {NUM} and {NUM}|\b(?:much|far) (?:more|less|fewer|higher|lower|larger|smaller|wider|narrower)\b")


def strip_cites(text):
    """Without math, and without brackets, where APA citations use semicolons."""
    text = re.sub(r"\$[^$]+\$", "x", text)
    while True:
        shorter = re.sub(r"[（(\[][^（()）\[\]]*[）)\]]", "", text)
        if shorter == text:
            return text
        text = shorter


END = r"參考文獻|References|附錄|Appendi"


def option(name):
    if name not in sys.argv:
        return None
    value = (sys.argv + [""])[sys.argv.index(name) + 1]
    if not value or not Path(value).is_file():
        sys.exit(f"✗ {name} 後面要接一個存在的檔案")
    return value


def pack_limits(path):
    """Target length, object limit, and the labels the pack puts in the appendix."""
    text = Path(path).read_text(encoding="utf-8-sig")
    head = re.split(r"(?m)^## ", text)[0]

    def number(names):
        m = re.search(rf"(?:{names})[：:][^\d\n　]*(\d[\d,]*)", head)
        return int(m.group(1).replace(",", "")) if m else None

    apart = set(re.findall(r"(?mi)^\|\s*`?((?:fig|tbl)-[\w-]+)`?\s*\|[^|\n]*\|[^|\n]*\|\s*(?:附錄|appendix)", text))
    rule = re.search(r"(?:可以反覆講的一句主張|The one claim to repeat)[：:][ \t]*([^\n]*)", head)
    return number("全文目標字數|Target length"), number("圖表上限|Object limit"), apart, rule.group(1).strip() if rule else ""


def bare(text):
    """Wording only: no numbering, marks, spaces or capitals."""
    text = re.sub(r"^\W*(?:RQ\s*\d+|[\d.]+(?=\s)|[一二三四五六七八九十]+、)\W*", "", re.sub(r"[*`_]", "", text))
    return re.sub(r"[\W_]+", "", text).lower()


def pack_tables(path):
    """Questions, and headings in order, from the two tables before the abstract, known by their first columns."""
    asked, heads = [], []
    text = re.sub(r"(?s)<!--.*?-->", "", Path(path).read_text(encoding="utf-8-sig"))
    text = re.split(r"(?m)^#+ *(?:摘要|Abstract|Setup)", text)[0]
    for table in re.findall(r"(?:^\|.*(?:\n|$))+", text, re.M):
        rows = [[c.strip() for c in re.split(r"(?<!\\)\|", x.strip().strip("|"))] for x in table.splitlines()]
        if re.match(r"H2\b", rows[0][0]):
            for r in rows[2:]:
                heads += [c for c in r[:2] if bare(c) and bare(c) not in map(bare, heads)]
        elif re.match(r"研究問題|主張|.*\b(?:[Qq]uestion|[Cc]laim)", rows[0][0]):
            asked += [r[0] for r in rows[2:] if r[0]]
    return asked, heads


def pack_alone(path, blocks):
    """The prose of the pack, abstract to Remark, against a quarter of the full text. The tables are not counted."""
    target, limit = pack_limits(path)[:2]
    asked, heads = pack_tables(path)
    total, inside = 0, False
    for b in blocks:
        if b.kind == "heading" and b.level == 2:
            inside = bool(re.match(r"摘要|Abstract|Setup|Studies|Remark", b.text))
        elif b.kind == "text" and inside:
            total += length(b.text)
    every = " ".join(b.text for b in blocks if b.kind == "text")
    zh = len(re.findall(r"[\u3400-\u9fff]", every)) > len(re.findall(r"[A-Za-z]{2,}", every))
    unit, most = ("字", 4000) if zh else ("詞", 2000)
    print(f"濃縮包的散文 {total} {unit}（摘要到 Remark，兩張表和公式不算）")
    if not target:
        print("  ✗ 沒有填全文目標字數，算不出四分之一")
    aim = min(target / 4, most) if target else most
    if target:
        print(f"  全文目標 {target}，四分之一是 {round(target / 4)}，上限 {most}")
    if total > aim * 1.1:
        print(f"  ✗ 太長，要刪掉約 {round(total - aim)} {unit}")
    elif target and total < aim * 0.8:
        print("  △ 不到四分之一，看看有沒有漏掉理由、條件或限制")
    elif target:
        print("  ✓ 長度可以")
    print(f"  研究問題或主張 {len(asked)} 個，標題 {len(heads)} 個" + ("" if asked and heads else "  ✗ 最上面缺一張表"))


def pack_followed(path, blocks):
    asked, heads = pack_tables(path)
    if not asked or not heads:
        print("\n  ✗ 濃縮包最上面缺「" + ("章節與葉子" if asked else "研究問題與答案") + "」那張表，或表頭不同，沒有核對")
        return
    print("\n和濃縮包的兩張表比")
    text = bare(" ".join(b.text for b in blocks if b.kind == "text"))
    for q in asked:
        if bare(q) not in text:
            print(f"  ✗ 問題的字句不同或沒有寫：{q[:60]}")
    fixed = [bare(h) for h in heads]
    here = [b.text for b in blocks if b.kind == "heading"]
    mine = [bare(h) for h in here]
    for h in heads:
        if bare(h) not in mine and not re.match(r"摘要|Abstract|附錄|Appendi", h):
            print(f"  ✗ 少了標題，或字不同：{h}")
    for h in here[1:] if here and blocks and next(b for b in blocks if b.kind == "heading").level == 1 and bare(here[0]) not in fixed else here:
        if bare(h) not in fixed and not re.match(r"摘要|Abstract|" + END, h):
            print(f"  ✗ 表裡沒有的標題：{h}")
    order = [h for h in dict.fromkeys(mine) if h in fixed]
    if order != [h for h in fixed if h in order]:
        print("  ✗ 標題的順序和表不同")
    print(f"  問題 {sum(bare(q) in text for q in asked)}/{len(asked)}，標題 {len(order)}/{len(heads)}；葉子有沒有放對節，用眼睛看")


def objects(path, blocks):
    """Returns (objects in the order they are numbered, order of first mention)."""
    raw = source(path)
    raw = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
    made = re.findall(r"\{(?:[^{}]*\s)?#((?:fig|tbl)-[\w-]+)|(?:#|//|%%)\|\s*label:\s*[\"']?((?:fig|tbl)-[\w-]+)", raw)
    if made:
        made = list(dict.fromkeys(a or b for a, b in made))
        said = list(dict.fromkeys(re.findall(r"@((?:fig|tbl)-[\w-]*\w)", raw)))
        return made, said
    said, made = [], []
    names = {"圖": "圖", "表": "表", "Figure": "圖", "Table": "表"}
    for b in blocks:
        cap = re.match(r"\**(圖|表|Figure|Table)\s*(\d+)\**(?=$|[.。：:]|\s+(?![\sa-z]))", b.text)
        if b.kind in {"text", "caption"} and cap and length(b.text) < 40 and not b.text.endswith("。"):
            made.append(names[cap.group(1)] + cap.group(2))
        elif b.kind == "text":
            said += [names[k] + n for k, n in re.findall(r"((?<![地附])圖|(?<![量代報附列])表|Figure|Table)\s*(\d+)", b.text)]
    key = lambda x: (x[0], int(x[1:]))
    return sorted(set(made), key=key), list(dict.fromkeys(said))


# Quarto's own cross-references, and names often given to added ones, are not citations
KEY = (r"(?<![\w.])@(?!(?:fig|tbl|eq|sec|lst|alg|code|apx|app|thm|lem|cor|prp|cnj|def|exm|exr|sol|rem|tip|nte|wrn|imp|cau)-)"
       r"\w+(?:[:.#$%&+?<>~/-]+\w+)*")
YEAR = r"(?:19|20)\d\d[a-z]?(?=[,;，；)）])"
NAME = r"([\u3400-\u9fff]{1,2}|[^\W\d_\u3400-\u9fff][\w-]*)(?:['’]s)?(?:,? et al\.?| ?等人?)?[\s,，(（\[\]]*$"


def cited(text, keys):
    """The work behind each mention. Without citation keys a work is the year and
    the name next to it, the same in "(A & B, 2020)" and "A and B (2020)"."""
    if keys:
        return re.findall(KEY, text)
    out, name, end = [], "", 0
    for m in re.finditer(YEAR, text):
        near = re.search(NAME, text[max(end, m.start() - 60):m.start()])
        name = near.group(1) if near else name  # "(A, 2019, 2020)" is two works
        out.append((name, m.group(0)))
        end = m.end()
    return out


def shape(path, blocks):
    """Size of sentences and paragraphs, and works cited, beside those of English articles."""
    keys = any(re.search(KEY, b.text) for b in blocks if b.kind == "text")
    body, part = [], None
    for b in blocks:
        if b.kind == "heading" and b.level == 1:
            if re.match(END, b.text):
                break
            part = b.text
        elif b.kind == "text" and part and length(b.text) >= 25:
            body.append((part, b.text))
    if not body:
        return
    every = " ".join(t for _, t in body)
    zh = len(re.findall(r"[\u3400-\u9fff]", every)) > len(re.findall(r"[A-Za-z]{2,}", every))
    unit = "字" if zh else "詞"
    middle = lambda v: sorted(v)[len(v) // 2]
    s = [n for _, t in body for n in map(length, sentences(strip_cites(t))) if n > 3]
    p = [length(strip_cites(t)) for _, t in body]
    print("\n大小（只是描述，沒有標準值）")
    print(f"  句長中位數 {middle(s)} {unit}")
    print(f"  超過 {50 if zh else 35} {unit}的句子 {100 * sum(n > (50 if zh else 35) for n in s) / len(s):.0f}%")
    print(f"  段長中位數 {middle(p)} {unit}；每段 {len(s) / len(p):.1f} 句")
    for name in dict.fromkeys(q for q, _ in body):
        text = " ".join(t for q, t in body if q == name)
        found = cited(text, keys)
        works = len(set(found))
        print(f"  {name}：引用 {len(found)} 次（同一篇重複也算），每千{unit} {1000 * len(found) / length(text):.0f} 次；文獻 {works} 篇")
    if not keys:
        print("  △ 稿子沒有引用代碼，篇數是用作者和年份估的")


def main():
    if len(sys.argv) < 2 or sys.argv[1].startswith("--"):
        sys.exit(__doc__)
    path, base = sys.argv[1], option("--base")
    blocks = read(path)
    old_blocks = read(base) if base else []
    warn_missing(Path(path).name, blocks)
    if any(b.kind == "heading" and b.level == 1 and re.match(r"濃縮包|Pack\b", b.text) for b in blocks):
        return pack_alone(path, blocks)
    warn_missing(Path(base).name if base else "", old_blocks)
    known = {s for b in old_blocks for s in sentences(b.text)}
    target, limit, apart, rule = pack_limits(option("--pack")) if option("--pack") else (None, None, set(), "")

    # Length, up to the reference list
    total, part, parts = 0, "（標題之前）", {}
    for b in blocks:
        if b.kind == "heading" and b.level == 1:
            if re.match(END, b.text):
                break
            part = b.text
        elif b.kind == "text":
            parts[part] = parts.get(part, 0) + length(b.text)
    total = sum(parts.values())
    print("字數（不含圖表和它的標題與註、公式、文獻；數字與英文一個詞算一字；qmd 的引用沒有算作者姓名，Word 會多一點）")
    for name, n in parts.items():
        print(f"  {n:>6}  {name}")
    print(f"  {total:>6}  合計" + (f"，目標 {target}（{100 * total / target:.0f}%）" if target else ""))

    if base:
        old = 0
        for b in old_blocks:
            if b.kind == "heading" and b.level == 1 and re.match(END, b.text):
                break
            old += length(b.text) if b.kind == "text" else 0
        print(f"  {total - old:>+6}  和前一版比" + ("（已經到目標字數，改完不要比較長）" if target and total >= target else ""))
    notes = sum(b.kind == "footnote" for b in blocks)
    if notes:
        print(f"  △ Word 註腳 {notes} 個，沒有算進字數，用詞也沒有檢查")
    if option("--pack") and not target:
        print("  △ 濃縮包沒有填全文目標字數")

    shape(path, blocks)
    if option("--pack"):
        pack_followed(option("--pack"), blocks)

    made, said = objects(path, blocks)
    made, said = ([x for x in xs if x not in apart] for xs in (made, said))
    print(f"\n正文圖表 {len(made)} 個" + (f"，上限 {limit}" if limit else "")
          + ("" if option("--pack") or not source(path) else "（沒有給 --pack，附錄的也算在內）"))
    if not made and re.search(r"(?:圖|表|Figure|Table)\s*\d", " ".join(b.text for b in blocks)):
        print("  ✗ 正文提到圖表，但認不出圖表的標題，下面的檢查不算數")
    if limit and len(made) > limit:
        print("  ✗ 超過上限")
    for x in made:
        if x not in said:
            print(f"  ✗ {x} 沒有在正文提到")
    for x in said:
        if x not in made:
            print(f"  ✗ 正文提到 {x}，但找不到這個圖表")
    for kind in ("fig", "tbl", "圖", "表"):
        a, b = ([x for x in xs if x.startswith(kind)] for xs in (made, said))
        if [x for x in a if x in b] != [x for x in b if x in a]:
            print(f"  ✗ 編號順序和首次提到的順序不同：{'、'.join(b)}")

    print("\n要看的字句" + ("（只看新加的句子）" if base else "（沒有給 --base，裡面可能有作者自己的字，不要直接改）"))
    hits = sizes = 0
    size_lines, seen = [], {}
    for i, b in enumerate(blocks, 1):
        if b.kind == "heading" and re.match(END, b.text):
            break
        if b.kind != "text":
            continue
        for s in sentences(b.text):
            if len(s) > 15:
                seen.setdefault(s, []).append(i)
            if s in known:
                continue
            plain = strip_cites(s)
            for pattern, why in WORDS:
                for m in re.finditer(pattern, plain):
                    hits += 1
                    print(f"  第 {i} 段「{m.group(0)}」{why}：{s[:60]}")
            if re.search(r"[；;—]", plain):
                hits += 1
                print(f"  第 {i} 段 分號或破折號：{s[:60]}")
            if re.search(SIZE, plain, re.I):
                sizes += 1
                size_lines.append(f"  第 {i} 段：{s[:90]}")
    if not hits:
        print("  沒有")
    for s, at in seen.items():
        if len(at) > (2 if rule and (rule in s or s in rule) else 1):  # the rule stands twice
            print(f"  同一句出現 {len(at)} 次（第 {'、'.join(map(str, at))} 段）：{s[:60]}")
    if any("\t" in b.text for b in blocks) or re.search(r"\$[^$\n]*\t[^$\n]*\$", source(path)):
        print("  ✗ 有 tab 字元，可能是 \\theta 的 \\t 被吃掉了")

    print(f"\n用文字寫的數量 {sizes} 句，逐句確認圖表上看得到")
    print("\n".join(size_lines) if size_lines else "  沒有")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
