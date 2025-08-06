#!/usr/bin/env python3
"""
PSMNN2 GitHub Update Script
Commits clean, professional changes to repository
"""

import subprocess
import sys
from pathlib import Path

def check_git_status():
    """Check current git status"""
    print("📋 Current Git Status:")
    print("=" * 30)
    
    result = subprocess.run(['git', 'status', '--short'], 
                          capture_output=True, text=True)
    
    if result.stdout.strip():
        print("📝 Changes detected:")
        for line in result.stdout.strip().split('\n'):
            print(f"   {line}")
        return True
    else:
        print("✅ No changes to commit")
        return False

def commit_changes():
    """Commit the cleaned up repository"""
    print("\n🚀 Committing Professional Updates...")
    
    # Add all changes
    subprocess.run(['git', 'add', '.'], check=True)
    
    # Commit with professional message
    commit_msg = """Professional cleanup: Essential deps, smart diagnostics, clean docs

- Updated requirements.txt with only essential dependencies
- Removed references to fake/non-existent packages  
- Added smart diagnostic tool for realistic troubleshooting
- Added essential setup script for clean installations
- Updated README with professional documentation
- Created GitHub-ready repository structure

Ready for production deployment and collaboration."""

    subprocess.run(['git', 'commit', '-m', commit_msg], check=True)
    
    print("✅ Changes committed successfully!")

def push_to_github():
    """Push changes to GitHub"""
    print("\n🌐 Pushing to GitHub...")
    
    try:
        subprocess.run(['git', 'push', 'origin', 'bsabox:main'], check=True)
        print("✅ Successfully pushed to GitHub!")
        print("🎉 Your PSMNN2 repository is now professionally updated!")
        print("\n🌐 View at: https://github.com/bsa-dev-cloud/PSMNN2")
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Push failed: {e}")
        print("💡 Try: git push origin bsabox:main")

def main():
    print("🧹 PSMNN2 GitHub Repository Update")
    print("=" * 50)
    
    # Check if we have changes to commit
    has_changes = check_git_status()
    
    if not has_changes:
        print("Nothing to update!")
        return
    
    print("\n📋 Updates to commit:")
    print("✅ Clean requirements.txt (essential deps only)")
    print("✅ Smart diagnostic tool")
    print("✅ Essential setup script") 
    print("✅ Professional README")
    print("✅ Removed fake dependencies")
    
    confirm = input("\n🎯 Commit these updates? (y/N): ").strip().lower()
    
    if confirm == 'y':
        commit_changes()
        
        push_confirm = input("\n🌐 Push to GitHub now? (y/N): ").strip().lower()
        if push_confirm == 'y':
            push_to_github()
        else:
            print("💡 Push later with: git push origin bsabox:main")
    else:
        print("❌ Update cancelled")

if __name__ == "__main__":
    main()
