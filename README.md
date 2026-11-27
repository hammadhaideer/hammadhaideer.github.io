# Hammad Ali Haider — academic website

A dependency-free static website published with GitHub Pages. Academic content lives in `data/academic.json`; `scripts/build.py` generates the HTML and sitemap. Python 3.11+ is sufficient; no JavaScript package installation is needed.

## Develop and verify

```sh
python scripts/build.py
python scripts/check.py
python -m http.server 8000
```

Open http://localhost:8000. Edit data or the build template, regenerate, and commit both source and generated HTML. Styling is in `assets/styles.css`; the only client script is the progressive-enhancement mobile menu. All content remains available without JavaScript. Test mobile and desktop, keyboard navigation, contrast, image loading and internal links before pushing.

## Academic content

`data/academic.json` separates identity, education, experience, research, projects, public publications, service, writing, news and CV configuration. Keep publication records empty until a public record has been verified and disclosure is permitted. Add approved publications as objects with `title` and `citation`; extend the template for verified paper/DOI/BibTeX URLs as needed. Do not put private submission records, review material, student IDs or phone numbers in this repository, comments, issues or commits.

A repository result is not automatically a verified experimental result. Preserve original method citations, distinguish independent reproductions, and state evidence limits. Degrees and grades should be checked against official records before changes. The bachelor's project grade is not the overall CGPA.

## Replace the CV

The forthcoming CV is prepared separately. Do not overwrite its source. After the owner approves a public PDF, inspect visible content, extracted text, metadata, links and annotations for phone numbers, IDs and confidential submissions. Copy only that approved PDF to `cv/hammad-ali-haider-cv.pdf`. Set `cv.approved` to `true` and `cv.path` to that path in the data, rebuild and check the download on mobile. Until then, the site intentionally provides an HTML academic record and email contact. Do not create a placeholder or fabricated PDF.

## Visuals

The portrait is an optimized copy of the existing original photograph. Preserve identity and source provenance. `assets/reliability.svg` is original and explicitly conceptual; it contains no experimental measurements. New figures must include accessible text and clearly distinguish illustrative diagrams from measured results. Do not reuse other researchers' figures without permission and attribution.

## Deployment

GitHub Pages already publishes the root of `main`. Keep the branch source configuration; no hosting migration is needed. The `checks` workflow regenerates pages, validates links and checks that generated output is current before merging changes. Push only reviewed output after local checks pass, then verify the Pages run and live content. `.nojekyll` prevents unintended processing.

## Rollback

The starting website commit is `996081346fc43f2e610b02c7ad2a9c7ebc8a24a3`; local branch `rollback/pre-portfolio-20261128` preserves it. Prefer `git revert <change-commit>` and push the new revert commit; never force-push. Review restored content before deploying because older revisions may contain outdated disclosure and contact details. A targeted fix is safer when rolling back would restore unsafe content.
