Write-Host "=== INICIANDO SERVIDORES ==="

# Flask API
Start-Process powershell -ArgumentList "cd 'D:\INSTITUT TECCART\AUTOMNE 2025\420-RCS-TT RÉALISER UN CONTRAT DE SERVICE SUR BASE DE DONNÉES\ProjetFinFormation\backend\api_flask'; .\venv\Scripts\Activate.ps1; python -m api_flask.app"

# Django API
Start-Process powershell -ArgumentList "cd 'D:\INSTITUT TECCART\AUTOMNE 2025\420-RCS-TT RÉALISER UN CONTRAT DE SERVICE SUR BASE DE DONNÉES\ProjetFinFormation\backend\django_api'; .\venv\Scripts\Activate.ps1; python manage.py runserver 127.0.0.1:8010"

# ASP.NET o Frontend (ajusta si es necesario)
Start-Process powershell -ArgumentList "cd 'D:\INSTITUT TECCART\AUTOMNE 2025\420-RCS-TT RÉALISER UN CONTRAT DE SERVICE SUR BASE DE DONNÉES\ProjetFinFormation\frontend'; npm run dev"

Write-Host "=== TODOS LOS SERVIDORES INICIADOS ==="
