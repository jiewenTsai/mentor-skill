"""Read a manuscript (.docx, .qmd, .md) into blocks. Used by check_text.py and
check_scope.py. Standard library only."""
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"


class Block:
    """kind: text, heading, table, figure, caption, formula, code, meta or reference.
    Tables hold rows of cells joined by ' | '. caption: titles and notes of objects."""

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


def sentences(text):
    parts = re.split(r"(?<=[。！？!?])|(?<=[a-z0-9%)\]”\"]\.)\s+(?=[A-Z])", text)
    return [p.strip() for p in parts if p and p.strip()]


def length(text):
    """Chinese characters, with a Latin word or a number as one."""
    text = re.sub(r"\$[^$]+\$|`r [^`]*`", " x ", text)
    return len(re.findall(r"[\u3400-\u9fff]", text)) + len(re.findall(r"[A-Za-z0-9][\w.'%-]*", re.sub(r"[\u3400-\u9fff]", " ", text)))


# ---- Word -------------------------------------------------------------
CAPTIONS = {"Caption", "FigureTitle", "FigureNote", "TableCaption", "ImageCaption"}  # apaquarto's style names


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
    blocks = []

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
                    blocks.append(Block("reference", text))
                    continue
                name = style.get(W + "val") if style is not None else ""
                blocks.append(Block("heading" if level else "formula" if only_math else "caption" if name in CAPTIONS
                                    else "code" if name == "SourceCode" else "text", text, level))
            elif e.tag == W + "tbl":
                rows = [" | ".join(re.sub(r"\s+", " ", " ".join(_run_text(p) for p in c.iter(W + "p"))).strip()
                                   for c in r.findall(W + "tc")) for r in e.findall(W + "tr")]
                blocks.append(Block("table", "\n".join(rows)))
            elif e.tag in {W + "sdt", W + "sdtContent"}:
                walk(e)

    walk(body)
    return blocks


# ---- Quarto and Markdown ----------------------------------------------
def _with_includes(path, depth=0):
    text = path.read_text(encoding="utf-8-sig")
    if depth > 5:
        return text

    def put(m):
        part = path.parent / m.group(1)
        return _with_includes(part, depth + 1) if part.exists() else ""

    return re.sub(r"\{\{<\s*include\s+(\S+)\s*>\}\}", put, text)


def _markdown(text):
    blocks = []
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if m:
        a = re.search(r"(?m)^abstract:\s*(?:[|>]-?\s*\n)?(.*(?:\n[ \t]+.*)*)", m.group(1))
        if a:
            blocks.append(Block("text", re.sub(r"\s+", " ", a.group(1)).strip(" '\"")))
        rest = m.group(1).replace(a.group(0), "") if a else m.group(1)
        blocks += [Block("meta", x.rstrip()) for x in rest.splitlines() if x.strip()]
        text = text[m.end():]
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"(?ms)^:{3,}\s*\{[^}]*Bibliography[^}]*\}\s*$.*?^:{3,}\s*$", "", text)
    after = ""  # what the last chunk was: a bold label, then its title
    for chunk in re.split(r"\n\s*\n", re.sub(r"(?ms)^```.*?^```[ \t]*$", _chunk, text)):
        chunk = re.sub(r"(?m)^:{3,}.*$", "", chunk).strip()
        if not chunk:
            continue
        before, after = after, ""
        h = re.match(r"(#+)\s+(.*)", chunk)
        if h:
            blocks.append(Block("heading", re.sub(r"\s*\{[^}]*\}\s*$", "", h.group(2).splitlines()[0]), len(h.group(1))))
            chunk = "\n".join(chunk.splitlines()[1:]).strip()
            if not chunk:
                continue
        if chunk.startswith("$$"):
            blocks.append(Block("formula", chunk))
        elif chunk.startswith("|") or chunk.startswith("[[table"):
            blocks.append(Block("table", chunk))
        elif chunk.startswith("[[code"):
            blocks.append(Block("code", chunk))
        elif re.match(r"!\[|\[(?:圖檔：|image: )", chunk):
            blocks.append(Block("figure", chunk))
        elif re.fullmatch(r"\*\*(圖|表|Figure|Table)\s*[A-Z]?\d+\*\*", chunk):
            blocks.append(Block("caption", chunk))
            after = "label"
        elif before == "label" or re.match(r"\*(註|Note)\*|: .*\{#(?:tbl|fig)-", chunk):
            blocks.append(Block("caption", re.sub(r"\s+", " ", chunk)))
        elif not chunk.startswith("{{<"):
            blocks.append(Block("text", re.sub(r"\s+", " ", chunk)))
    return blocks


def _chunk(m):
    label = re.search(r"#\|\s*label:\s*(\S+)", m.group(0))
    kind = "table" if label and label.group(1).startswith("tbl-") else "code"
    body = re.sub(r"\n\s*\n", "\n", m.group(0)).strip("`\n")  # one block, so a change inside it is seen
    return f"\n\n[[{kind} {label.group(1) if label else ''}]] {body}\n\n"


def source(path):
    """The raw text of a qmd with its includes, for labels."""
    return _with_includes(Path(path)) if Path(path).suffix.lower() != ".docx" else ""
