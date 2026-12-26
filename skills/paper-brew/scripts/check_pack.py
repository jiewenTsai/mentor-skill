"""Check a pack (濃縮包) before it goes to the author, or before decoding.

usage: python check_pack.py pack.md [--decode] [--skeleton OUT.md]

--decode    also requires the author's approval of this version of the pack; a
            provisional line (代理暫定) passes for a draft only, and says so
--skeleton  writes the title, headings, claims, the condition and so-whats only,
            the file the Skeleton reader gets
Exit code 1 when a check fails. Standard library only.
"""
import re
import sys
from pathlib import Path

CAP = {"zh": 4000, "en": 2000}
LABEL = r"(?<![A-Za-z0-9_-])(?:app)?(?:fig|tbl|eq|alg|code|lst)-[A-Za-z0-9][A-Za-z0-9_-]*"
HAN = r"\u3400-\u9fff"
LATIN = rf"[^\W\d_{HAN}]"
KEY = rf"(?<![^\W{HAN}])(?<!-){LATIN}(?:{LATIN}|['’-])*\d{{4}}{LATIN}[^\W{HAN}]*"  # smith2020reading
FIELDS = {"主張": "claim", "條件": "condition", "支持點": "support"}
NAMES = "主張|條件|支持點|so-what|claim|condition|support"


def blanks(text):
    """[placeholders] still to be filled. Not one: [0.2, 0.4], [2], [@key], a link, maths, code."""
    text = re.sub(r"`[^`\n]*`|\$\$.*?\$\$|\$[^$\n]+\$", "", text, flags=re.S)
    found = []
    for m in re.finditer(r"\[([^\[\]]*)\](?![A-Za-z({])", text):
        words = len(re.findall(rf"[{HAN}]|{LATIN}+", m.group(1)))
        numbers = len(re.findall(r"\d+(?:\.\d+)?|\.\d+", m.group(1)))
        # [95% CI 0.2, 0.4] is a value, [已知的事，分成 2 到 4 個發現] is not
        if not re.search(r"@|^\^|^sic$", m.group(1)) and (not numbers or words > 3 * numbers):
            found.append(m.group())
    return found


def read_cells(section):
    """[heading line, [[field, label as written, text], ...]] for the ## and each heading below it."""
    out = []
    for line in ("## " + section).splitlines():
        if line.startswith("##"):  # not "# a comment" in code
            out.append([line, []])
        elif m := re.match(rf"(?i)- ({NAMES})[：:]\s*(.*)", line):
            name = m.group(1).lower()
            out[-1][1].append([FIELDS.get(name, name), m.group(1), m.group(2).strip()])
        elif out[-1][1] and line.strip():
            out[-1][1][-1][2] = (out[-1][1][-1][2] + "\n" + line.strip()).strip()
    return out


def empty(text):
    """Nothing after the label (推論： alone is nothing), or a placeholder left."""
    return not re.search(r"\w", re.sub(r"(?i)^\W*(推論|inferred)\W", "", text + " ")) or bool(blanks(text))


def grouped(places):
    """[(section, cell), ...] on one line: Setup（Yes、And）；Study 1（發現一）"""
    return "；".join(f"{s}（{'、'.join(c for t, c in places if t == s)}）" for s in dict.fromkeys(s for s, _ in places))


def count(text, lang):
    """Chinese: characters, with a Latin word or number as one. English: words."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"\{#[^}]*\}", "", text)
    text = re.sub(rf"(?mi)^- ({NAMES})[：:]", "", text)  # field labels
    text = re.sub(LABEL, "", text)  # object labels stand for leaves
    text = re.sub(r"\$\$.*?\$\$", " ", text, flags=re.S)  # display formulas are leaves
    text = re.sub(r"\$[^$\n]+\$", " x ", text)
    if lang == "en":
        return len(re.findall(r"[A-Za-z0-9][\w.'%-]*", text))
    han = len(re.findall(r"[\u3400-\u9fff]", text))
    return han + len(re.findall(r"[A-Za-z0-9][A-Za-z0-9_.'%-]*", text))


def field(head, names):
    """Value of a header field. A value still in [brackets] is not filled."""
    m = re.search(rf"(?m)(?:^-?[ \t]*|　)(?:{names})[：:][ \t]*([^\n　]*)", re.sub(r"<!--.*?-->", "", head, flags=re.S))
    value = m.group(1).strip() if m else ""
    return "" if value.startswith("[") else value


def number(value):
    m = re.search(r"\d[\d,]*", value)
    return int(m.group().replace(",", "")) if m else None


def approval(text):
    """(state, line). state: approved, provisional, or the reason it is not approved."""
    first = text.lstrip("\ufeff \n").splitlines()[0] if text.strip() else ""
    m = re.match(r"(核准|Approved|代理暫定|Provisional)[：:]\s*(.*)", first)
    if not m or not m.group(2).strip():
        return "第一行沒有日期、版本和作者的原話", ""
    if blanks(m.group(2)):
        return "第一行還有沒填的方括號", ""
    head = re.split(r"(?m)^## ", text)[0]
    now = re.search(r"pack v(\d+(?:\.\d+)*)", head.split(first, 1)[-1])  # the header field, not the approval line
    said = re.search(r"(?<![A-Za-z0-9_.])v(\d+(?:\.\d+)*)", m.group(2))
    if not said or not now or said.group(1) != now.group(1):
        return f"第一行寫的是 v{said.group(1) if said else '？'}，濃縮包是 v{now.group(1) if now else '？'}", first
    words = re.sub(r"\d{4}-\d{2}-\d{2}|(?<![A-Za-z0-9_.])v\d+(?:\.\d+)*|[\s，,。.；;：:]", "", m.group(2))
    if not re.search(r"\d{4}-\d{2}-\d{2}", m.group(2)) or not words:
        return "第一行要有日期（YYYY-MM-DD）、版本和作者的原話", first
    return ("approved" if m.group(1) in {"核准", "Approved"} else "provisional"), first


def skeleton(head, sections):
    """The lines a stranger may see: title, headings, claims, the condition, so-whats."""
    out = ["# " + (field(head, "論文題目|Paper title") or "（沒有題目）")]
    for heading, fields in (c for s in sections for c in read_cells(s)):
        out += ["", re.sub(r"\s*\{#[^}]*\}", "", heading)]
        for name, label, value in fields:
            if value and name != "support":
                out.append({"claim": "", "so-what": "so-what："}.get(name, label + "：") + value)
    return "\n".join(out) + "\n"


def main():
    args = sys.argv[1:]
    out = None
    if "--skeleton" in args:
        i = args.index("--skeleton")
        if i + 1 >= len(args):
            sys.exit(__doc__)
        out = Path(args[i + 1])
        del args[i:i + 2]
    decode = "--decode" in args
    args = [a for a in args if a != "--decode"]
    if len(args) != 1:
        sys.exit(__doc__)
    if not Path(args[0]).is_file():
        sys.exit(f"✗ 找不到 {args[0]}")
    try:
        text = Path(args[0]).read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        sys.exit(f"✗ 讀不出 {args[0]}：濃縮包要存成 UTF-8 的文字檔")
    bad, notes, look = [], [], []

    state, line = approval(text)
    if state == "approved":
        notes.append(line)
    elif state == "provisional":
        notes.append(line)
        look.append("這是代理暫定，不是作者核准。只能出 draft.docx，不能出有版本號的 Word")
    else:
        (bad if decode else notes).append("還沒核准：" + state)

    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    # "- **主張**：", "* 主張：", "  - 主張 ：" and "主張：" are all "- 主張："
    text = re.sub(r"(?m)^([ \t]*(?:[-*+][ \t]+)?)\*\*([^*\n]+?)(?:\*\*[ \t]*([：:])|([：:])\*\*)", r"\1\2\3\4", text)
    text = re.sub(rf"(?mi)^[ \t]*(?:[-*+][ \t]+)?({NAMES})[ \t]*([：:])", r"- \1\2", text)
    parts = re.split(r"(?m)^## ", text)
    head, sections = re.sub(r"(?m)^[*+](?=[ \t])", "-", parts[0]), parts[1:]
    names = [(s.splitlines() or [""])[0].strip() for s in sections]
    if any(not re.split("[：:]", n)[0].strip() for n in names):
        sys.exit("✗ 有一個 ## 標題是空的，先補上標題")
    language = field(head, "語言|Language").lower()
    lang = "en" if language.startswith(("en", "英")) else "zh"
    if not language.startswith(("en", "英", "zh", "中")):
        bad.append("語言要填 zh 或 en" + (f"，現在是「{language}」" if language else ""))
    is_leaves = lambda s: s.startswith(("葉子", "Leaves"))

    studies = [n for n in names if n.lower().startswith("study")]
    if not 2 <= len(studies) <= 4:
        bad.append(f"study 有 {len(studies)} 個，要 2 到 4 個")
    order = [n.split("：")[0].split(":")[0].split()[0].lower() for n in names if not is_leaves(n)]
    if order != ["setup"] + ["study"] * len(studies) + ["remark"]:
        bad.append("順序要是 Setup、Study…、Remark，現在是：" + "、".join(order))

    inside = [s for s in sections if not is_leaves(s)]
    body = "".join(inside)
    han, latin = len(re.findall(f"[{HAN}]", body)), len(re.findall(f"{LATIN}+", body))
    if language.startswith(("en", "英")) and han > latin:
        bad.append("語言填 en，內文大多是中文")
    elif language.startswith(("zh", "中")) and han < (han + latin) / 10:
        bad.append("語言填 zh，內文幾乎沒有中文")

    todo, idle, inferred, support, condition = [], [], [], "", True
    for s in inside:
        parsed = read_cells(s)
        title = lambda h: re.split(r"[：:（({]", h.lstrip("# "))[0].strip() or h.lstrip("# ")  # （一）發現
        part = title(parsed[0][0])
        named = re.sub(r"\{#[^}]*\}", "", parsed[0][0]).strip()
        if blanks(named) or (part.lower().startswith("study") and named.endswith(("：", ":"))):
            todo.append((part, "標題"))
        for i, (heading, fields) in enumerate(parsed):
            depth = lambda h: len(h) - len(h.lstrip("#"))
            if not fields and any(depth(h) > depth(heading) for h, _ in parsed[i + 1:i + 2]):
                continue  # a heading with cells below it
            cell = title(heading) if i else "內文"
            values = lambda name: [v for f, _, v in fields if f == name]
            if any(map(empty, values("claim"))) or (not values("claim") and depth(heading) < 4):  # #### is a note
                todo.append((part, cell))
            if part.lower() == "setup" and re.match(r"(?i)\W*yes(?![a-z])", cell):
                condition = bool(values("condition"))
                if any(map(empty, values("condition"))):
                    todo.append((part, "Yes 的條件"))
            if any(map(empty, values("so-what"))):
                idle.append((part, cell))
            # at the start of any sentence: the advice cell adds an inferred limit after the author's words
            if any(re.search(r"(?i)(?<!\w)(推論|(?<![a-z] )inferred)[* ]*[：:]", v) and not blanks(v) for f, _, v in fields if f != "support"):
                inferred.append((part, cell))
            support += "\n".join(values("support")) + "\n"
    if todo:
        bad.append(f"{len(todo)} 處還沒寫（沒有主張、空白或留著方括號），用不到的格子連標題一起刪：{grouped(todo)}")
    if not condition:
        look.append("Yes 沒有「- 條件：」這一行：補上主張在什麼情況下成立、有多確定")
    if idle:
        look.append(f"so-what 是空的，寫不出來就刪掉那一行：{grouped(idle)}")
    if inferred:
        look.append(f"這幾格是代理推論的，核准前請作者看過：{grouped(inferred)}")
    for x in blanks(support):
        support = support.replace(x, "")
    keys = dict.fromkeys(re.findall(KEY, re.sub(LABEL, "", support)))
    known = set(re.findall(rf"({KEY})[`*\]]*\s*[（(][^）)]*[^\W\d][^）)]*[）)]", text))  # (2) alone is numbering
    if bare := [k for k in keys if k not in known]:
        look.append(f"{len(bare)} 篇文獻只有 key，後面用括號補幾個字說它發現什麼：{'、'.join(bare[:3])}{' 等' if len(bare) > 3 else ''}")

    size = count(body, lang)
    unit = "詞" if lang == "en" else "字"
    target = number(field(head, "全文目標字數|Target length"))
    if size > CAP[lang]:
        bad.append(f"濃縮包 {size} {unit}，超過上限 {CAP[lang]}，先刪再交")
    if not target:
        bad.append("沒有填全文目標字數")
    else:
        notes.append(f"濃縮包 {size} {unit}，是全文目標的 {100 * size / target:.0f}%（參考值 25%，上限 {CAP[lang]} {unit}）")
        short = target < (4000 if lang == "en" else 8000)  # the template's cells alone take about a third
        if size > target * (0.5 if short else 1 / 3):
            look.append(f"超過全文的{'一半' if short else '三分之一'}：看看有沒有細節可以留到泡開再寫，或全文目標訂得太短")

    leaves = re.sub(r"<!--.*?-->", "", next((s for s in sections if is_leaves(s)), ""), flags=re.S)
    rows = [(m.group(1), [c.strip() for c in m.group(2).split("|")])
            for m in re.finditer(rf"(?m)^\|\s*`?({LABEL})`?\s*\|([^\n]*)", leaves)]
    is_float = lambda x: re.match(r"(?:app)?(?:fig|tbl)-", x)
    apart = lambda r: r[0].startswith("app") or (len(r[1]) > 2 and re.match(r"附錄|appendix", r[1][2], re.I))
    main_text = [r for r in rows if is_float(r[0]) and not apart(r)]
    limit = number(field(head, "圖表上限|Object limit"))
    if limit is None:
        bad.append("沒有填圖表上限")
    elif len(main_text) > limit:
        bad.append(f"正文圖表 {len(main_text)} 個，超過上限 {limit}")
    labels = [r[0] for r in rows]
    for x in sorted({x for x in labels if labels.count(x) > 1}):
        bad.append(f"標籤重複：{x}")
    used = set(re.findall(LABEL, re.sub(r"<!--.*?-->", "", body, flags=re.S)))
    used = {x for x in used if x in labels or not re.match(r"(?:code|eq|alg)-[a-z]+$", x) or f"`{x}`" in body}  # code-switching is a word
    for x in sorted(used - set(labels)):
        bad.append(f"內文用到 {x}，葉子清單裡沒有")
    for x in sorted(set(labels) - used):
        look.append(f"{x} 沒有任何一格用到")
    cells = [r[1][1] for r in main_text if len(r[1]) > 1 and r[1][1]]
    for c in sorted({c for c in cells if cells.count(c) > 1}):
        look.append(f"「{c}」有兩個以上的正文圖表，期刊的一個小節只放一個，考慮合併或移到附錄")
    notes.append(f"正文圖表 {len(main_text)} 個，附錄圖表 {sum(1 for r in rows if is_float(r[0]) and apart(r))} 個")

    if out:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(skeleton(head, inside), encoding="utf-8", newline="\n")
        notes.append(f"骨架寫到 {out}")
    for x in notes:
        print("  " + x)
    for x in look:
        print("△ " + x)
    for x in bad:
        print("✗ " + x)
    print("沒過" if bad else "通過")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
