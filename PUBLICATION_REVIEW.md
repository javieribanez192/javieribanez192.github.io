# Portfolio publication workflow

This branch proposes a static English-language portfolio. The public repository contains topic-level descriptions only, not the source papers, charts, datasets, scripts, private annexes or substantive findings.

## Before adding a report

1. Verify the final English document and attached figures; check dates, citations, chart labels, readability, calculations, assumptions, and limitations. Verify the right to publicly redistribute any underlying material.
2. Resolve referenced but missing supporting material where relevant (especially the Taiwan assessment's annex and data definitions). Treat the European ports results as conditional simulations, not attack probabilities or observed losses. Keep the Yemen brief's different source definitions and time periods distinct and distinguish land conflict from maritime risk.
3. Obtain Javier's explicit approval of the exact final file for public release. The drafts of the Taiwan and European ports documents may still have non-English labels inside graphics.
4. Only after approval, export an accessible PDF, add it in a new review branch under `reports/`, update the matching card with the approved file link and publication status, and verify it again before merging.
5. For future work, duplicate an `article.research-card` in `index.html`, update the region, research type, title, scope and methods, and add a report link only after the same review process.

## Local preview

Open `index.html` directly in a browser, or run `python -m http.server 8000` in the repository root and open http://localhost:8000.

No external packages, trackers, fonts, build tools or automatic deployment workflows are used. The existing README remains intact. GitHub Pages configuration is unchanged.
