# Build products go under build/; sources stay in paper/ and references/.
# Cursor/VS Code must also set latex-workshop.latex.outDir to %DIR%/build
# (see repo .vscode/settings.json); otherwise the editor may call pdflatex
# without -outdir and dump .aux/.pdf next to the .tex.
$pdf_mode = 1;
$out_dir  = 'build';
$aux_dir  = 'build';

# Find the OUP class/bst next to this rc file, and .bib under references/.
ensure_path('TEXINPUTS', './');
ensure_path('BIBINPUTS', './references//');
ensure_path('BSTINPUTS', './');
