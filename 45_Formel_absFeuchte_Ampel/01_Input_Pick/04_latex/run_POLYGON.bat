set TEXMF_OUTPUT_DIRECTORY=.

pdflatex -shell-escape -jobname=Trocknung_POLYGON "\def\version{POLYGON} \input{trocknung.tex}"