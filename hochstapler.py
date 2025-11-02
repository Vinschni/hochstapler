import random
import math

def generate_hochstapler_board():
    """Generate an SVG board game map for Hochstapler (Stacker) game"""
    
    # A4 dimensions in millimeters converted to pixels (at 96 DPI)
    # A4 = 210mm x 297mm = 793.7 x 1122.5 pixels
    width = 793.7
    height = 1122.5
    
    # Define the path spaces with their actions
    # Positive numbers = add blocks, negative = remove blocks, 0 = special spaces
    path_spaces = [
        ("START", "start"),
        ("+2", 2), ("+1", 1), ("+3", 3), ("-1", -1),
        ("+2", 2), ("+1", 1), ("+2", 2), ("+3", 3),
        ("-2", -2), ("+1", 1), ("+4", 4), ("+2", 2),
        ("+1", 1), ("-1", -1), ("+3", 3), ("+2", 2),
        ("+1", 1), ("-2", -2), ("+2", 2), ("+3", 3),
        ("+1", 1), ("+2", 2), ("-1", -1), ("+3", 3),
        ("+2", 2), ("+1", 1), ("+4", 4), ("-2", -2),
        ("+3", 3), ("ZIEL", "goal")
    ]
    
    # Calculate path positions in a winding snake pattern
    margin = 60
    space_size = 70
    spaces_per_row = 6
    rows_needed = math.ceil(len(path_spaces) / spaces_per_row)
    
    positions = []
    for i, (label, value) in enumerate(path_spaces):
        row = i // spaces_per_row
        col = i % spaces_per_row
        
        # Snake pattern: reverse direction on odd rows
        if row % 2 == 1:
            col = spaces_per_row - 1 - col
        
        x = margin + col * (space_size + 20)
        y = margin + row * (space_size + 30)
        
        positions.append((x, y, label, value))
    
    # Start building SVG
    svg_parts = []
    svg_parts.append(f'<?xml version="1.0" encoding="UTF-8"?>')
    svg_parts.append(f'<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">')
    
    # Background
    svg_parts.append(f'<rect width="{width}" height="{height}" fill="#FFF8DC"/>')
    
    # Title
    svg_parts.append(f'<text x="{width/2}" y="35" font-family="Arial, sans-serif" font-size="32" font-weight="bold" text-anchor="middle" fill="#2C3E50">HOCHSTAPLER</text>')
    svg_parts.append(f'<text x="{width/2}" y="55" font-family="Arial, sans-serif" font-size="14" text-anchor="middle" fill="#7F8C8D">(Stacker - Build the Highest Tower!)</text>')
    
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
        svg_parts.append(f'<rect x="{x}" y="{y}" width="{space_size}" height="{space_size}" rx="10" fill="{fill_color}" stroke="#34495E" stroke-width="3"/>')
        
        # Add space number in corner
        if value != "start" and value != "goal":
            svg_parts.append(f'<text x="{x + 8}" y="{y + 16}" font-family="Arial, sans-serif" font-size="10" fill="{text_color}" opacity="0.7">{i}</text>')
        
        # Add label
        if value == "start" or value == "goal":
            svg_parts.append(f'<text x="{x + space_size/2}" y="{y + space_size/2 + 8}" font-family="Arial, sans-serif" font-size="18" font-weight="bold" text-anchor="middle" fill="{text_color}">{label}</text>')
        else:
            # Draw block icon for positive numbers
            if isinstance(value, int) and value > 0:
                svg_parts.append(f'<rect x="{x + space_size/2 - 12}" y="{y + 15}" width="24" height="20" rx="2" fill="white" opacity="0.3" stroke="white" stroke-width="2"/>')
            
            svg_parts.append(f'<text x="{x + space_size/2}" y="{y + space_size/2 + 12}" font-family="Arial, sans-serif" font-size="28" font-weight="bold" text-anchor="middle" fill="{text_color}">{label}</text>')
    
    svg_parts.append('</g>')
    
    # Legend
    legend_y = height - 140
    svg_parts.append(f'<rect x="40" y="{legend_y}" width="300" height="120" rx="10" fill="white" stroke="#34495E" stroke-width="2"/>')
    svg_parts.append(f'<text x="190" y="{legend_y + 25}" font-family="Arial, sans-serif" font-size="16" font-weight="bold" text-anchor="middle" fill="#2C3E50">Legend</text>')
    
    # Legend items
    legend_items = [
        (60, legend_y + 50, "#3498DB", "+N: Add N blocks"),
        (60, legend_y + 75, "#E74C3C", "-N: Remove N blocks"),
        (60, legend_y + 100, "#2ECC71", "START: Begin here")
    ]
    
    for lx, ly, color, text in legend_items:
        svg_parts.append(f'<rect x="{lx}" y="{ly - 12}" width="20" height="20" rx="3" fill="{color}"/>')
        svg_parts.append(f'<text x="{lx + 30}" y="{ly + 3}" font-family="Arial, sans-serif" font-size="12" fill="#2C3E50">{text}</text>')
    
    # Instructions
    instructions_y = height - 140
    instructions_x = 380
    svg_parts.append(f'<rect x="{instructions_x}" y="{instructions_y}" width="370" height="120" rx="10" fill="white" stroke="#34495E" stroke-width="2"/>')
    svg_parts.append(f'<text x="{instructions_x + 185}" y="{instructions_y + 25}" font-family="Arial, sans-serif" font-size="16" font-weight="bold" text-anchor="middle" fill="#2C3E50">How to Play</text>')
    
    instructions = [
        "1. Roll dice and move your piece",
        "2. Follow the space instructions",
        "3. Build your LEGO tower higher!",
        "4. Highest tower at ZIEL wins!"
    ]
    
    for idx, instruction in enumerate(instructions):
        svg_parts.append(f'<text x="{instructions_x + 20}" y="{instructions_y + 50 + idx * 18}" font-family="Arial, sans-serif" font-size="11" fill="#2C3E50">{instruction}</text>')
    
    svg_parts.append('</svg>')
    
    return '\n'.join(svg_parts)

# Generate the board
svg_content = generate_hochstapler_board()

# Save to file
with open('hochstapler_board.svg', 'w', encoding='utf-8') as f:
    f.write(svg_content)

print("Board game map generated successfully!")
print("File saved as: hochstapler_board.svg")
print("Size: A4 (210mm x 297mm)")