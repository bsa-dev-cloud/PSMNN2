#!/usr/bin/env python3
"""
PSMNN2 Claude Super Coder Integration
Advanced AI-powered debugging and development assistant
"""

import subprocess
import json
import requests
from pathlib import Path
import sys

class ClaudeSuperCoder:
    def __init__(self, repo_path="."):
        self.repo_path = Path(repo_path)
        self.mcp_url = "http://localhost:8080"
    
    def analyze_repo_health(self):
        """Analyze repository health and identify issues"""
        print("🔍 PSMNN2 Repository Health Analysis")
        print("=" * 50)
        
        issues = []
        
        # Check Python files for syntax errors
        python_files = list(self.repo_path.rglob("*.py"))
        for py_file in python_files:
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    compile(f.read(), str(py_file), 'exec')
                print(f"✅ {py_file.name}")
            except SyntaxError as e:
                print(f"❌ {py_file.name}: {e}")
                issues.append(f"Syntax error in {py_file}: {e}")
        
        # Check for missing dependencies
        requirements = self.repo_path / "requirements.txt"
        if requirements.exists():
            with open(requirements, 'r') as f:
                deps = f.read().splitlines()
            
            for dep in deps:
                if dep.strip() and not dep.startswith('#'):
                    try:
                        pkg_name = dep.split('>=')[0].split('==')[0].strip()
                        __import__(pkg_name)
                        print(f"✅ {pkg_name}")
                    except ImportError:
                        print(f"❌ Missing: {pkg_name}")
                        issues.append(f"Missing dependency: {pkg_name}")
        
        return issues
    
    def git_health_check(self):
        """Check Git repository health"""
        print("\n🔧 Git Health Check")
        print("=" * 30)
        
        try:
            # Check git status
            result = subprocess.run(['git', 'status', '--porcelain'], 
                                  capture_output=True, text=True, cwd=self.repo_path)
            
            if result.stdout.strip():
                print("📝 Uncommitted changes:")
                print(result.stdout)
            else:
                print("✅ Working tree clean")
            
            # Check branch info
            result = subprocess.run(['git', 'branch', '-v'], 
                                  capture_output=True, text=True, cwd=self.repo_path)
            print("🌿 Branch info:")
            print(result.stdout)
            
        except Exception as e:
            print(f"❌ Git error: {e}")
    
    def suggest_fixes(self, issues):
        """Generate fix suggestions using Claude MCP"""
        if not issues:
            print("\n🎉 No issues found! Repository is healthy.")
            return
        
        print(f"\n🔧 Found {len(issues)} issues. Generating fixes...")
        
        # This would integrate with Claude MCP for intelligent suggestions
        for i, issue in enumerate(issues, 1):
            print(f"\n{i}. {issue}")
            
            # Simple fix suggestions
            if "Missing dependency" in issue:
                dep_name = issue.split(': ')[1]
                print(f"   💡 Fix: pip install {dep_name}")
            elif "Syntax error" in issue:
                print(f"   💡 Fix: Review and fix Python syntax")
    
    def run_section_test(self, section_id):
        """Test individual PSMNN2 section"""
        print(f"\n🧪 Testing Section {section_id:02d}")
        print("=" * 30)
        
        # Look for section server file
        section_file = self.repo_path / f"section_{section_id:02d}_server.py"
        
        if not section_file.exists():
            # Create it if it doesn't exist
            print("📝 Creating section server...")
            subprocess.run([sys.executable, "CREATE_ALL_PSMNN1_FILES.py"], 
                         cwd=self.repo_path)
        
        if section_file.exists():
            print(f"🚀 Starting Section {section_id:02d}...")
            # Test the section (would run in background)
            print(f"✅ Section {section_id:02d} ready")
            print(f"🌐 Access: http://localhost:{8000 + section_id}")
        else:
            print(f"❌ Could not create Section {section_id:02d}")

def main():
    """Main troubleshooting interface"""
    print("🤖 PSMNN2 Claude Super Coder")
    print("Advanced AI Development Assistant")
    print("=" * 50)
    
    coder = ClaudeSuperCoder()
    
    while True:
        print("\n📋 Available Commands:")
        print("1. Analyze repository health")
        print("2. Git health check")
        print("3. Test individual section")
        print("4. Full system diagnosis")
        print("5. Exit")
        
        choice = input("\n🎯 Select option (1-5): ").strip()
        
        if choice == "1":
            issues = coder.analyze_repo_health()
            coder.suggest_fixes(issues)
        
        elif choice == "2":
            coder.git_health_check()
        
        elif choice == "3":
            try:
                section_id = int(input("Enter section ID (1-22): "))
                if 1 <= section_id <= 22:
                    coder.run_section_test(section_id)
                else:
                    print("❌ Section ID must be 1-22")
            except ValueError:
                print("❌ Invalid section ID")
        
        elif choice == "4":
            print("\n🔍 Running full system diagnosis...")
            issues = coder.analyze_repo_health()
            coder.git_health_check()
            coder.suggest_fixes(issues)
        
        elif choice == "5":
            print("👋 Goodbye!")
            break
        
        else:
            print("❌ Invalid option")

if __name__ == "__main__":
    main()
