set TEXMF_OUTPUT_DIRECTORY=.

pdflatex -shell-escape -jobname=Trocknung_vollstaendig "\def\version{full} \input{trocknung.tex}"