# ===========================================================
#   restart_all_servers.ps1
#   Lance automatiquement tous les serveurs du projet :
#   - Flask (backend)
#   - ASP.NET (client)
#   - Django (client)
#   - PHP Store (client)
#   Chaque service s’ouvre dans une fenêtre PowerShell séparée,
#   puis les URLs sont ouvertes dans le navigateur.
# ===========================================================

$ErrorActionPreference = "SilentlyContinue"

Write-Host "Fermeture des processus python/php/dotnet en cours..."
Get-Process -Name "python","php","dotnet" -ErrorAction SilentlyContinue | Stop-Process -Force
Start-Sleep -Seconds 1

# ==== Racine du projet (dossier parent de tools) ====
$Root = Split-Path $PSScriptRoot -Parent

# Dossiers des projets (relatifs à la racine)
$FlaskPath  = Join-Path $Root "backend\api_flask"
$AspPath    = Join-Path $Root "frontend\asp_client\WebCatalog"
$DjangoPath = Join-Path $Root "frontend\django_client"
$PhpPath    = Join-Path $Root "frontend\php_store"

Write-Host "Racine du projet : $Root"
Write-Host "Flask   : $FlaskPath"
Write-Host "ASP.NET : $AspPath"
Write-Host "Django  : $DjangoPath"
Write-Host "PHP     : $PhpPath"
Write-Host ""

# Fonction utilitaire : ouvre une nouvelle fenêtre PowerShell
function Start-Window {
    param(
        [string]$WorkingDir,
        [string]$Command,
        [string]$Title
    )

    if (-not (Test-Path $WorkingDir)) {
        Write-Host "Dossier introuvable pour $Title : $WorkingDir"
        return
    }

    Start-Process powershell `
        -WorkingDirectory $WorkingDir `
        -ArgumentList "-NoExit","-Command",$Command `
        -WindowStyle Normal
}

# === 1) Flask (backend) ===
Write-Host "Démarrage du serveur Flask..."
$FlaskCmd = "python -m flask run --host 127.0.0.1 --port 5000"
Start-Window -WorkingDir $FlaskPath -Command $FlaskCmd -Title "Flask"

# === 2) ASP.NET ===
Write-Host "Démarrage du client ASP.NET..."
$AspCmd = "dotnet run"
Start-Window -WorkingDir $AspPath -Command $AspCmd -Title "ASP.NET"

# === 3) Django ===
Write-Host "Démarrage du client Django..."
# Active le venv seulement s’il existe
$DjangoCmd = "if (Test-Path .\venv\Scripts\Activate.ps1) { & .\venv\Scripts\Activate.ps1 }; python manage.py runserver"
Start-Window -WorkingDir $DjangoPath -Command $DjangoCmd -Title "Django"

# === 4) PHP Store ===
Write-Host "Démarrage du client PHP Store..."
# Si tu n'as pas de dossier 'public', remplace par : php -S 127.0.0.1:8081
$PhpCmd = "php -S 127.0.0.1:8081 -t public"
Start-Window -WorkingDir $PhpPath -Command $PhpCmd -Title "PHP Store"

# === Attendre un peu que les serveurs démarrent ===
Start-Sleep -Seconds 8

# === Ouvrir automatiquement les pages dans le navigateur ===
$Urls = @(
    "http://127.0.0.1:5000",   # Flask
    "http://127.0.0.1:5110",   # ASP.NET (ton port)
    "http://127.0.0.1:8000",   # Django
    "http://127.0.0.1:8081"    # PHP Store
)

Write-Host "Ouverture des pages dans le navigateur..."

foreach ($u in $Urls) {
    Start-Process "cmd" "/c start $u"
}

Write-Host ""
Write-Host "Tous les serveurs ont été lancés (si les dossiers existent)."
Write-Host "Flask   : http://127.0.0.1:5000"
Write-Host "ASP.NET : http://127.0.0.1:5110"
Write-Host "Django  : http://127.0.0.1:8000"
Write-Host "PHP     : http://127.0.0.1:8081"
