"""Render a paper's qmd to Word, and number the versions that are handed out.

usage (from the project root, the folder that holds paper/):
  python build.py a4                       make paper/apaquarto_a4.docx, once per paper;
                                           a Chinese paper also gets zh_apa.lua
  python build.py draft                    render to paper/word/draft.docx (overwritten)
  python build.py release NAME "note"      render to paper/word/NAME_vN_YYYYMMDD.docx,
                                           snapshot the sources in archive/vN/, log it
  python build.py plain [FILE.docx]        notes/plain.md, the text readers get
  python build.py pages [FILE.docx]        one PNG per page in notes/pages/, to look at
plain and pages read draft.docx when no file is named.
options: --project DIR   the project root when it is not the current folder

The qmd files are the only working copy and never get a version number.
The project is copied to a temporary folder with an ASCII path before
rendering, because apaquarto cannot read its Lua modules from a path with
Chinese characters. Standard library only; needs Quarto.
"""
import atexit
import csv
import datetime
import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

A4 = (11906, 16838)
SKIP = {"word", "returned", "old", "data", "estimates", ".quarto", "__pycache__"}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ignore(folder, names):
    return [n for n in names if n in SKIP or n.endswith(("_files", "_cache")) or n.startswith("~$")]


def workdir(prefix, base=None):
    """A temporary folder that goes when the script ends."""
    work = Path(tempfile.mkdtemp(prefix=prefix, dir=base))
    atexit.register(shutil.rmtree, work, ignore_errors=True)
    return work


def keep_minus(docx):
    """A run marked as Chinese text sets its minus signs in the Chinese font,
    and Word then breaks the line after them. Numbers get a run of their own."""
    run = re.compile(r'<w:r>(<w:rPr>(?:(?!</w:rPr>).)*w:hint="eastAsia"(?:(?!</w:rPr>).)*</w:rPr>)'
                     r'<w:t(?: [^>]*)?>([^<]*\u2212[\d.][^<]*)</w:t></w:r>', re.S)

    def split(m):
        latin = re.sub(r'<w:rFonts w:hint="eastAsia"\s*/>|\s*w:hint="eastAsia"', "", m.group(1))
        return "".join(f'<w:r>{latin if t[0] == chr(0x2212) else m.group(1)}<w:t xml:space="preserve">{t}</w:t></w:r>'
                       for t in re.split(r"(\u2212[\d.,]*\d)", m.group(2)) if t)

    return rewrite(docx, "minus.docx", lambda xml: run.sub(split, xml))


def rewrite(docx, name, change):
    """A copy of the docx beside it, with document.xml passed through change."""
    out = docx.with_name(name)
    with zipfile.ZipFile(docx) as zin, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/document.xml":
                data = change(data.decode("utf-8")).encode("utf-8")
            zout.writestr(item, data)
    return out


HEADING = re.compile(r'(<w:p>\s*<w:pPr>\s*<w:pStyle w:val="Heading\d"\s*/>(?:(?!</w:p>|<w:t[ >]).)*<w:t(?: [^>]*)?>)([^<]*)((?:(?!</w:p>).)*</w:p>)', re.S)
LAST_BREAK = re.compile(r'<w:p>\s*<w:r>\s*<w:br w:type="page"\s*/>\s*</w:r>\s*</w:p>'
                        r'((?:\s*<w:bookmarkEnd [^>]*/>)*\s*<w:sectPr\b(?:(?!<w:p[ >]).)*)$', re.S)


def tidy(docx):
    """No section number in the appendix, where Quarto goes on counting after the
    references, and no page break after the last figure, which prints an empty page."""
    numbered = after = False

    def head(m):
        nonlocal numbered, after
        start, text, rest = m.groups()
        numbered = numbered or bool(re.match(r"1\.?\s", text))
        if numbered and after:
            text = re.sub(r"^\d+(?:\.\d+)*\.?\s+", "", text)
        after = after or bool(re.match(r"參考文獻|References", re.sub(r"<[^>]+>", "", text + rest)))
        return start + text + rest

    return rewrite(docx, "tidy.docx", lambda xml: LAST_BREAK.sub(r"\1", HEADING.sub(head, xml)))


def render(root):
    """Render in an ASCII temporary folder. Returns the path of the docx."""
    base = Path(tempfile.gettempdir())
    if not str(base).isascii():
        base = Path(root.anchor) / "mentor_build"
        base.mkdir(exist_ok=True)
    work = workdir("paper_", base)
    for name in ("paper", "figures", "report"):
        if (root / name).is_dir():
            shutil.copytree(root / name, work / name, ignore=ignore)
    paper = work / "paper"
    done = subprocess.run(["quarto", "render", "main.qmd", "--to", "apaquarto-docx"], cwd=paper,
                          capture_output=True, text=True, encoding="utf-8", errors="replace",
                          shell=sys.platform == "win32")
    log = done.stdout + done.stderr
    out = paper / "main.docx"
    if done.returncode or not out.exists():
        # A file lock at clean-up can fail the run after the docx is written;
        # it cannot happen here, outside a synced folder, so any failure is real.
        sys.exit(log[-3000:] + "\n✗ Quarto 輸出失敗")
    for line in log.splitlines():
        # apaquarto has no zh-TW term list; the labels in main.qmd replace it
        if re.search(r"translation", line, re.I):
            continue
        if re.search(r"WARN|not found|unresolved", line, re.I):
            print("  " + line.strip())
    out = tidy(keep_minus(out))
    hook = paper / "postprocess.py"  # journal layout: python postprocess.py in.docx out.docx
    if hook.exists():
        run = ["uv", "run", "--no-project", "--with", "python-docx", "python"] if shutil.which("uv") else [sys.executable]
        final = paper / "final.docx"
        done = subprocess.run(run + ["-X", "utf8", str(hook), str(out), str(final)], cwd=paper)
        if done.returncode or not final.exists():
            sys.exit("✗ postprocess.py 失敗")
        out = final
    return out


LABEL = r"(圖|表|Figure|Table)\s([A-Z]?\d+)"


def plain(root, docx):
    """Word -> Markdown a person can read: no links, each figure or table after
    the paragraph that first names it, an image as its file name."""
    xml = zipfile.ZipFile(docx).read("word/document.xml").decode("utf-8")
    images = [Path(x).name for x in re.findall(r'<pic:cNvPr[^>]*descr="([^"]*)"', xml)]
    to = ("markdown-smart-simple_tables-multiline_tables-grid_tables-native_divs-link_attributes"
          "-fenced_divs-header_attributes-bracketed_spans+pipe_tables")
    done = subprocess.run(["quarto", "pandoc", str(docx), "-t", to, "--wrap=none"], capture_output=True,
                          encoding="utf-8", shell=sys.platform == "win32")
    if done.returncode:
        sys.exit(done.stderr[-1500:] + "\n✗ 轉成純文字失敗")
    t = done.stdout.replace("\u00a0", " ")
    zh = re.search(r"(?m)^lang:\s*[\"']?zh", (root / "paper/main.qmd").read_text(encoding="utf-8-sig"))
    word = "圖檔：" if zh else "image: "
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)|<img [^>]*>", lambda m: f"[{word}figures/{images.pop(0)}]" if images else f"[{word}?]", t)
    t = re.sub(r"<(?:p|figcaption)>|</(?:p|figcaption)>", "\n\n", t)
    t = re.sub(r"\[\]\{#[^}]*\}|</?(?:div|span|figure)\b[^>]*>", "", t)
    t = re.sub(r"\[([^\[\]]+)\]\(#[^)]*\)", r"\1", t)
    t = re.sub(r"<(https?://[^>]+)>", r"\1", t)
    t = re.sub(r"\\([\[\]<>'\"])", r"\1", t)
    t = re.sub(r"(?m)^\|[:\-|]+\|$", lambda m: re.sub(r"-+", "---", m[0]), t)
    blocks = [b.strip("\n") for b in re.split(r"\n\s*\n", t) if b.strip()]
    text, floats, i = [], {}, 0
    while i < len(blocks):
        m = re.fullmatch(LABEL, blocks[i].strip())
        if not m:
            if not (i and blocks[i] == blocks[0]):  # the title is printed twice
                text.append(re.sub(r"^\s*:\s+", "", blocks[i]))
            i += 1
            continue
        j = i + 1
        body = title = False  # a title and a table or image, in either order, then the note
        while j < len(blocks) and not re.fullmatch(LABEL, blocks[j].strip()) and not blocks[j].startswith("#"):
            if not re.match(r"\*(註|Note)\*", blocks[j]):
                if blocks[j][0] in "|[":
                    body = True
                elif title and body:
                    break
                else:
                    title = True
            j += 1
            if re.match(r"\*(註|Note)\*", blocks[j - 1]):
                break
        inside = [re.sub(r"^\s*:\s+", "", b) for b in blocks[i + 1:j]]
        inside.sort(key=lambda b: 2 if re.match(r"\*(註|Note)\*", b) else 1 if b[0] in "|[" else 0)
        group = [f"**{m[1]} {m[2]}**"] + inside
        if m[2][0].isalpha():  # appendix A, B, ...
            text += group
        else:
            floats[f"{m[1]} {m[2]}"] = group
        i = j
    out, stop = [], False
    for b in text:
        out.append(b)
        stop = stop or bool(re.match(r"#+ (參考文獻|References)", b))
        if stop or b[0] in "#|":
            continue
        for name in sorted(floats, key=lambda x: b.find(x)):
            if re.search(rf"{name}(?!\d)", b):
                out += floats.pop(name)
    for name, group in floats.items():
        print(f"✗ {name} 沒有在正文提到")
        out += group
    to = root / "notes/plain.md"
    to.parent.mkdir(exist_ok=True)
    to.write_text("\n\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print(f"純文字：{to}")
    return True


PAGES = r"""
param($docx, $out)
$ErrorActionPreference = 'Stop'
$pdf = "$out\pages.pdf"  # a plain string: Word hangs on what Join-Path returns
$before = @(Get-Process WINWORD -ErrorAction SilentlyContinue | ForEach-Object Id)
$word = New-Object -ComObject Word.Application
# the Word started here, so that a stuck run can close it and no other
Get-Process WINWORD | Where-Object { $before -notcontains $_.Id } | ForEach-Object Id | Set-Content (Join-Path $out 'word.pid')
Write-Output 'word'
try {
  $word.Visible = $false; $word.DisplayAlerts = 0
  $doc = $word.Documents.Open($docx, $false, $true)
  Write-Output 'open'
  $doc.ExportAsFixedFormat($pdf, 17)
  Write-Output 'pdf'
  $doc.Close([ref]0)
} finally { $word.Quit([ref]0) }
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null = [Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime]
$null = [Windows.Data.Pdf.PdfDocument, Windows.Data.Pdf, ContentType = WindowsRuntime]
$null = [Windows.Storage.Streams.InMemoryRandomAccessStream, Windows.Storage.Streams, ContentType = WindowsRuntime]
$ext = [System.WindowsRuntimeSystemExtensions].GetMethods()
$op = $ext | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' } | Select-Object -First 1
$act = $ext | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncAction' } | Select-Object -First 1
function Wait-Op($o, $type) { $t = $op.MakeGenericMethod($type).Invoke($null, @($o)); $t.Wait(); $t.Result }
$file = Wait-Op ([Windows.Storage.StorageFile]::GetFileFromPathAsync($pdf)) ([Windows.Storage.StorageFile])
$book = Wait-Op ([Windows.Data.Pdf.PdfDocument]::LoadFromFileAsync($file)) ([Windows.Data.Pdf.PdfDocument])
for ($i = 0; $i -lt $book.PageCount; $i++) {
  $page = $book.GetPage($i)
  $mem = New-Object Windows.Storage.Streams.InMemoryRandomAccessStream
  $opt = New-Object Windows.Data.Pdf.PdfPageRenderOptions; $opt.DestinationWidth = 1240
  $act.Invoke($null, @($page.RenderToStreamAsync($mem, $opt))).Wait()
  $in = [System.IO.WindowsRuntimeStreamExtensions]::AsStreamForRead($mem.GetInputStreamAt(0))
  $png = [IO.File]::Create((Join-Path $out ('p{0:d2}.png' -f ($i + 1))))
  $in.CopyTo($png); $png.Close(); $page.Dispose()
}
"""


def pages(root, docx):
    """Page images through Word (Windows), or LibreOffice and pdftoppm."""
    work = workdir("pages_")
    src = work / "in.docx"
    shutil.copy2(docx, src)
    if sys.platform == "win32":
        script = work / "pages.ps1"
        script.write_text(PAGES, encoding="utf-8-sig")
        cmds = [["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script), str(src), str(work)]]
    elif shutil.which("soffice") and shutil.which("pdftoppm"):
        cmds = [["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(work), str(src)],
                ["pdftoppm", "-r", "110", "-png", str(work / "in.pdf"), str(work / "p")]]
    else:
        sys.exit("✗ 沒有可以畫出頁面的程式（要 Word，或 LibreOffice 加 pdftoppm）")
    for cmd in cmds:
        try:
            done = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8",
                                  errors="replace", timeout=90)
        except subprocess.TimeoutExpired as e:
            pid = work / "word.pid"
            for n in pid.read_text().split() if pid.exists() else []:
                subprocess.run(["taskkill", "/PID", n, "/F"], capture_output=True)
            sys.exit(f"✗ 頁面圖檔逾時，最後做到：{str(e.stdout or '')[-40:]}")
        if done.returncode:
            sys.exit((done.stderr or done.stdout)[-1500:] + "\n✗ 頁面圖檔失敗")
    to = root / "notes/pages"
    to.mkdir(parents=True, exist_ok=True)
    for old in to.glob("p*.png"):
        old.unlink()
    found = sorted(work.glob("p*.png"))
    for p in found:
        shutil.copy2(p, to / p.name)
    print(f"頁面圖檔 {len(found)} 頁：{to}")
    return bool(found)


def in_body(root, kind):
    """True when the draft has a figure or table outside its appendix part."""
    label = "fig" if kind == "圖" else "tbl"
    text = "\n".join(p.read_text(encoding="utf-8-sig") for p in (root / "paper").glob("*.qmd") if "appendix" not in p.name)
    return bool(re.search(rf"\{{#{label}-|label:\s*{label}-", re.split(r"(?m)^# [^\n]*\{#apx-", text)[0]))


# What a citation bracket holds: 「name, 2020a, 2020b, p. 3」 or, after a name, 「2020」.
# A list of sample sizes, (500, 1000, 2000), is not one.
YEAR = r"(?:1[5-9]|20)\d\d[a-z]?"
CITED = (rf"(?:[^（）()]*[^\d\s（）()][,，]\s*)?{YEAR}(?:[,，;；]\s*{YEAR})*"
         r"(?:[,，]\s*(?:pp?\.|頁|第)[^（）()]*)?")


def check(docx, root):
    """Faults seen in real builds. Prints them; the build is kept."""
    xml = zipfile.ZipFile(docx).read("word/document.xml").decode("utf-8")
    text = "".join(re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", xml))
    bad = []
    for w, h in re.findall(r'<w:pgSz[^>]*w:w="(\d+)"[^>]*w:h="(\d+)"', xml):
        if abs(int(w) - A4[0]) > 20 or abs(int(h) - A4[1]) > 20:
            if (int(h), int(w)) != A4:
                bad.append(f"頁面不是 A4（{w}×{h}）。先跑 build.py a4，再在 main.qmd 指定 reference-doc")
                break
    if re.search(r"\?@|\?(fig|tbl|eq|apx)-", text):
        bad.append("有沒接上的交叉引用")
    main = (root / "paper/main.qmd").read_text(encoding="utf-8-sig")
    m = re.search(r"(?m)^abstract:\s*(.*(?:\n[ \t]+.*)*)", main)
    if m:
        plain = re.findall(r"[\u3400-\u9fff]{6,}|[A-Za-z]{4,}(?: [A-Za-z]{2,}){3,}", m.group(1))
        if plain and plain[0] not in text:
            bad.append("摘要沒有出現在 Word 裡。abstract 要寫成單引號的一行")
        inline = root / "report/inline.csv"
        if inline.exists():  # the abstract cannot read inline.csv, so its numbers are typed
            with inline.open(encoding="utf-8-sig", newline="") as f:
                known = " ".join(row.get("value") or "" for row in csv.DictReader(f)).replace("\u2212", "-")
            typed = re.findall(r"(?<![A-Za-z0-9_.])[-\u2212]?(?:\d*\.\d+|\d{1,3}(?:,\d{3})+|\d{2,}|\d(?=\\?%))(?![A-Za-z0-9_]|\.\d)", m.group(1))
            lost = [n for n in dict.fromkeys(typed)
                    if not re.search(rf"(?<![\d.\-]){re.escape(n.replace(chr(0x2212), '-'))}(?![\d]|\.\d)", known)]
            if lost:
                print("△ 摘要的這些數字不在 report/inline.csv，逐一核對（設計常數可以留）：" + "、".join(lost))
    for kind in ("表|Table", "圖|Figure"):
        if in_body(root, kind[0]) and re.search(rf"(?:{kind})\s?A1", text) and not re.search(rf"(?:{kind})\s?1(?!\d)", text):
            bad.append(f"正文的{kind[0]}被編成 A1：文獻後面有一個一級標題被當成附錄，改用 custom-style 段落")
    # paragraph by paragraph, without program code: f(g(2000)) is not a citation
    prose = [re.sub(r'<w:r>(?:(?!</w:r>).)*w:val="VerbatimChar".*?</w:r>', "", p, flags=re.S)
             for p in xml.split("</w:p>") if 'w:val="SourceCode"' not in p]
    prose = ["".join(re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", p)) for p in prose]
    if any(re.search(rf"[（(][^（）()]*[（(]{CITED}[）)][^（）()]*[）)]", p) for p in prose):
        bad.append("可能有雙層括號的引用，改用 [前面的字；@key]")
    for line in bad:
        print("✗ " + line)
    return not bad


def keep_edited_draft(root):
    """A draft the author has edited in Word is moved to returned/, never overwritten."""
    draft, mark = root / "paper/word/draft.docx", root / "paper/word/.draft.sha256"
    if draft.exists() and (not mark.exists() or mark.read_text().strip() != sha(draft)):
        to = root / "paper/returned" / f"draft_{datetime.datetime.now():%Y%m%d_%H%M%S}_作者改.docx"
        to.parent.mkdir(exist_ok=True)
        shutil.copy2(draft, to)
        print(f"  上次的 draft.docx 被改過，已另存：{to}")


def next_version(root):
    found = [int(m.group(1)) for p in (root / "paper/word").glob("*.docx")
             if (m := re.search(r"_v(\d+)_\d{8}$", p.stem))]
    if (root / "archive").is_dir():
        found += [int(m.group(1)) for p in (root / "archive").iterdir()
                  if (m := re.fullmatch(r"v(\d+)", p.name))]
    return max(found, default=0) + 1


def first_match(path, pattern, default="-"):
    if not path.exists():
        return default
    m = re.search(pattern, path.read_text(encoding="utf-8-sig"))
    return m.group(1).strip() if m else default


def pack_version(root):
    """The version in the pack's header, not one named in the approval line."""
    pack = root / "pack.md"
    rest = pack.read_text(encoding="utf-8-sig").lstrip().partition("\n")[2] if pack.exists() else ""
    m = re.search(r"pack (v\d+(?:\.\d+)*)", rest)
    return m.group(1) if m else "-"


def pack_body(folder):
    """The pack without its approval line, which may be signed again."""
    return (folder / "pack.md").read_text(encoding="utf-8-sig").strip().partition("\n")[2].strip()


def check_pack_used(root):
    """Stop when the parts were written from another pack, or the pack changed under its number."""
    now = pack_version(root)
    parts = {p.name: p.read_text(encoding="utf-8-sig") for p in sorted((root / "paper").glob("_*.qmd"))}
    text = "\n".join([(root / "paper/main.qmd").read_text(encoding="utf-8-sig"), *parts.values()])
    other = []
    for name, part in parts.items():
        m = re.match(r"\s*<!--\s*pack\s+(v\d+(?:\.\d+)*)", (part.splitlines() or [""])[0])
        # a leftover, or a part of main.en.qmd, is not in this Word file
        used = re.search(rf"include\s+[\"']?(?:\./)?{re.escape(name)}", text)
        if m and used and m.group(1) != now:
            other.append(f"{name}（{m.group(1)}）")
    if other:
        sys.exit(f"✗ 濃縮包是 {now}，這些檔案還是照別版寫的：{'、'.join(other)}。照 {now} 改好內容，再改第一行的版本")
    released = [p for p in (root / "archive").glob("v*") if re.fullmatch(r"v\d+", p.name) and pack_version(p) == now]
    last = max(released, key=lambda p: int(p.name[1:]), default=None)
    if last and pack_body(last) != pack_body(root):
        sys.exit(f"✗ pack.md 在 Word {last.name} 之後改過，版本卻還是 {now}。換一個新的版本號，請作者核准後再出")


def release(root, name, note):
    pack = root / "pack.md"
    if pack.exists():
        lines = pack.read_text(encoding="utf-8-sig").lstrip()
        line1 = (lines.splitlines() or [""])[0]
        now = pack_version(root)
        said = re.match(r"(?:核准|Approved|Approval)[：:].*?(?<![\w.])(v\d+(?:\.\d+)*)", line1)  # the first version named
        words = re.sub(r"\d{4}-\d{2}-\d{2}|(?<![\w.])v\d+(?:\.\d+)*|[\s，,。.；;：:]", "", line1[line1.find(":" if ":" in line1[:9] else "："):])
        if not said or said.group(1) != now or "[" in line1 or not words or not re.search(r"\d{4}-\d{2}-\d{2}", line1):
            sys.exit(f"✗ 作者還沒有核准濃縮包 {now}（第一行：{line1[:60] or '空白'}）。只能出 draft")
        check_pack_used(root)
    n = next_version(root)
    today = datetime.date.today()
    target = root / "paper/word" / f"{name}_v{n}_{today:%Y%m%d}.docx"
    snap = root / "archive" / f"v{n}"
    if target.exists() or snap.exists():
        sys.exit(f"✗ {target.name} 或 {snap} 已經存在，不覆蓋")
    built = render(root)
    if not check(built, root):
        sys.exit("上面有 ✗ 的地方要先修，這次沒有出新版本")
    shutil.copy2(built, target)
    snap.mkdir(parents=True)
    for p in (root / "paper").iterdir():
        if p.is_file() and p.suffix in {".qmd", ".bib", ".csl", ".lua", ".py", ".md", ".docx"} and not p.name.startswith("~$"):
            shutil.copy2(p, snap / p.name)
    if (root / "pack.md").exists():
        shutil.copy2(root / "pack.md", snap / "pack.md")
    pack = f"pack {pack_version(root)}"
    report = first_match(root / "report/VERSION", r"\A\s*(\S[^\n]*)")
    line = f"{today} | Word v{n} ({pack}, report {report}) | {note.replace('|', '/')}\n"
    log = root / "log.md"
    if log.exists():
        old = log.read_text(encoding="utf-8")
        with log.open("a", encoding="utf-8", newline="") as f:
            f.write(("" if old.endswith("\n") or not old else "\n") + line)
    else:
        print("  沒有 log.md，請自己記下：" + line.strip())
    print(f"完成：{target}\n原始檔備份：{snap}")
    return True


def make_a4(root):
    out = root / "paper/apaquarto_a4.docx"
    if out.exists():
        sys.exit(f"✗ {out} 已經存在，不覆蓋")
    src = next((root / "paper/_extensions").rglob("apaquarto.docx"), None)
    if not src:
        sys.exit("✗ 找不到 apaquarto.docx，先安裝 apaquarto")
    changed = 0
    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/document.xml":
                xml, changed = re.subn(r"<w:pgSz[^>]*/>", f'<w:pgSz w:w="{A4[0]}" w:h="{A4[1]}"/>', data.decode("utf-8"))
                data = xml.encode("utf-8")
            zout.writestr(item, data)
    if not changed:
        out.unlink()
        sys.exit("✗ 範本裡沒有頁面大小的設定，要在 Word 裡手動改")
    print(f"完成：{out}\n在 main.qmd 的 apaquarto-docx 底下加上 reference-doc: apaquarto_a4.docx")
    lua = Path(__file__).resolve().parent.parent / "templates/zh_apa.lua"
    if re.search(r"(?m)^lang:\s*[\"']?zh", (root / "paper/main.qmd").read_text(encoding="utf-8-sig")) \
            and lua.exists() and not (root / "paper/zh_apa.lua").exists():
        shutil.copy2(lua, root / "paper/zh_apa.lua")
        print("中文稿：已放入 paper/zh_apa.lua，照該檔第二行加進 main.qmd 的 filters")
    return True


def main():
    args = sys.argv[1:]
    root = Path.cwd()
    if "--project" in args:
        i = args.index("--project")
        if i + 1 >= len(args):
            sys.exit(__doc__)
        root = Path(args[i + 1]).resolve()
        del args[i:i + 2]
    if not args or args[0] not in {"a4", "draft", "release", "plain", "pages"} \
            or (args[0] == "release" and len(args) != 3):
        sys.exit(__doc__)
    if not (root / "paper/main.qmd").exists():
        sys.exit(f"✗ 找不到 {root / 'paper/main.qmd'}")
    (root / "paper/word").mkdir(exist_ok=True)
    if args[0] in {"plain", "pages"}:
        docx = Path(args[1]) if len(args) > 1 else root / "paper/word/draft.docx"
        if not docx.exists() or not zipfile.is_zipfile(docx):
            sys.exit(f"✗ 找不到 {docx}，或它不是 Word 檔")
        ok = (plain if args[0] == "plain" else pages)(root, docx)
    elif args[0] == "a4":
        ok = make_a4(root)
    elif args[0] == "draft":
        try:  # open in Word: say so before the render, not after
            if (root / "paper/word/draft.docx").exists():
                (root / "paper/word/draft.docx").open("r+b").close()
        except PermissionError:
            sys.exit("✗ draft.docx 正在 Word 裡開著，先關掉再跑")
        keep_edited_draft(root)
        built = render(root)
        ok = check(built, root)
        shutil.copy2(built, root / "paper/word/draft.docx")
        (root / "paper/word/.draft.sha256").write_text(sha(root / "paper/word/draft.docx"))
        print(f"完成：{root / 'paper/word/draft.docx'}（測試用，下次會覆蓋）")
    else:
        ok = release(root, args[1], args[2])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    main()
