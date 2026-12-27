# Quarto project, objects, Word

`paper/*.qmd` is the only working copy, unversioned. Word comes only from `build.py`; never edit it.

## Set up

1. Copy `templates/main_zh.qmd` or `main_en.qmd` to `paper/main.qmd` and do what its comments say; line 1 of every part file is exactly `<!-- pack v1 -->`, with the pack's version. Move refs.bib from the root into `paper/`.
2. Copy `_extensions/` into `paper/` from an earlier paper (apaquarto 5.0.16). With none, ask, then run `quarto add wjschne/apaquarto` there and say it is untested. Not possible: render a copy with Quarto's own docx format, name it `reading_copy_not_apa.docx`, and say it is only for reading.
3. No `report/inline.csv` or table csv yet: make them from the frozen report with a small program in `code/`, computing nothing new.
4. Run `python scripts/build.py a4` once. Then:

- `draft`: `paper/word/draft.docx`, overwritten, for your own checks.
- `pages`: images in `notes/pages/`. Look there and in each figure's PDF for squeezed columns, cut numbers, characters turned into boxes.
- `plain`: `notes/plain.md`, text for readers.
- `release NAME "what changed"`: `paper/word/NAME_v7_date.docx`, a copy of the qmd files in `archive/v7/`, a line in log.md. For any Word file handed out, to the author too; 「輸出 Word」 means this. NAME: the short name in plan.md. Pack not approved: give draft.docx and say so.

A journal's own layout goes in `paper/postprocess.py` (in.docx out.docx), format only. Render a translation, `main.en.qmd`, with `quarto render` in a copy of `paper/` and `report/` on an ASCII-only path.

## In the part files

- Report number: `` `r rpt[["key"]]` ``, as `report/inline.csv` holds it. Add a missing key there by the report program; compute nothing in `paper/`.
- Citation: `[@key]`, `@key`, with words inside the bracket: `[區間的寫法；@key]`.
- Objects: `@fig-x`, `@tbl-x`, `@eq-x`, `@apx-x`. Formula: `$$ … $$ {#eq-x}`.
- Headings: Quarto numbers them 1., 1.1, 1.1.1 in both languages (`number-sections: true` under `apaquarto-docx`). Never type a number in one; the reference list has `{.unnumbered}`. An older main.qmd without these: add both.
- No numbered lists.

## Figures and tables

Those of the body stand in `_figtbl.qmd`, one block each as in `templates/_figtbl.qmd`.

- The csv holds the table as printed, one header row. Column width in percent: 3 per Chinese character, 1.5 per letter of the longest word, plus 2. A note that starts with `NoNote` prints without 註 or Note.
- Appendix: `# Title {#apx-x}` in `_appendix.qmd`. Its objects keep `fig-` and `tbl-` labels and number themselves A1. Run any code shown there.
- Over the pack's cap on objects in the body, move the descriptives to the appendix, then the object that repeats another. Rewrite the sentences that rested on it; keep what the claim needs.
- `placement.yaml`, if there, is the author's choice of main, appendix or off (`fig-x: appendix`) and wins over the pack; never write it. Move an object's citations with it. Ask when its absence breaks a claim.

## Drawing

One theme and palette a paper (`ggprism::theme_prism()` or `theme_classic()`). Draw at printed size, 8.5 or 17 cm wide, base 14 pt, none under 10; remove ink before shrinking type. At most four series a panel, told apart in greyscale by shape, line or fill; never name a colour in the text. Save PNG at 600 dpi and a vector PDF, named by the label.
