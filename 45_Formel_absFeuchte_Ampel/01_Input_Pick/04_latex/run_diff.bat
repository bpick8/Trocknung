set TEXMF_OUTPUT_DIRECTORY=.

pdflatex -shell-escape -jobname=Trocknung_diff "\def\version{diff} \input{trocknung.tex}"