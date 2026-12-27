"""Read a manuscript (.docx, .qmd, .md) into blocks. Used by check_text.py and
check_scope.py. Standard library only."""
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"


class Block:
    """kind: text, heading, label, table, figure, caption, formula, code, meta,
    reference, footnote (Word) or missing (an include file that cannot be read).
    Tables hold rows of cells joined by ' | '. caption: titles and notes of objects.
    label: the {#id} of a heading or a ::: block."""

    def __init__(self, kind, text, level=0):
        self.kind, self.text, self.level = kind, text, level


def read(path):
    path = Path(path)
    if not path.is_file():
        raise SystemExit(f"✗ 找不到 {path}")
    if path.suffix.lower() == ".docx":
        return _docx(path)
    if path.suffix.lower() in {".qmd", ".md"}:
        return _markdown(_with_includes(path))
    raise SystemExit(f"✗ 只能讀 .docx、.qmd、.md：{path}")


def warn_missing(name, blocks):
    """Say which include files could not be read. Returns how many."""
    gone = [b.text for b in blocks if b.kind == "missing"]
    for x in gone:
        print(f"✗ {name}：讀不到引入的檔案 {x}（路徑從主檔的資料夾算起），裡面的內容都沒有算進來")
    return len(gone)


# A full stop, then a capital letter or a formula, is an end unless one of these stands before it
ABBREVIATION = re.compile(r"(?<![A-Za-z])(?:al|[Ee]\.g|[Ii]\.e|vs|cf|ca|viz|resp|approx|eds?|pp?|Figs?|Tabs?|Eqs?|Nos?|Vols?"
                          r"|Chs?|Chap|Secs?|App|Dr|Mrs?|Ms|Prof|St)\.$")
INITIAL = re.compile(r"(?<![A-Za-z])[A-Z]\.$")
OPENER = re.compile(r"(?:The|This|These|We|It|In|For|When|If|However|Each|They|There|Our|Both|Then|Thus|Here|As|At|By|On|To|From"
                    r"|After|Although|Because|But|And|Its|Such|Moreover|Therefore|Finally)[\s,]")  # "in group B. The next"


def sentences(text):
    parts, start = [], 0
    for m in re.finditer(r"[。！？!?]|\.(?:[)\]”\"’'*_]|\[\^[^\]]*\])*\s+(?=[(\[“\"‘'*_]*[A-ZÀ-ÖØ-Þ$@`])", text):
        if m.group(0)[0] == ".":
            before = text[max(0, m.start() - 12):m.start() + 1]
            if ABBREVIATION.search(before) or INITIAL.search(before) and not OPENER.match(text, m.end()):
                continue
        parts.append(text[start:m.end()])
        start = m.end()
    return [p.strip() for p in parts + [text[start:]] if p.strip()]


def length(text):
    """Chinese characters, with a Latin word or a number as one."""
    text = re.sub(r"\$[^$]+\$|`r [^`]*`", " x ", text)
    return len(re.findall(r"[\u3400-\u9fff]", text)) + len(re.findall(r"[A-Za-z0-9][\w.'%-]*", re.sub(r"[\u3400-\u9fff]", " ", text)))


# ---- Word -------------------------------------------------------------
CAPTIONS = {"Caption", "FigureTitle", "FigureNote", "TableCaption", "ImageCaption"}  # apaquarto's style names
NOTES = {W + "footnoteReference": "footnote", W + "endnoteReference": "endnote"}


def _run_text(node):
    """Visible text: insertions kept, tracked deletions dropped, math in place."""
    out = []
    for e in node:
        if e.tag in {W + "del", W + "moveFrom", W + "pPr", W + "rPr", W + "instrText"} or e.tag.endswith("}Fallback"):
            continue
        if e.tag in {W + "t", M + "t"}:
            out.append(e.text or "")
        elif e.tag == W + "tab":
            out.append(" ")
        elif e.tag in NOTES:
            out.append(f"\ue000{NOTES[e.tag]}{e.get(W + 'id')}\ue001")
        elif e.tag != W + "tbl":
            out.append(_run_text(e))
    return "".join(out)


def _docx(path):
    with zipfile.ZipFile(path) as z:
        body = ET.fromstring(z.read("word/document.xml")).find(W + "body")
        levels, refs = {}, set()
        if "word/styles.xml" in z.namelist():
            for s in ET.fromstring(z.read("word/styles.xml")).iter(W + "style"):
                name = s.find(W + "name")
                m = re.fullmatch(r"heading (\d)", (name.get(W + "val") if name is not None else "").lower())
                if m:
                    levels[s.get(W + "styleId")] = int(m.group(1))
                elif name is not None and name.get(W + "val", "").lower() in {"bibliography", "書目"}:
                    refs.add(s.get(W + "styleId"))
        notes = {}
        for kind in NOTES.values():
            if f"word/{kind}s.xml" in z.namelist():
                for n in ET.fromstring(z.read(f"word/{kind}s.xml")):
                    notes[kind + n.get(W + "id", "")] = re.sub(r"\s+", " ", " ".join(_run_text(p) for p in n.iter(W + "p"))).strip()
    blocks = []

    def add(kind, text, level=0):
        """The block, then the notes it refers to."""
        plain = re.sub("\ue000.*?\ue001", "", text).strip()
        if plain:
            blocks.append(Block(kind, plain, level))
        for x in re.findall("\ue000(.*?)\ue001", text):
            blocks.append(Block("footnote", notes.get(x) or "（沒有內文的註腳）"))

    def walk(node):
        for e in node:
            if e.tag == W + "p":
                text = re.sub(r"\s+", " ", _run_text(e)).strip()
                style = e.find(f"{W}pPr/{W}pStyle")
                level = levels.get(style.get(W + "val"), 0) if style is not None else 0
                if not text:
                    continue
                only_math = e.find(f".//{M}oMathPara") is not None and not "".join(t.text or "" for t in e.iter(W + "t")).strip("()（） 0123456789")
                if style is not None and style.get(W + "val") in refs:
                    add("reference", text)
                    continue
                name = style.get(W + "val") if style is not None else ""
                add("heading" if level else "formula" if only_math else "caption" if name in CAPTIONS
                    else "code" if name == "SourceCode" else "text", text, level)
            elif e.tag == W + "tbl":
                rows = [" | ".join(re.sub(r"\s+", " ", " ".join(_run_text(p) for p in c.iter(W + "p"))).strip()
                                   for c in r.findall(W + "tc")) for r in e.findall(W + "tr")]
                add("table", "\n".join(rows))
            elif e.tag in {W + "sdt", W + "sdtContent"}:
                walk(e)

    walk(body)
    # Quarto's heading numbers are not part of the title: 1., 1.1, 1.1.1
    number, heads = r"\d{1,2}(?:\.\d{1,2}){0,4}\.?\s+(?=\S)", [b for b in blocks if b.kind == "heading"]
    if any(re.match(r"\d{1,2}\.\d", b.text) for b in heads) or sum(bool(re.match(number, b.text)) for b in heads) > 1:
        for b in heads:
            b.text = re.sub("^" + number, "", b.text)
    return blocks


# ---- Quarto and Markdown ----------------------------------------------
def _with_includes(path, top=None, depth=0):
    try:
        text = path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise SystemExit(f"✗ {path} 不是 UTF-8 編碼，先另存成 UTF-8")
    top = top or path.resolve().parent  # Quarto resolves nested includes from the main file too

    def put(m):
        quote, name = m.groups()
        if not name:  # Quarto leaves an include in a one-line comment alone
            return m.group(0)
        home = top
        if name.startswith("/"):  # from the project folder
            home = next((d for d in (top, *top.parents) if (d / "_quarto.yml").is_file()), top)
        part = home / name.lstrip("/")
        if depth > 5 or not part.is_file() or (" " in name and not quote):
            return f"\n\n[[missing {name}]]\n\n"
        return _with_includes(part, top, depth + 1)

    return re.sub(r"<!--[^\n]*?-->|(?<!\{)\{\{<\s*include\s+([\"']?)(.+?)\1\s*>\}\}", put, text)


def _markdown(text):
    blocks = []
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    gone = re.findall(r"\[\[missing (.*?)\]\]", text)
    text = re.sub(r"\[\[missing .*?\]\]", "", text)
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if m:
        a = re.search(r"(?m)^abstract:[ \t]*(?:[|>][-+\d]*[ \t]*$)?(.*(?:\n(?:[ \t]+\S.*|[ \t]*$))*)", m.group(1))
        if a:
            blocks += [Block("text", re.sub(r"\s+", " ", x).strip())
                       for x in re.split(r"\n[ \t]*\n", a.group(1).strip(" \t\n'\"")) if x.strip()]
        rest = m.group(1).replace(a.group(0), "") if a else m.group(1)
        blocks += [Block("meta", x.rstrip()) for x in rest.splitlines() if x.strip()]
        text = text[m.end():]
    after = ""  # what the last chunk was: a bold label, then its title
    divs = []  # for each open ::: block, the kind of the paragraphs in it, if it is not text
    for chunk in re.split(r"\n\s*\n", re.sub(APART, _apart, text)):
        chunk = chunk.strip()
        if not chunk:
            continue
        if chunk.startswith(":::"):
            attr = chunk.strip(": \t")
            if attr:
                blocks.append(Block("label", attr))
                style = re.search(r"custom-style=[\"']?(\w+)", attr)
                divs.append("reference" if "Bibliography" in attr else "caption" if re.search(r"#(?:tbl|fig)-", attr)
                            or style and style.group(1) in CAPTIONS else "")
            elif divs:
                divs.pop()
            continue
        before, after = after, ""
        h = re.match(r"(#+)\s+(.*)", chunk)
        if h:
            divs = []  # a ::: that was never closed must not swallow the next section
            title, attr = re.fullmatch(r"(.*?)\s*(\{[^}]*\})?\s*", h.group(2)).groups()
            blocks.append(Block("heading", title, len(h.group(1))))
            if attr:
                blocks.append(Block("label", attr))
            chunk = "\n".join(chunk.splitlines()[1:]).strip()
            if not chunk:
                continue
        inside = next((k for k in reversed(divs) if k), "text")
        if chunk.startswith("$$"):
            blocks.append(Block("formula", chunk))
        elif chunk.startswith("|") or chunk.startswith("[[table"):
            blocks.append(Block("table", chunk))
        elif chunk.startswith("[[code") or re.fullmatch(SHORTCODE, chunk):
            blocks.append(Block("code", chunk))
        elif re.match(r"!\[|\[(?:圖檔：|image: )", chunk):
            blocks.append(Block("figure", chunk))
        elif re.fullmatch(r"\*\*(圖|表|Figure|Table)\s*[A-Z]?\d+\*\*", chunk):
            blocks.append(Block("caption", chunk))
            after = "label"
        elif before == "label" or re.match(r"\*(註|Note)\*|: .*\{#(?:tbl|fig)-", chunk):
            blocks.append(Block("caption", re.sub(r"\s+", " ", chunk)))
        else:
            blocks.append(Block(inside, re.sub(r"\s+", " ", chunk)))
    return blocks + [Block("missing", x) for x in gone]


SHORTCODE = r"\{\{<(?:(?!>\}\})[^\n])*>\}\}"
# What becomes a block of its own, with or without blank lines round it:
# a code chunk, a displayed formula with its label, a ::: line, a shortcode line.
# Inline code and inline math are matched only to step over a $$ in `$$` or $a$$b$
APART = (r"(?ms)^```.*?^```[ \t]*$|`[^`\n]+`|(?<![\\$])\$(?![\s$])[^$\n]*(?<![\s\\])\$(?!\d)|\$\$(?:(?!\n[ \t]*\n).)+?\$\$(?:[ \t]*\{#[^}\n]*\})?(?:[ \t]*[.,;，。；][ \t]*$)?"
         r"|^:{3,}[^\n]*$|^" + SHORTCODE + r"[ \t]*$")


def _apart(m):
    if re.match(r"`[^`]|\$[^$]", m.group(0)):
        return m.group(0)
    if not m.group(0).startswith("```"):
        in_table = m.string[m.string.rfind("\n", 0, m.start()) + 1:].lstrip(" ").startswith("|")
        return m.group(0) if in_table else f"\n\n{m.group(0)}\n\n"
    label = re.search(r"(?:#|//|%%)\|\s*label:\s*[\"']?([^\s\"']+)", m.group(0))
    kind = "table" if label and label.group(1).startswith("tbl-") else "code"
    body = re.sub(r"\n\s*\n", "\n", m.group(0)).strip("`\n")  # one block, so a change inside it is seen
    return f"\n\n[[{kind} {label.group(1) if label else ''}]] {body}\n\n"


def source(path):
    """The raw text of a qmd with its includes, for labels."""
    return _with_includes(Path(path)) if Path(path).suffix.lower() != ".docx" else ""
