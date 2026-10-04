# Document construction and pagination

Read this reference when creating or revising a cheat-sheet document. The page contract, content priorities, and completion gates live in `SKILL.md`.

## Resolve the installed tools

Use the available `documents` skill for DOCX authoring/rendering and `pdf` for PDF inspection. Resolve runtimes and installed libraries through `load_workspace_dependencies` when available. Locate the current `documents` skill and its `render_docx.py` from the installed skill catalog; avoid cached version-specific paths. Follow its artifact initialization requirements when present.

Use bundled `python-docx` for the editable document and `pypdf` for the page count. The supplied page-check helper requires `pypdf`; run it with the resolved Python executable. Use installed libraries before adding dependencies. If a document skill is missing, preserve the create → render → inspect workflow with available tools. A missing renderer is a verification limitation to report, not a reason to estimate pagination.

## Author in normal Word flow

- Apply page size, orientation, margins, and columns to every section. Set both width and height when changing orientation.
- Use Word section columns (`w:cols`) rather than a page-sized table or positioned text boxes. In OOXML, widths and column spacing use twentieths of a point: 1440 twips per inch. Use continuous section breaks only for intentional full-width content and inspect the resulting column balancing.
- Set fonts, body spacing, heading spacing, and paragraph behavior deliberately. Use compact single spacing and small paragraph gaps; retain enough line height for symbols and descenders.
- Keep a heading with its first entry. Allow long entries to split at logical paragraph boundaries. Large chains of `keep_with_next` and `keep_together` can push content onto extra pages.
- Use tables for real comparisons and lookup records; fit their widths to the current column, allow wrapped text and auto-height rows, and retain enough cell padding to prevent clipping.
- Prefer native Word equations through a tested OMML path. If native equations cannot render reliably and editable math is not required, use the document skill's high-resolution equation fallback. Keep the surrounding text editable and disclose image-based math if relevant. Verify fractions, superscripts, subscripts, Greek letters, vectors, and matrices in the actual render.
- Use compact page/section labels when they improve navigation. Manual page and column breaks are useful only after the content fits; N inserted page breaks are not proof of N pages.

## Render, measure, inspect

Run the resolved renderer against the final DOCX, writing QA artifacts to a working directory. Replace the illustrative paths below with discovered absolute paths and the user's actual budget.

```bash
"$DOC_PYTHON" "$DOC_RENDERER" cheat-sheet.docx --output_dir work/cheatsheet-render --emit_pdf
"$DOC_PYTHON" "$CHEATSHEET_SKILL/scripts/check_pages.py" work/cheatsheet-render/cheat-sheet.pdf --pages 2 --mode exact
```

Use `--mode max` for “up to N pages.” A nonzero checker exit means the page contract has not passed. The helper verifies only the PDF page count; it does not verify legibility, content density, correctness, or that the PDF matches the latest DOCX. Ensure those separately.

Open every final page image at actual print size and inspect equations, column endings, table boundaries, and the last page. Check for meaningful unused space and cross-references made stale by repagination. The DOCX's cached page-count property is not evidence. Render in a fresh/clean QA directory for each revision so stale PDFs and PNGs cannot pass the gate.

When delivering both formats, copy the PDF from the final successful DOCX render so both artifacts represent the same content. Keep the final paper size fixed and print at 100%/actual size; shrinking to fit can undermine the chosen minimum text size.
