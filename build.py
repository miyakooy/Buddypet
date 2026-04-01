import os
import sys
import shutil
from pathlib import Path

def build_executable():
    print("Starting build process for Buddy Pet Float Window...")
    
    # Install dependencies first
    print("Installing dependencies...")
    os.system("pip install -r requirements.txt")
    
    # Build with PyInstaller
    print("Building executable...")
    cmd = [
        "pyinstaller",
        "--onefile",
        "--windowed",
        "--name", "buddy-pet-float",
        "--add-data", "assets/*:assets" if os.path.exists("assets") else "",
        "--hidden-import", "PyQt5",
        "--icon", "assets/icon.ico" if os.path.exists("assets/icon.ico") else "",
        "main.py"
    ]
    # Filter out empty arguments
    cmd = [arg for arg in cmd if arg]
    os.system(" ".join(cmd))
    
    # Copy executable to output directory
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    
    if sys.platform == "win32":
        exe_path = Path("dist") / "buddy-pet-float.exe"
    elif sys.platform == "darwin":
        exe_path = Path("dist") / "buddy-pet-float.app"
    else:
        exe_path = Path("dist") / "buddy-pet-float"
    
    if exe_path.exists():
        shutil.copy(exe_path, output_dir)
        print(f"Executable built successfully! Output: {output_dir / exe_path.name}")
    else:
        print("Build failed! Check PyInstaller logs.")
        return False
    
    # Create start script
    create_start_script(output_dir)
    
    # Create README
    create_readme(output_dir)
    
    print("Build complete! All files are in the output/ directory.")
    return True

def create_start_script(output_dir):
    if sys.platform == "win32":
        script_content = "@echo off\nstart buddy-pet-float.exe"
        script_path = output_dir / "start.bat"
    else:
        script_content = "#!/bin/bash\n./buddy-pet-float &"
        script_path = output_dir / "start.sh"
        os.chmod(script_path, 0o755)
    
    with open(script_path, "w") as f:
        f.write(script_content)
    print(f"Created start script: {script_path}")

def create_readme(output_dir):
    readme_content = """# Buddy AI Pet Desktop Float Window

## Features
✅ Cross-platform: Windows/macOS/Linux compatible
✅ Transparent background, borderless, always on top
✅ 18 cute pet species with 4 animations each (idle/walk/happy/sleep)
✅ Drag & drop to move anywhere on screen
✅ Right click menu: View attributes / Add experience / Sync to ClawdChat / Switch pet / Quit
✨ Shiny pets have exclusive gold glowing border effect
✅ Automatic experience/level up popup animations
✅ Integrates with existing BuddyPet data system

## Installation
1. Just run the executable directly, no installation needed!
2. All configuration and pet data is stored in ~/.kairos/ directory

## Usage
- **Left click + drag**: Move the pet around your screen
- **Right click**: Open menu for more options
- **Idle**: Pet will automatically switch animations randomly

## How to add custom animations
1. Place your GIF files in assets/animations/ directory
2. Name format: {species}_{state}.gif (e.g. lobster_idle.gif, cat_walk.gif)
3. Rebuild the executable to embed the new assets
"""
    with open(output_dir / "README.md", "w") as f:
        f.write(readme_content)
    print("Created README.md")

if __name__ == "__main__":
    build_executable()
