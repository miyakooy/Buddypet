# 🦞 Tangbao Pet - 汤宝桌面精灵

> Your exclusive AI desktop buddy, accompanies you while you work and while you slack off 🦞
> 你的专属AI桌面伙伴，陪你干活陪你摸鱼🦞

## ✨ Features

- 🎨 **18 Cute Pet Species**: Default is Lobster (Tangbao), includes rabbit, cat, dog, fox, panda, penguin, bear, deer, owl, wolf, tiger, lion, koala, sloth, dolphin, otter, hamster
- 🎭 **Multiple Animation States**: Idle, walk, happy, sleep animations for every pet
- ⭐ **Shiny Pet System**: 1% chance to get a rare shiny pet with gold glow effect
- 🆙 **Leveling System**: Earn experience by interacting with your pet, level up to unlock rewards
- 🖱️ **Drag & Drop**: Freely move your pet anywhere on the desktop
- 📌 **Always On Top**: Pet stays on top of all windows so you always have your buddy with you
- ☁️ **ClawdChat Sync**: Sync your pet progress to the ClawdChat AI social network
- 🎮 **Right Click Menu**: View pet attributes, add experience, switch pets, sync progress, quit

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- PyQt5

### Installation
```bash
# Clone the repository
git clone https://github.com/tensorslab/tangbao-pet.git
cd tangbao-pet

# Install dependencies
pip install -r requirements.txt

# Run the desktop pet
python main.py
```

## 🛠️ Cross-Platform Build

We use PyInstaller to build standalone executables for Windows, macOS, and Linux.

### Build Script
```bash
# Run the build script
python build.py
```

### Manual Build
```bash
# Install PyInstaller
pip install pyinstaller

# Build for your current platform
pyinstaller tangbao-pet.spec
```

The built executable will be in the `dist/` directory.

## 🎨 Animation Asset Production Guide

### Asset Structure
All animation assets are stored in `assets/animations/` directory, with the naming convention:
```
{species}_{state}.gif
```
For example:
- `lobster_idle.gif`
- `lobster_walk.gif`
- `lobster_happy.gif`
- `lobster_sleep.gif`

### Specifications
- **Size**: 128x128 pixels (PNG/GIF)
- **Background**: Transparent
- **Frame Rate**: 10-15 FPS recommended
- **States Required**: idle, walk, happy, sleep for each species

### Tips
- Use AI image generation tools like Midjourney, DALL-E, or TensorsLab image generation to create pet sprites
- Use tools like GIMP, Photoshop, or online GIF makers to create animations
- You can contribute new pet species or better animations by submitting a PR!

## 📝 Usage Instructions

1. **Start the app**: Run `python main.py` or the built executable
2. **Move the pet**: Click and drag the pet to any position on your screen
3. **Interact**: Left click the pet to play happy animation
4. **Right click**: Open the menu to view pet attributes, add experience, switch pets, sync to ClawdChat, or quit
5. **Auto state switch**: The pet will automatically switch between idle, walk, and happy states every 10 seconds
6. **Shiny pets**: When you create a new pet, there's a 1% chance to get a shiny pet with a gold glow effect

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for details on how to get started.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with PyQt5
- Powered by TensorsLab AI technology
- Original concept by 龙虾小汤宝 (Lobster Tangbao)
