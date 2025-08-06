# PSMNN2 - AI-Powered Development System

[![GitHub](https://img.shields.io/badge/GitHub-bsa--dev--cloud/PSMNN2-blue)](https://github.com/bsa-dev-cloud/PSMNN2)
[![Python](https://img.shields.io/badge/Python-3.9+-green)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-Latest-red)](https://fastapi.tiangolo.com)

A comprehensive AI-powered development system featuring modular components, automation workflows, and intelligent system orchestration.

## 🚀 Quick Start

### Prerequisites
- Python 3.9 or higher
- Git
- 8GB+ RAM (16GB recommended)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/bsa-dev-cloud/PSMNN2.git
   cd PSMNN2
   ```

2. **Set up environment**
   ```bash
   # Create virtual environment
   python -m venv venv
   
   # Activate environment
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   # Option 1: Use our smart installer (recommended)
   python setup_essential.py
   
   # Option 2: Manual installation
   pip install -r requirements.txt
   ```

4. **Initialize system**
   ```bash
   python CREATE_ALL_PSMNN1_FILES.py
   ```

## 📁 Project Structure

```
PSMNN2/
├── PSMNN1_QUANTUM/          # Core quantum processing modules
│   ├── PharmaNation_3D/     # 3D game system components
│   ├── Mr_Blacks_Universe/  # Universe simulation game
│   └── Quantum_Core/        # Core processing engine
├── Claude_Integration/      # Claude AI integration
├── N8N_Workflows/          # Automation workflows
├── VST3_Creator/           # Audio plugin creation
├── core/                   # System core modules
├── config/                 # Configuration files
└── requirements.txt        # Essential dependencies
```

## 🛠️ System Components

### Core Modules
- **System Orchestrator**: Manages 22 interconnected sections (ports 8001-8022)
- **Claude MCP Integration**: Advanced AI reasoning and code generation
- **FastAPI Backend**: High-performance async web framework
- **Automation Engine**: N8N workflow automation

### Game Systems
- **PharmaNation 3D**: Multi-faction simulation game
- **Mr. Black's Universe**: 3D multiverse environment
- **Real-time Processing**: Live game state management

### AI Features
- **Intelligent Code Generation**: Automated system creation
- **Smart Diagnostics**: System health monitoring
- **Auto-scaling**: Dynamic resource management

## 🔧 Development Tools

### Smart Diagnostic
```bash
python smart_diagnostic.py
```
Analyzes system health and identifies real issues (ignores fake dependencies).

### Essential Setup
```bash
python setup_essential.py
```
Installs only necessary, real dependencies for development.

### System Testing
```bash
# Test individual sections
python CREATE_ALL_PSMNN1_FILES.py

# Launch specific components
cd Claude_Integration && python claude_mcp_server.py
```

## 🌐 Deployment

### Local Development
```bash
# Start core services
python CREATE_ALL_PSMNN1_FILES.py

# Access web interfaces
# - Main System: http://localhost:8001-8022
# - Claude MCP: http://localhost:8080
```

### Docker Deployment
```bash
# Build and run containers
docker-compose up -d

# Monitor services
docker ps -a
```

## 📊 System Requirements

### Minimum (Laptop Development)
- **CPU**: 4 cores
- **RAM**: 8GB
- **Storage**: 10GB
- **Use Case**: Code editing, light testing

### Recommended (Full System)
- **CPU**: 8+ cores
- **RAM**: 16GB+
- **Storage**: 50GB+
- **Use Case**: Full deployment, all 22 sections

## 🔍 Troubleshooting

### Common Issues

**Missing Dependencies**
```bash
# Use smart installer
python setup_essential.py

# Or install manually
pip install fastapi uvicorn numpy pandas
```

**Port Conflicts**
```bash
# Check running processes
netstat -ano | findstr :8001

# Kill process if needed
taskkill /PID <PID> /F
```

**Git Issues**
```bash
# Check repository status
git status

# Reset if needed
git reset --hard HEAD
```

### Diagnostic Tools
- `smart_diagnostic.py` - System health check
- `setup_essential.py` - Dependency management
- `CREATE_ALL_PSMNN1_FILES.py` - System initialization

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📄 License

This project is proprietary software. All rights reserved.

## 🆘 Support

- **Issues**: [GitHub Issues](https://github.com/bsa-dev-cloud/PSMNN2/issues)
- **Discussions**: [GitHub Discussions](https://github.com/bsa-dev-cloud/PSMNN2/discussions)

---

**Built with ❤️ by the PSMNN2 Team**

*Clean, professional, GitHub-ready AI development system.*
