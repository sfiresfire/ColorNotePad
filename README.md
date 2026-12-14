# ColorNotepad

A simple Python notepad application with a colorful interface and useful text-editing features.

<img width="1366" height="768" alt="Screenshot_2026-09-07_21_42_53" src="https://github.com/user-attachments/assets/42657794-4e4d-4cc0-8ffe-0c647c3c04b5" />
## Features

* 📝 Create and edit text
* 🎨 Colorful notepad interface
* 📂 Work with text files
* 💾 Save your notes
* 📋 Copy and paste text
* 🧹 Clear the notepad
* 🖥️ Simple graphical user interface

## Requirements

* Python 3
* Tkinter

## Installation

Clone the repository:

```Green Code
git clone https://github.com/sfiresfire/ColorNotepad.git
```

Go into the project folder:

```bash
cd ColorNotepad
```

Run the program:

```bash
python3 ToolPad_fixed2.py
```

## Project Files

```text
ColorNotepad/
├── ToolPad_fixed2.py
└── README.md
```

## About

ColorNotepad is a Python-based notepad project designed to provide a simple and easy-to-use text editor with a colorful interface.

This project is open source and can be modified and improved by anyone.

## Future Improvements

* More text colors
* More fonts
* Dark mode
* Better file management
* Keyboard shortcuts
* Additional editing tools
* Custom themes

## License

This project is currently available for personal and educational use.
# ColorNotepad

A Python desktop notepad application for Kali Linux.

## Project Files

```text
ColorNotepad/
├── ToolPad_fixed2.py
├── toolpad_icon.png
└── README.md
```

- `ToolPad_fixed2.py` — Main application.
- `toolpad_icon.png` — Desktop application icon.
- `README.md` — Project documentation.

## Requirements

- Kali Linux
- Python 3
- Tkinter

## Installation

Make sure Python and Tkinter are installed:

```bash
sudo apt update
sudo apt install python3 python3-tk
```

## Running ColorNotepad

Open a terminal and enter:

```bash
cd ~/ColorNotepad
python3 ToolPad_fixed2.py
```

## Desktop Launcher

ColorNotepad includes a desktop launcher so you can open the application without using the terminal.

The launcher is named:

```text
ToolPad.desktop
```

It uses the following settings:

- **Application:** ColorNotepad
- **Program:** `ToolPad_fixed2.py`
- **Icon:** `toolpad_icon.png`
- **Terminal:** Disabled

### Create the Desktop Launcher

If you need to recreate the launcher, run:

```bash
mkdir -p ~/Desktop

cat > ~/Desktop/ToolPad.desktop <<'EOF'
[Desktop Entry]
Version=1.0
Type=Application
Name=ColorNotepad
Comment=Colorful Python Notepad
Exec=python3 /home/housegeeky/ColorNotepad/ToolPad_fixed2.py
Path=/home/housegeeky/ColorNotepad
Icon=/home/housegeeky/ColorNotepad/toolpad_icon.png
Terminal=false
Categories=Utility;
StartupNotify=true
EOF

chmod +x ~/Desktop/ToolPad.desktop
gio set ~/Desktop/ToolPad.desktop metadata::trusted true
```

You can now launch ColorNotepad by double-clicking its desktop icon.

## Project Location

```text
/home/housegeeky/ColorNotepad/
```

## Important

Keep `ToolPad_fixed2.py` as the main working version of the application. The desktop launcher is configured to open this file.
## Author

Created by **housegeeky**
