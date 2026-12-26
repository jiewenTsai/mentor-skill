"""Check a pack (濃縮包) before it goes to the author, or before decoding.

usage: python check_pack.py pack.md [--decode] [--skeleton OUT.md]

--decode    also requires the author's approval of this version of the pack; a
            provisional line (代理暫定) passes for a draft only, and says so
--skeleton  writes the title, headings, claims and so-whats only, the file
            the Skeleton reader gets
Exit code 1 when a check fails. Standard library only.
"""
import re
import sys
from pathlib import Path

CAP = {"zh": 4000, "en": 2000}
LABEL = r"(?<![A-Za-z0-9_-])(?:app)?(?:fig|tbl|eq|alg|code|lst)-[A-Za-z0-9][A-Za-z0-9_-]*"


def count(text, lang):
    """Chinese: characters, with a Latin word or number as one. English: words."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"\{#[^}]*\}", "", text)
    text = re.sub(r"(?mi)^- (主張|支持點|so-what|claim|support)[：:]", "", text)  # field labels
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
    if not m or not m.group(2).strip() or "[" in m.group(2):
        return "第一行沒有日期、版本和作者的原話", ""
    head = re.split(r"(?m)^## ", text)[0]
    now = re.search(r"pack v(\d+)", head.split(first, 1)[-1])  # the header field, not the approval line
    said = re.search(r"(?<![\w.])v(\d+)", m.group(2))
    if not said or not now or said.group(1) != now.group(1):
        return f"第一行寫的是 v{said.group(1) if said else '？'}，濃縮包是 v{now.group(1) if now else '？'}", first
    words = re.sub(r"\d{4}-\d{2}-\d{2}|(?<![\w.])v\d+|[\s，,。.；;：:]", "", m.group(2))
    if not re.search(r"\d{4}-\d{2}-\d{2}", m.group(2)) or not words:
        return "第一行要有日期（YYYY-MM-DD）、版本和作者的原話", first
    return ("approved" if m.group(1) in {"核准", "Approved"} else "provisional"), first


def skeleton(head, sections):
    """The lines a stranger may see: title, headings, claims, so-whats."""
    sections = [re.sub(r"<!--.*?-->", "", s, flags=re.S) for s in sections]
    out = ["# " + (field(head, "論文題目|Paper title") or "（沒有題目）")]
    for s in sections:
        keep = False
        for line in ("## " + s).splitlines():
            if line.startswith("#"):
                out += ["", re.sub(r"\s*\{#[^}]*\}", "", line)]
                keep = False
            elif m := re.match(r"(?i)- (主張|claim|so-what|支持點|support)[：:]\s*(.*)", line):
                keep = m.group(1).lower() not in {"支持點", "support"}
                if keep:
                    out.append(("so-what：" if m.group(1).lower() == "so-what" else "") + m.group(2))
            elif keep and line.strip():
                out.append(line.strip())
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
    text = Path(args[0]).read_text(encoding="utf-8-sig")
    bad, notes, look = [], [], []

    state, line = approval(text)
    if state == "approved":
        notes.append(line)
    elif state == "provisional":
        notes.append(line)
        look.append("這是代理暫定，不是作者核准。只能出 draft.docx，不能出有版本號的 Word")
    else:
        (bad if decode else notes).append("還沒核准：" + state)

    parts = re.split(r"(?m)^## ", text)
    head, sections = parts[0], parts[1:]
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
