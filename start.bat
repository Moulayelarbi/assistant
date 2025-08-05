@echo off
echo ========================================
echo Assistant Contrat de Location - Maroc
echo ========================================
echo.

echo Installation des dependances...
pip install -r requirements.txt

echo.
echo Demarrage de l'application...
echo.
echo L'application sera accessible sur: http://localhost:5000
echo Pour arreter le serveur: Ctrl+C
echo.

python run.py

pause 