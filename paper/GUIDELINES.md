# GLBIO 2027 Proceedings Guidelines

Checklist for this paper (`oup-authoring-template.tex`). Source: [GLBIO 2027 Call for Proceedings](https://www.iscb.org/glbio2027/call-for-submissions/proceedings) and [Bioinformatics Advances author guidelines](https://academic.oup.com/bioinformaticsadvances/pages/instructions-to-authors).

## Folder layout

| Path | Role |
|------|------|
| `oup-authoring-template.tex` | Main manuscript |
| `oup-authoring-template.cls`, `oup-*.bst` | OUP class and bibliography styles (do not edit) |
| `references/reference.bib` | BibTeX database — add real citations here |
| `references/references.tex` | Bibliography include (`\bibliographystyle` + `\bibliography`) |
| `build/` | latexmk output (PDF, `.aux`, `.log`, …); gitignored |
| `Fig/` | Figures (`\graphicspath{{Fig/}}`) |
| `GUIDELINES.md` | This file |

Build from `paper/` with `latexmk oup-authoring-template.tex` (uses `.latexmkrc` → writes under `build/`). Cite with `\cite{key}` after adding an entry to `reference.bib`.

If Cursor/VS Code dumps `.aux`/`.pdf` next to the `.tex`, the LaTeX Workshop recipe is not using `outDir`. Repo `.vscode/settings.json` forces `-outdir=%OUTDIR%` with `outDir = %DIR%/build`. Reload the window after changing that, then rebuild; open the PDF from `paper/build/`.

## Venue

- Conference: 18th Great Lakes Bioinformatics Conference (GLBIO 2027), ISCB.
- Accepted full papers are considered for a GLBIO 2027 conference collection in *Bioinformatics Advances* (OUP).
- Authors pay journal processing charges; ISCB members get a 20% discount.
- Submit via EasyChair as a **PDF** using the **OUP / Bioinformatics Advances** authoring template only. No other formats.

## Hard limits (rejection if violated)

| Rule | Requirement |
|------|-------------|
| Length | **≤ 9 pages**, including author info, abstract, figures, tables, and bibliography |
| Template | Do **not** change font size, spacing, or other OUP template layout. Do **not** load alternate font packages (e.g. `lmodern`, Helvetica) to “fix” editor font warnings — that changes the template fonts. Filtering those warnings with `silence` (already in the `.tex`) is fine. |
| Blind review | **Not** double-blind — include real author names and affiliations |
| Abstract | Structured, **≤ 250 words**, headings below |
| Images | **Alt text required** for every figure |
| Corresponding author | At least one corresponding author must be selected |

### Structured abstract headings (required order)

1. **Motivation**
2. **Results**
3. **Availability and Implementation**
4. **Contact**
5. **Supplementary Information** — only if you have a supplement

The abstract must stand alone (no citations to the reference list, no equations that need the paper body).

Body section order and titles are otherwise up to the authors. This paper uses:

1. Introduction  
2. Related work  
3. Data and methods (Data; Methods → Variety classification, Disease classification, Six-head classification)  
4. Results  
5. Conclusion and discussion  
6. Availability statement  
7. Conflicts of interest / Funding / Author contributions / Acknowledgments (OUP back matter)  
8. References  

## Supplementary material

- Allowed only if necessary; GLBIO advises against it in general.
- Upload as a **separate** marked file in EasyChair (not a link to an external site for the official supplement).
- Published as received: OUP does **not** edit or typeset it.
- *Bioinformatics Advances*: each supplementary file ≤ **15 MB**; cite it from the main text; use the abstract “Supplementary Information” heading if applicable.

## Data and code (publishing a dataset)

- Do **not** put large raw data (e.g. hyperspectral cubes) inside the 9-page PDF.
- Deposit data (and preferably code) in a public repository with a stable URL or DOI (Zenodo, Figshare, Dryad, institutional archive, etc.).
- Point to that deposit in the abstract **Availability and Implementation** section and in the paper **Availability statement**.
- *Bioinformatics Advances* requires a **data availability statement** and, where ethically possible, public release of data and software underlying the paper.
- If you cannot share everything (rights, partner agreements), say what is shared, what is restricted, and how access can be requested.
- A paper whose *main* contribution is the dataset itself may fit the journal’s **Scientific Data** article type; a methods/results paper that *uses* a dataset should still deposit and cite the data.

## Review and presentation

- Conference: single round of peer review for acceptance and talk slot (longer talks for full papers).
- After acceptance: invited journal submission with a **separate** final peer-review round at *Bioinformatics Advances*.
- Reviews are confidential.
- ISCB prefers **in-person** oral presentation. Remote presentation is only for approved barriers (e.g. medical, visa, caregiving); request a waiver early. Pre-approved virtual talks need a pre-recorded backup.

## Other policies

- Follow the [ISCB acceptable-use policy for large language models](https://www.iscb.org/about-iscb/policy-statements-bylaws-and-legal-documents/acceptable-use-of-large-language-models-policy). Disclose LLM/AI use in the cover letter and in Methods or Acknowledgments as required by the journal.
- Submitting author must provide an **ORCID iD** at journal submission.
- Disclose conflicts of interest; include funding and author contributions as in the OUP template back matter.
- Check [Key Dates](https://www.iscb.org/glbio2027/call-for-submissions/proceedings) on the official page before submitting (dates are posted there and may change).

## Topics (fit check)

GLBIO considers a wide bioinformatics / computational biology scope. Relevant examples for this project include **Imaging Data Analysis**, **Application of ML and LLMs in Biosciences**, and related applied topics listed on the call page.

## Local checklist before upload

- [ ] PDF builds from the unmodified OUP template options  
- [ ] ≤ 9 pages in EasyChair’s count  
- [ ] Structured abstract ≤ 250 words with the required headings  
- [ ] Corresponding author + email set  
- [ ] Every figure has alt text  
- [ ] Data/code links in Availability sections (or an honest restriction statement)  
- [ ] No font/spacing hacks to squeeze length  
