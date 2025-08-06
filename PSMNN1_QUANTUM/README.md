# PSMNN1 Quantum System - Complete Deployment Guide

## 🌌 **PSMNN1 QUANTUM SYSTEM v1.0**

**Phoenix Spiral Mycelium Neural Network 1 - Quantum Level**

The PSMNN1 Quantum System is a comprehensive autonomous creation platform that orchestrates the development and deployment of two major game projects alongside a sophisticated AI-driven automation framework.

---

## 🎮 **CORE PROJECTS**

### **PharmaNation 3D**
- **Type**: Multi-faction criminal empire MMO
- **Port**: 8059
- **Description**: Sophisticated simulation platform exploring drug policy complexities through four distinct factions:
  - **Street Dealers**: Small-time operations
  - **Drug Cartels**: Organized crime syndicates  
  - **Law Enforcement**: Police and federal agents
  - **Big Pharma**: Pharmaceutical corporations
- **Features**: AI-driven narrative, complex economy, moral choice systems, educational components

### **Mr. Black's Universe**
- **Type**: 3D Multiverse Battle Royale
- **Port**: 8061
- **Description**: Cross-dimensional gameplay featuring:
  - **8 Mr. Black Variants**: Each with unique powers and home dimensions
  - **AI-Powered Sprunkie Companions**: 5 rarities with special abilities
  - **Voice Command Integration**: Natural language portal activation
  - **Procedural World Generation**: Dynamic multiverse environments

---

## 🧠 **AI & AUTOMATION CORE**

### **Claude MCP (Model Control Protocol)**
- **Port**: 8082
- **Function**: Central AI brain coordinating all system operations
- **Capabilities**: Code generation, narrative creation, behavioral modeling

### **Quantum Orchestrator**
- **Port**: 8083
- **Function**: Master system controller and health monitor
- **Features**: Service coordination, real-time monitoring, error recovery

### **N8N Workflow Engine**
- **Port**: 5678
- **Function**: Automation pipeline with 22 specialized sections
- **Workflows**: System bootstrap, game AI generation, procedural worlds, real-time sync

---

## 🚀 **QUICK START GUIDE**

### **Step 1: Prerequisites**
Ensure you have installed:
- Python 3.8+
- Docker Desktop
- Node.js & npm (automatically installed if missing)

### **Step 2: One-Click Deployment**
```batch
# Run the Quick Start script (RECOMMENDED)
PSMNN1_QUANTUM_QUICK_START.bat
```

### **Step 3: Verify Installation**
```bash
# Check system health
python PSMNN1_SYSTEM_VERIFICATION.py
```

---

## 🔧 **MANUAL DEPLOYMENT**

### **Step 1: Clean & Setup**
```bash
python PSMNN1_CLEANUP_AND_SETUP.py
```

### **Step 2: Deploy System**
```bash
python PSMNN1_QUANTUM_DEPLOYER.py
```

### **Step 3: Start Containers**
```bash
docker-compose -f docker-compose-quantum.yml up -d
```

### **Step 4: Launch Interface**
```batch
PSMNN1_QUANTUM\LAUNCH_PSMNN1_ULTRA.bat
```

---

## 🌐 **SERVICE ENDPOINTS**

| Service | URL | Purpose |
|---------|-----|---------|
| **N8N Workflows** | http://localhost:5678 | Automation & orchestration |
| **PharmaNation 3D** | http://localhost:8059 | Multi-faction MMO backend |
| **Mr. Black's Universe** | http://localhost:8061 | Battle royale backend |
| **Claude MCP** | http://localhost:8082 | AI brain & MCP interface |
| **Quantum Orchestrator** | http://localhost:8083 | System controller |

---

## 📁 **DIRECTORY STRUCTURE**

```
PSMNN1_QUANTUM/
├── 🎮 PharmaNation_3D/
│   ├── Unity_Project/          # Unity game project
│   ├── Python_Backend/         # FastAPI backend service
│   ├── Assets/                 # Game assets
│   └── Config/                 # Game configuration
├── 🌌 Mr_Blacks_Universe/
│   ├── Unity_Project/          # Unity game project
│   ├── Python_Backend/         # FastAPI backend service
│   ├── Assets/                 # Game assets
│   └── Config/                 # Game configuration
├── 🔄 N8N_Workflows/
│   ├── PSMNN1_FULL_AUTOMATION_WORKFLOW.json
│   ├── Section_01_System_Bootstrap.json
│   ├── Section_11_Procedural_Worlds.json
│   └── Section_12_Claude_Super_Code.json
├── ⚡ Quantum_Core/
│   ├── claude_mcp_server.py    # Claude MCP interface
│   ├── MULTIPORT_SYSTEM_ORCHESTRATOR.py
│   ├── Dockerfile.claude       # Claude MCP container
│   └── Dockerfile.orchestrator # Orchestrator container
├── 🔒 Security_Scans/
│   └── security_report.json    # System security status
├── 🎨 Unity_Projects/          # Unity project templates
├── 🎭 Blender_Assets/          # 3D asset pipeline
└── 🗂️ Backup_Deprecated/       # Archive folder
```

---

## 🔐 **SECURITY FEATURES**

- **Container Isolation**: Each service runs in isolated Docker containers
- **Authentication**: Configurable authentication for all endpoints
- **Encryption**: SSL/TLS support for production deployments
- **Audit Logging**: Comprehensive logging for all system activities
- **Security Scanning**: Automated vulnerability assessments
- **Access Control**: Role-based permissions system

---

## 🧪 **DEVELOPMENT WORKFLOW**

### **Game Development**
1. **Unity Hub**: Install Unity 2023.3.f1
2. **Project Templates**: Use provided Unity project templates
3. **Live Backend**: Games connect to live Python backends
4. **Asset Pipeline**: Blender integration for 3D assets

### **AI Integration**
1. **Claude MCP**: Central AI coordination
2. **N8N Workflows**: Automated task execution
3. **Real-time Sync**: Live updates between services
4. **Procedural Generation**: AI-driven content creation

---

## 🔍 **MONITORING & DIAGNOSTICS**

### **Health Checks**
- All services provide `/health` endpoints
- Quantum Orchestrator monitors system health
- Automated error recovery and restart

### **Logging**
- Centralized logging across all services
- Real-time log monitoring via web interfaces
- Error tracking and performance metrics

### **System Verification**
```bash
# Run comprehensive system check
python PSMNN1_SYSTEM_VERIFICATION.py
```

---

## 🆘 **TROUBLESHOOTING**

### **Common Issues**

**Docker not starting:**
- Ensure Docker Desktop is running
- Check system requirements
- Restart Docker service

**Port conflicts:**
- Check for existing services on ports 5678, 8059, 8061, 8082, 8083
- Kill conflicting processes or modify port configuration

**Node.js/npm not found:**
- Run cleanup script to install Node.js automatically
- Restart command prompt after installation

### **Support**
- Check system logs in `/logs` directory
- Run diagnostic scripts for automated troubleshooting
- Review security scan results for configuration issues

---

## 🔄 **UPDATES & MAINTENANCE**

### **System Updates**
```bash
# Pull latest container images
docker-compose pull

# Restart with updated containers
docker-compose down && docker-compose up -d
```

### **Backup**
- Automated daily backups of system state
- Manual backup: Copy entire `PSMNN1_QUANTUM` directory
- Database backups stored in `Backup_Deprecated`

---

## 🎯 **NEXT STEPS**

1. **Launch Unity Hub** and create/open game projects
2. **Access N8N** at http://localhost:5678 for workflow management
3. **Monitor system** via Quantum Orchestrator at http://localhost:8083
4. **Begin development** on PharmaNation 3D or Mr. Black's Universe
5. **Explore AI features** through Claude MCP integration

---

## 📜 **LICENSE**

PSMNN1 Quantum System - Proprietary Software
© 2025 BAU Enterprises / Jamar Palmer
All rights reserved.

---

**🎉 Welcome to the PSMNN1 Quantum System - Where AI meets Game Development!**
