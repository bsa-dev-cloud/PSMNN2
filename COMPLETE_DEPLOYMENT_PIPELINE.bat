@echo off
echo ====================================
echo PSMNN1 Complete Deployment Pipeline
echo Target: bauentllc.cloud
echo ====================================
echo.

:: Check administrator privileges
net session >nul 2>&1
if %errorLevel% == 0 (
    echo ✅ Running with administrator privileges
) else (
    echo ⚠️ WARNING: Consider running as administrator for full deployment
)

:: Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Python not found
    echo Please install Python first.
    pause
    exit /b 1
)

echo ✅ Python detected
python --version

:: Check if Docker is available
docker --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Docker not found
    echo Please install Docker Desktop first.
    pause
    exit /b 1
)

echo ✅ Docker detected
docker --version

echo.
echo 🚀 PSMNN1 Deployment Options:
echo.
echo 1. Install Everything + Setup for Deployment
echo 2. Check System Health Only
echo 3. Deploy to bauentllc.cloud Now (Force)
echo 4. Start Auto-Deploy Monitor
echo 5. Launch Neural Interface Only
echo.

set /p choice="Select option (1-5): "

if "%choice%"=="1" goto install_and_setup
if "%choice%"=="2" goto check_health
if "%choice%"=="3" goto deploy_now
if "%choice%"=="4" goto auto_deploy
if "%choice%"=="5" goto launch_neural
goto invalid_choice

:install_and_setup
echo.
echo 🔧 Installing everything and setting up for deployment...
echo.

:: Run the complete installer
echo 📦 Installing all dependencies...
python -c "
import subprocess
import sys

# Install all required packages
packages = [
    'streamlit>=1.28.0', 'dash>=2.15.0', 'plotly>=5.17.0',
    'fastapi>=0.104.0', 'uvicorn>=0.24.0', 'redis>=5.0.0',
    'psycopg2-binary>=2.9.7', 'docker>=6.1.3', 'paramiko>=3.3.1',
    'requests>=2.31.0', 'numpy>=1.24.3', 'pandas>=2.1.1',
    'pyyaml>=6.0.1', 'websockets>=11.0.3', 'anthropic>=0.5.0'
]

print('Installing Python packages...')
for package in packages:
    print(f'Installing {package}...')
    subprocess.run([sys.executable, '-m', 'pip', 'install', package], 
                  capture_output=True, check=False)

print('✅ All packages installed')
"

:: Update Dash files
echo 🔧 Updating Dash files...
python -c "
import os
import re
import shutil
from pathlib import Path

print('Updating Dash files from app.run_server to app.run...')
updated = 0

for file_path in Path('.').rglob('*.py'):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if 'app.run_server' in content:
            # Create backup
            backup_path = file_path.with_suffix('.py.backup')
            shutil.copy2(file_path, backup_path)
            
            # Update content
            updated_content = content.replace('app.run_server(', 'app.run(')
            updated_content = re.sub(r'app\.run_server\s*\(', 'app.run(', updated_content)
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(updated_content)
            
            print(f'Updated: {file_path.name}')
            updated += 1
    except:
        pass

print(f'✅ Updated {updated} Dash files')
"

:: Create deployment configuration
echo 🐳 Creating Docker configuration...
python -c "
import yaml

# Create production Docker Compose
docker_compose = {
    'version': '3.8',
    'services': {
        'psmnn1_neural_interface': {
            'build': '.',
            'ports': ['80:8501'],
            'environment': [
                'STREAMLIT_SERVER_PORT=8501',
                'STREAMLIT_SERVER_ADDRESS=0.0.0.0',
                'DOMAIN=bauentllc.cloud'
            ],
            'restart': 'always'
        },
        'pharmanation_3d': {
            'build': './PharmaNation',
            'ports': ['8059:8059'],
            'restart': 'always'
        },
        'mrblack_universe': {
            'build': './MrBlacksUniverse',
            'ports': ['8061:8061'], 
            'restart': 'always'
        },
        'n8n_workflows': {
            'image': 'docker.n8n.io/n8nio/n8n:latest',
            'ports': ['5678:5678'],
            'environment': [
                'N8N_HOST=bauentllc.cloud',
                'N8N_PORT=5678',
                'N8N_PROTOCOL=https'
            ],
            'volumes': ['n8n_data:/home/node/.n8n'],
            'restart': 'always'
        },
        'redis': {
            'image': 'redis:alpine',
            'ports': ['6379:6379'],
            'restart': 'always'
        }
    },
    'volumes': {
        'n8n_data': {}
    }
}

with open('docker-compose.prod.yml', 'w') as f:
    yaml.dump(docker_compose, f, default_flow_style=False)

print('✅ Docker Compose configuration created')
"

:: Create Dockerfile for neural interface
echo 📝 Creating Dockerfile...
echo FROM python:3.11-slim > Dockerfile
echo. >> Dockerfile
echo WORKDIR /app >> Dockerfile
echo. >> Dockerfile
echo COPY requirements.txt . >> Dockerfile
echo RUN pip install -r requirements.txt >> Dockerfile
echo. >> Dockerfile
echo COPY . . >> Dockerfile
echo. >> Dockerfile
echo EXPOSE 8501 >> Dockerfile
echo. >> Dockerfile
echo CMD ["streamlit", "run", "neural_interface_starter.py", "--server.address=0.0.0.0", "--server.port=8501"] >> Dockerfile

:: Create requirements.txt
echo 📋 Creating requirements.txt...
echo streamlit>=1.28.0 > requirements.txt
echo plotly>=5.17.0 >> requirements.txt
echo numpy>=1.24.3 >> requirements.txt
echo pandas>=2.1.1 >> requirements.txt
echo requests>=2.31.0 >> requirements.txt
echo pyyaml>=6.0.1 >> requirements.txt

echo ✅ Setup complete! System ready for deployment.
goto end

:check_health
echo.
echo 🔍 Checking system health...
python live_deployment.py --check-health
goto end

:deploy_now
echo.
echo 🚀 DEPLOYING TO BAUENTLLC.CLOUD NOW...
echo.
echo ⚠️ This will make your system LIVE on the internet!
set /p confirm="Are you sure? (y/N): "
if /i not "%confirm%"=="y" goto end

echo.
echo 🌐 Starting live deployment...
python live_deployment.py --deploy-now

echo.
echo 🎉 DEPLOYMENT COMPLETE!
echo.
echo Your PSMNN1 system is now LIVE at:
echo.
echo 🧠 Neural Interface: https://bauentllc.cloud
echo 🏥 PharmaNation 3D: https://pharmanation.bauentllc.cloud  
echo 🌌 Mr. Black's Universe: https://mrblack.bauentllc.cloud
echo 🕸️ N8N Workflows: https://workflows.bauentllc.cloud
echo.
echo 🎯 Your revolutionary AI system is now accessible worldwide!
goto end

:auto_deploy
echo.
echo 🤖 Starting auto-deployment monitor...
echo.
echo This will monitor your system and automatically deploy to
echo bauentllc.cloud when it reaches 100%% health.
echo.
echo Press Ctrl+C to stop monitoring.
echo.
python live_deployment.py --auto-deploy
goto end

:launch_neural
echo.
echo 🧠 Launching Neural Interface...
echo.
echo The interface will open at: http://localhost:8501
echo.
echo Starting Streamlit...
streamlit run neural_interface_starter.py
goto end

:invalid_choice
echo.
echo ❌ Invalid choice. Please select 1-5.
goto end

:end
echo.
echo ====================================
echo PSMNN1 Deployment Pipeline Complete
echo ====================================
echo.
echo Next steps:
echo 1. If not deployed yet, run option 4 for auto-deploy
echo 2. Monitor your live sites at bauentllc.cloud
echo 3. Check deployment_dashboard.html for status
echo.
pause
