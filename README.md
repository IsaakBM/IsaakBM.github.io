# Dr Isaac Brito-Morales personal website

Quarto source for <https://isaakbm.github.io>.

## Local workflow

Render the site:

```bash
quarto render
```

Preview while editing:

```bash
quarto preview
```

The rendered GitHub Pages site is written to `docs/`.

## Updating the academic CV

For Codex CV requests, edit `cv/source/academic_cv.qmd` in the private
`/Users/ibrito/Developer/career-materials` checkout. Follow its
[`cv/README.md`](https://github.com/IsaakBM/career-materials/blob/main/cv/README.md)
to build both PDFs, verify and review the public version, and record the owner's
approval for that exact build.

Run `quarto render` here once the public copy is approved. The pre-render hook
synchronises it into `content/pdf/` and Quarto places it in `docs/content/pdf/`.
Use `bash scripts/sync-cv.sh` for synchronisation alone. A missing, stale, changed,
or unapproved build stops the hook before it replaces the website PDF.
Before publishing the synchronised file to the website checkout, the hook checks
searchable PDF text, links, annotations and metadata for direct phone contacts.
A match or an unreadable PDF leaves the last approved website copy in place.
Set `CV_CAREER_ROOT` for a different private checkout or `PYTHON_BIN` for a
different Python environment with `pypdf`. The hook uses the bundled Codex Python
when available and otherwise uses `python3`.

Keep the ANID PhD grant, individual mentoring records and identifying project
details, and referee names and contacts out of public website content and assets.
Keep the master CV, research vision, and private strategic documents in
`career-materials`.

## Branches and publication

During redevelopment, confirm the checkout is on `website-redevelopment-2026`
before synchronising, rendering, or editing. Review the local `docs/` output
and confirm the CV link opens the approved PDF. Local rendering does not publish
the site.

After an authorised merge of the redevelopment into `main`, use the same CV
workflow for subsequent updates. Review and commit the intended website source
and rendered `docs/` changes through the usual release process. GitHub Pages
publishes `main` from `/docs` when those changes reach GitHub.
