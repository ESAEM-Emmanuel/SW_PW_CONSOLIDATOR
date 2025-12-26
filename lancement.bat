@echo off
echo ================================
echo  SW to PW Consolidator
echo ================================
echo.

REM Vérifier si Python est installé
python --version >nul 2>&1
if errorlevel 1 (
    echo ERREUR: Python n'est pas installe!
    echo Installez Python depuis https://python.org
    pause
    exit /b 1
)

REM Activer l'environnement virtuel si existe
if exist "env\Scripts\activate.bat" (
    call env\Scripts\activate.bat
)

REM Lancer l'application
python sw_pw_consolidator.py

REM Pause pour voir les erreurs
if errorlevel 1 (
    echo.
    echo L'application s'est terminee avec une erreur.
    pause
)