"""List the differences between two versions, so an edit can be checked against
what the author asked for. The last lines say what was not compared.

usage: python check_scope.py BEFORE AFTER [--only "text"]...
       both files in the same format: two .docx, or two .qmd/.md
  --only  words from a paragraph that was meant to change; repeat it. Changes in
          paragraphs without any of these words are marked ✗ and the exit code is 1.
An include file that cannot be read is named with ✗, and the exit code is 1.
Tracked changes count as accepted. In .qmd the YAML header, images and code
chunks are compared as written; a changed csv or image file is not seen. For a qmd against a Word file, render the qmd first.
"""
import difflib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from manuscript import read, sentences, source, warn_missing  # noqa: E402

NAMES = {"text": "段落", "heading": "標題", "table": "表格", "figure": "圖", "caption": "圖表標題和註",
         "formula": "公式", "code": "程式", "meta": "檔頭設定", "reference": "文獻", "label": "標籤", "footnote": "註腳"}


def diff(a, b):
    """Mark the changed characters: [-old-] {+new+}, with a little text around."""
    out = []
    for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            same = a[i:j]
            out.append(same if len(same) <= 24 else same[:10] + "…" + same[-10:])
        else:
            out.append((f"[-{a[i:j]}-]" if j > i else "") + (f"{{+{b[k:l]}+}}" if l > k else ""))
    return "".join(out)


def main():
    args, only = [], []
    rest = iter(sys.argv[1:])
    if "--only" in sys.argv and any(x == "--only" and not (sys.argv + [""])[i + 1].strip() for i, x in enumerate(sys.argv)):
        sys.exit("✗ --only 後面要接一段文字")
    for x in rest:
        only.append(next(rest, "")) if x == "--only" else args.append(x)
    if len(args) != 2:
        sys.exit(__doc__)
    if (Path(args[0]).suffix.lower() == ".docx") != (Path(args[1]).suffix.lower() == ".docx"):
        sys.exit("✗ 兩份檔案的格式不同，先把 qmd 輸出成 Word 再比")
    old, new = read(args[0]), read(args[1])
    gone = warn_missing("改之前", old) + warn_missing("改之後", new)
    old, new = ([x for x in xs if x.kind != "missing"] for xs in (old, new))
    a, b = [(x.kind, x.text) for x in old], [(x.kind, x.text) for x in new]
    changes = []  # (kind, before, after, place)
    for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        left, right = list(range(i, j)), list(range(k, l))
        # Pair each old block with its most similar new block; the rest were added or removed
        pairs = []
        for x in left:
            best = max(((difflib.SequenceMatcher(None, a[x][1], b[y][1], autojunk=False).ratio(), y)
                        for y in right if b[y][0] == a[x][0]), default=(0, None))
            if best[0] > 0.4:
                pairs.append((x, best[1]))
                right.remove(best[1])
            else:
                pairs.append((x, None))
        pairs += [(None, y) for y in right]
        for x, y in sorted(pairs, key=lambda p: (p[1] if p[1] is not None else k, p[0] or 0)):
            kind = a[x][0] if x is not None else b[y][0]
            changes.append((kind, a[x][1] if x is not None else None, b[y][1] if y is not None else None,
                            (y if y is not None else x) + 1))

    outside = 0
    for kind, before, after, place in changes:
        ok = not only or any(o in (before or "") or o in (after or "") for o in only)
        outside += not ok
        what = "新增" if before is None else "刪除" if after is None else "修改"
        print(f"{'  ' if ok else '✗ '}第 {place} 個，{NAMES[kind]}，{what}")
        print("     " + (diff(before, after) if before and after else (before or after)[:200]).replace("\n", " ⏎ "))
    count = lambda bs, kind: sum(x.kind == kind for x in bs)
    print()
    for name, bs in (("改之前", old), ("改之後", new)):
        print(f"{name}  " + "，".join(f"{v} {count(bs, k)}" for k, v in NAMES.items() if count(old, k) + count(new, k)))
    was = {s for x in old if x.kind == "text" for s in sentences(x.text)}
    now = [s for x in new if x.kind == "text" for s in sentences(x.text)]
    if now:
        same = sum(s in was for s in now)
        print(f"\n共 {len(changes)} 處不同。{len(now)} 句中有 {same} 句和前一版一字不差（{100 * same / len(now):.0f}%）")
    print("沒有比：" + ("圖片、格式、頁首頁尾、註解、標題和圖表的代號（書籤）、註腳記號在段落裡的位置"
                     if args[0].lower().endswith(".docx") else "HTML 註解、csv 和圖檔的內容、文獻檔、::: 區塊到哪裡結束"))
    if "\t" in source(args[1]).replace("\n\t", "\n") or any("\t" in x.text for x in new):
        print("✗ 有 tab 字元，可能是 \\theta 的 \\t 被吃掉了")
        outside += 1
    if outside:
        print(f"✗ {outside} 處不在這次要改的範圍，請逐一確認")
    sys.exit(1 if outside or gone else 0)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
