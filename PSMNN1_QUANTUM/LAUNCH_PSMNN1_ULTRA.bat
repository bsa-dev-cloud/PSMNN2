@echo off
echo [INFO] Starting PSMNN1 Quantum System...

REM Check if Docker is running
docker info >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Docker is not running. Please start Docker Desktop first.
    pause
    exit /b 1
)

REM Start N8N container
echo [INFO] Starting N8N...
docker start n8n

REM Wait a moment for services to start
timeout /t 5 /nobreak >nul

REM Launch web interfaces
echo [INFO] Opening web interfaces...
start http://localhost:5678
start http://localhost:8059
start http://localhost:8061

REM Run the master orchestrator
echo [INFO] Starting Master Orchestrator...
cd /d "%~dp0"
python MULTIPORT_SYSTEM_ORCHESTRATOR.py

echo [SUCCESS] PSMNN1 Quantum System launch complete!
pause
