#!/usr/bin/env python3
"""
PSMNN2 Smart Diagnostic Tool
Realistic troubleshooting for GitHub-ready repository
"""

import subprocess
import json
import requests
from pathlib import Path
import sys
import importlib

class SmartDiagnostic:
    def __init__(self, repo_path="."):
        self.repo_path = Path(repo_path)
        
        # ONLY check for real, essential packages
        self.essential_packages = [
            "fastapi", "uvicorn", "starlette", "aiohttp", "aiofiles",
            "websockets", "numpy", "pandas", "pydantic", "sqlalchemy", 
            "redis", "psutil", "pyyaml", "requests", "httpx", "click", "rich"
        ]
        
        # IGNORE these fake/optional packages
        self.ignore_packages = [
            "consciousness-core", "neural-pathways", "reality-anchor",
            "quantum-coherence", "phoenix-spiral-core", "tensorflow",
            "torch", "scikit-learn", "panda3d", "graph-tool", "neuralcoref",
            "sacred", "mlflow", "wandb", "py-cpuinfo", "GPUtil"
        ]
    
    def check_essential_dependencies(self):
        """Check only essential dependencies"""
        print("🔍 Essential Dependencies Check")
        print("=" * 40)
        
        missing = []
        
        for package in self.essential_packages:
            try:
                importlib.import_module(package)
                print(f"✅ {package}")
            except ImportError:
                print(f"❌ {package} - Missing")
                missing.append(package)
        
        return missing
    
    def analyze_python_files(self):
        """Check Python files for basic issues"""
        print("\n🐍 Python Files Analysis")
        print("=" * 30)
        
        issues = []
        python_files = list(self.repo_path.rglob("*.py"))
        
        for py_file in python_files:
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Check for syntax errors
                try:
                    compile(content, str(py_file), 'exec')
                    print(f"✅ {py_file.name}")
                except SyntaxError as e:
                    print(f"❌ {py_file.name}: Syntax error")
                    issues.append(f"Syntax error in {py_file.name}")
                
                # Check for obviously fake imports
                fake_imports = []
                for ignore_pkg in self.ignore_packages:
                    if f"import {ignore_pkg}" in content or f"from {ignore_pkg}" in content:
                        fake_imports.append(ignore_pkg)
                
                if fake_imports:
                    print(f"⚠️  {py_file.name}: References fake packages: {fake_imports}")
                    issues.append(f"{py_file.name} imports fake packages: {fake_imports}")
                        
            except Exception as e:
                print(f"⚠️  Could not analyze {py_file.name}: {e}")
        
        return issues
    
    def check_git_status(self):
        """Check Git status"""
        print("\n📋 Git Status")
        print("=" * 20)
        
        try:
            # Check for uncommitted changes
            result = subprocess.run(['git', 'status', '--porcelain'], 
                                  capture_output=True, text=True, cwd=self.repo_path)
            
            if result.stdout.strip():
                print("📝 Uncommitted changes found:")
                for line in result.stdout.strip().split('\n'):
                    print(f"   {line}")
            else:
                print("✅ Working tree clean")
            
            # Check current branch
            result = subprocess.run(['git', 'branch', '--show-current'], 
                                  capture_output=True, text=True, cwd=self.repo_path)
            print(f"🌿 Current branch: {result.stdout.strip()}")
            
        except Exception as e:
            print(f"❌ Git error: {e}")
    
    def generate_fix_script(self, missing_deps, issues):
        """Generate a practical fix script"""
        print("\n🔧 Fix Script Generated")
        print("=" * 25)
        
        fix_script = "#!/bin/bash\n# PSMNN2 Auto-fix Script\n\n"
        
        if missing_deps:
            fix_script += "# Install missing essential dependencies\n"
            for dep in missing_deps:
                fix_script += f"pip install {dep}\n"
            fix_script += "\n"
        
        if any("fake packages" in issue for issue in issues):
            fix_script += "# TODO: Remove fake package imports from Python files\n"
            fix_script += "# Edit files manually to remove non-existent imports\n\n"
        
        fix_script += "# Test the system\n"
        fix_script += "python CREATE_ALL_PSMNN1_FILES.py\n"
        fix_script += "echo 'System ready!'\n"
        
        # Save fix script
        fix_path = self.repo_path / "auto_fix.sh"
        with open(fix_path, 'w') as f:
            f.write(fix_script)
        
        print(f"💾 Fix script saved: {fix_path}")
        
        # Also create Windows batch file
        win_fix = fix_script.replace("#!/bin/bash", "@echo off").replace("pip install", "pip install").replace("python", "python")
        win_fix_path = self.repo_path / "auto_fix.bat"
        with open(win_fix_path, 'w') as f:
            f.write(win_fix)
        print(f"💾 Windows fix script: {win_fix_path}")

def main():
    print("🧠 PSMNN2 Smart Diagnostic")
    print("Realistic GitHub Repository Analysis")
    print("=" * 50)
    
    diagnostic = SmartDiagnostic()
    
    # Run all checks
    missing_deps = diagnostic.check_essential_dependencies()
    file_issues = diagnostic.analyze_python_files()
    diagnostic.check_git_status()
    
    # Generate fixes
    diagnostic.generate_fix_script(missing_deps, file_issues)
    
    # Summary
    print("\n📊 SUMMARY")
    print("=" * 15)
    print(f"Missing essential deps: {len(missing_deps)}")
    print(f"File issues found: {len(file_issues)}")
    
    if missing_deps:
        print(f"\n🔧 Quick fix:")
        print(f"   python setup_essential.py")
        print(f"   # OR manually: pip install {' '.join(missing_deps)}")
    
    if not missing_deps and not file_issues:
        print(f"\n🎉 Repository is GitHub-ready!")
        print(f"✅ All essential dependencies available")
        print(f"✅ No critical issues found")
        print(f"🚀 Ready for deployment!")

if __name__ == "__main__":
    main()
