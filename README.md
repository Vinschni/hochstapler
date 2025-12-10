# Hochstapler Board Game Generator

A Python script that generates printable board game layouts for the "Hochstapler" (Stacker/Impostor) game. The script creates randomized game boards in both SVG and PDF formats, ready for printing on A4 paper.

## Overview

This script generates a board game with:
- **Start space** (green) - Where players begin
- **Random point spaces** - Numbered spaces with positive/negative values
- **Goal space** (orange) - The finish line
- **Spiral layout** - Spaces arranged in a rectangular spiral pattern

## Example Output

Here's what a generated board looks like:

![Example Hochstapler Board](hochstapler_board.svg)

The board features a spiral path connecting numbered spaces from START to GOAL, with each space showing point values that affect player progression.

## Features

- 🎲 **Randomized gameplay** - Each board generation creates a unique path
- 📐 **A4 format** - Designed for standard paper printing (210mm × 297mm)
- 🎨 **Color-coded spaces** - Visual distinction for different space types
- 📄 **Dual output** - Generates both SVG and PDF files
- ⚙️ **Configurable** - Easy to adjust path length and other parameters

## Requirements

Install the required Python package:

```bash
pip install cairosvg
```

## Usage

Simply run the script to generate a new board:

```bash
python hochstapler.py
```

This will create two files:
- `hochstapler_board.svg` - Vector graphics file
- `hochstapler_board.pdf` - Print-ready PDF file

## Game Board Layout

### Space Types

| Color | Type | Description |
|-------|------|-------------|
| 🟢 Green | START | Starting position for all players |
| 🔵 Blue | Positive | Spaces with +1, +2, +3, or +4 points |
| 🔴 Red | Negative | Spaces with -1, -2, -3, or -4 points |
| 🟠 Orange | GOAL | Final destination space |

### Point Distribution

The game uses a balanced distribution of point values:
- **+1 points**: 6 spaces (most common)
- **+2 points**: 4 spaces
- **+3 points**: 2 spaces
- **+4 points**: 1 space
- **-1 points**: 4 spaces
- **-2 points**: 3 spaces
- **-3 points**: 2 spaces
- **-4 points**: 1 space (rarest)

## Customization

You can modify the game by editing these variables in [`hochstapler.py`](hochstapler.py:14):

```python
path_length = 40  # Change this number to adjust path length
```

Other customizable parameters:
- `space_size` - Size of individual game spaces
- `spacing` - Distance between spaces
- `spiral_spacing` - Distance between spiral layers

## File Output

- **SVG file**: Vector format, can be opened in web browsers or vector graphics software
- **PDF file**: Ready for printing, maintains exact A4 dimensions

## Troubleshooting

If PDF conversion fails:
1. The SVG file will still be generated
2. Open `hochstapler_board.svg` in any web browser
3. Use the browser's "Print to PDF" function as an alternative

## Technical Details

- **Board dimensions**: 793.7 × 1122.5 pixels (A4 at 96 DPI)
- **Layout algorithm**: Rectangular spiral from outside to inside
- **Font**: Arial, sans-serif with multiple sizing for readability
- **Path visualization**: Connected spaces with rounded lines

## Dependencies

- **Python 3.x**
- **cairosvg** - For SVG to PDF conversion

## License

This script generates board games for personal and educational use.