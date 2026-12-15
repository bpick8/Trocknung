@echo off
chcp 65001 > nul
echo Erstelle Dokumente für Trocknung!

echo clean
call .\run_clean.bat

echo POLYGON
call .\run_POLYGON.bat
call .\run_POLYGON.bat
call .\run_POLYGON.bat

echo vollständig
call .\run_clean.bat
call .\run_full.bat   
call .\run_full.bat   
call .\run_full.bat   

echo Alle Skripte ausgeführt.
