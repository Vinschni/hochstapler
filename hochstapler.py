import math
import random
import cairosvg

def generate_hochstapler_board():
    """Generate an SVG board game map for Hochstapler (Stacker) game"""
    
    # A4 dimensions in millimeters converted to pixels (at 96 DPI)
    # A4 = 210mm x 297mm = 793.7 x 1122.5 pixels
    width = 793.7
    height = 1122.5
    
    # CONFIGURABLE SETTINGS
    path_length = 40  # Change this number to adjust path length
    
    # Generate completely random path spaces
    def generate_random_path(length):
        # Pool of all possible values - balanced for good gameplay
        possible_values = [
            1, 1, 1, 1, 1, 1,      # 6 x +1
            2, 2, 2, 2,            # 4 x +2
            3, 3,                  # 2 x +3
            4,                     # 1 x +4
            -1, -1, -1, -1,        # 4 x -1
            -2, -2, -2,            # 3 x -2
            -3, -3,                # 2 x -3
            -4                     # 1 x -4
        ]
        
        path = []
        for _ in range(length):
            value = random.choice(possible_values)
            path.append(value)
        
        return path
    
    # Generate the random path
    values = generate_random_path(path_length)
    
    # Create path_spaces with start, generated values, and goal
    path_spaces = [("START", "start")]
    for value in values:
        label = f"+{value}" if value > 0 else str(value)
        path_spaces.append((label, value))
    path_spaces.append(("ZIEL", "goal"))
    
    # Calculate positions in a rectangular spiral
    margin = 80
    space_size = 60
    spacing = 50  # Space between individual game pieces along the path
    spiral_spacing = 100  # Space between different spiral layers/rings
    
    positions = []
    
    # Create rectangular spiral from outside to inside
    top = margin
    left = margin
    bottom = height - margin - space_size
    right = width - margin - space_size
    
    direction = 0  # 0=right, 1=down, 2=left, 3=up
    x, y = left, top
    space_idx = 0
    
    while space_idx < len(path_spaces) and top <= bottom and left <= right:
        if direction == 0:  # Moving right
            while x <= right and space_idx < len(path_spaces):
                label, value = path_spaces[space_idx]
                positions.append((x, y, label, value))
                space_idx += 1
                x += space_size + spacing
            x -= space_size + spacing
            y += spiral_spacing
            top += spiral_spacing
            direction = 1
            
        elif direction == 1:  # Moving down
            while y <= bottom and space_idx < len(path_spaces):
                label, value = path_spaces[space_idx]
                positions.append((x, y, label, value))
                space_idx += 1
                y += space_size + spacing
            y -= space_size + spacing
            x -= spiral_spacing
            right -= spiral_spacing
            direction = 2
            
        elif direction == 2:  # Moving left
            while x >= left and space_idx < len(path_spaces):
                label, value = path_spaces[space_idx]
                positions.append((x, y, label, value))
                space_idx += 1
                x -= space_size + spacing
            x += space_size + spacing
            y -= spiral_spacing
            bottom -= spiral_spacing
            direction = 3
            
        elif direction == 3:  # Moving up
            while y >= top and space_idx < len(path_spaces):
                label, value = path_spaces[space_idx]
                positions.append((x, y, label, value))
                space_idx += 1
                y -= space_size + spacing
            y += space_size + spacing
            x += spiral_spacing
            left += spiral_spacing
            direction = 0
    
    # Start building SVG
    svg_parts = []
    svg_parts.append(f'<?xml version="1.0" encoding="UTF-8"?>')
    svg_parts.append(f'<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">')
    
    # Background
    svg_parts.append(f'<rect width="{width}" height="{height}" fill="white"/>')
    
    # Title
    svg_parts.append(f'<text x="{width/2}" y="45" font-family="Arial, sans-serif" font-size="36" font-weight="bold" text-anchor="middle" fill="#2C3E50">HOCHSTAPLER</text>')
    
    # Draw connecting lines between spaces
    svg_parts.append('<g id="paths">')
    for i in range(len(positions) - 1):
        x1, y1, _, _ = positions[i]
        x2, y2, _, _ = positions[i + 1]
        cx1, cy1 = x1 + space_size/2, y1 + space_size/2
        cx2, cy2 = x2 + space_size/2, y2 + space_size/2
        
        svg_parts.append(f'<line x1="{cx1}" y1="{cy1}" x2="{cx2}" y2="{cy2}" stroke="#95A5A6" stroke-width="8" stroke-linecap="round"/>')
    svg_parts.append('</g>')
    
    # Draw spaces
    svg_parts.append('<g id="spaces">')
    for i, (x, y, label, value) in enumerate(positions):
        # Determine color based on value
        if value == "start":
            fill_color = "#2ECC71"
            text_color = "white"
        elif value == "goal":
            fill_color = "#F39C12"
            text_color = "white"
        elif isinstance(value, int) and value > 0:
            fill_color = "#3498DB"
            text_color = "white"
        elif isinstance(value, int) and value < 0:
            fill_color = "#E74C3C"
            text_color = "white"
        else:
            fill_color = "#ECF0F1"
            text_color = "#2C3E50"
        
        # Draw space
        svg_parts.append(f'<rect x="{x}" y="{y}" width="{space_size}" height="{space_size}" rx="8" fill="{fill_color}" stroke="#34495E" stroke-width="3"/>')
        
        # Add space number in corner
        if value != "start" and value != "goal":
            svg_parts.append(f'<text x="{x + 6}" y="{y + 14}" font-family="Arial, sans-serif" font-size="9" fill="{text_color}" opacity="0.6">{i}</text>')
        
        # Add label
        if value == "start" or value == "goal":
            svg_parts.append(f'<text x="{x + space_size/2}" y="{y + space_size/2 + 7}" font-family="Arial, sans-serif" font-size="16" font-weight="bold" text-anchor="middle" fill="{text_color}">{label}</text>')
        else:
            svg_parts.append(f'<text x="{x + space_size/2}" y="{y + space_size/2 + 10}" font-family="Arial, sans-serif" font-size="24" font-weight="bold" text-anchor="middle" fill="{text_color}">{label}</text>')
    
    svg_parts.append('</g>')
    
    svg_parts.append('</svg>')
    
    return '\n'.join(svg_parts)

def convert_svg_to_pdf(svg_content, output_filename):
    """Convert SVG content to PDF using CairoSVG"""
    try:
        cairosvg.svg2pdf(bytestring=svg_content.encode('utf-8'), write_to=output_filename)
        return True
    except Exception as e:
        print(f"Error converting to PDF: {e}")
        return False

# Generate the board
svg_content = generate_hochstapler_board()

# Save SVG file
svg_filename = 'hochstapler_board.svg'
pdf_filename = 'hochstapler_board.pdf'

with open(svg_filename, 'w', encoding='utf-8') as f:
    f.write(svg_content)

print("Board game map generated successfully!")
print(f"SVG file saved as: {svg_filename}")

# Convert to PDF
if convert_svg_to_pdf(svg_content, pdf_filename):
    print(f"PDF file saved as: {pdf_filename}")
    print("Size: A4 (210mm x 297mm)")
else:
    print("PDF conversion failed. SVG file is still available.")
    print("To convert manually: Open hochstapler_board.svg in a browser and print to PDF")