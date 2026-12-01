# Spining-Apple
<img width="969" height="951" alt="Screenshot From 2026-11-30 15-45-49" src="https://github.com/user-attachments/assets/f1b275d0-2da1-4c8b-b10c-11adc4c8e71f" />

# 🍎 Spinning Apple

A colorful 3D apple that spins inside your terminal, drawn entirely with ASCII characters in Python.

<!-- Add a screenshot or GIF of the apple here, for example: -->
<!-- ![Spinning apple demo](demo.gif) -->

## Features

- Real-time 3D rotation rendered as ASCII art
- Shading with characters like `$ # * ! = ; : ~ -` to give the apple depth
- Full color: a red apple with a green leaf and brown stem
- Runs right in your terminal, no GUI or browser needed
- One single Python file

## Requirements

- Python 3
- A terminal that supports ANSI colors (most modern terminals do: Linux, macOS, Windows Terminal)

## Getting started

Clone the repo:

```bash
git clone https://github.com/worthyforthe428-netizen/Spining-Apple.git
cd Spining-Apple
```

Run it:

```bash
python spinning_apple.py
```

Press `Ctrl+C` to stop.

## Tips

- Make your terminal window bigger or zoom out for a smoother, more detailed apple.
- A dark terminal background makes the colors look best.

## How it works

The apple is modeled as a 3D shape made of points. Every frame, the points are rotated, projected onto the 2D terminal screen, and given a brightness based on how much light hits them. Brighter spots get denser characters (like `$` and `#`), darker spots get lighter ones (like `.` and `-`), and the result is drawn to the terminal over and over to make it spin.

## Contributing

Ideas, fixes and other fruit are welcome. Feel free to open an issue or a pull request.
