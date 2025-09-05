# HSV Color Range Reference for Neon Color Detection
"""
HSV Color Ranges used in the Neon Color Detector

HSV Format: [Hue, Saturation, Value]
- Hue: 0-179 (OpenCV uses 180° instead of 360° for 8-bit storage)
- Saturation: 0-255 (0 = grayscale, 255 = fully saturated)
- Value: 0-255 (0 = black, 255 = brightest)

Neon colors are characterized by:
- High Saturation (200-255): Very pure, vivid colors
- High Value (200-255): Bright, not dark or dim
- Specific Hue ranges for each color
"""

# Dark Blue Background (target background)
DARK_BLUE_RANGE = {
    'lower': [100, 50, 20],   # Darker, less saturated blues
    'upper': [130, 255, 100],
    'description': 'Dark blue backgrounds, navy, deep blue'
}

# Neon Color Ranges
NEON_COLORS = {
    'neon_green': {
        'hue_range': [60, 80],      # Green hues
        'lower': [60, 200, 200],    
        'upper': [80, 255, 255],
        'examples': ['Lime green', 'Electric green', 'Fluorescent green']
    },

    'neon_pink_magenta': {
        'hue_range': [140, 170],    # Magenta/Pink hues
        'lower': [140, 200, 200],
        'upper': [170, 255, 255],
        'examples': ['Hot pink', 'Electric magenta', 'Fluorescent pink']
    },

    'neon_yellow': {
        'hue_range': [20, 30],      # Yellow hues
        'lower': [20, 200, 200],
        'upper': [30, 255, 255],
        'examples': ['Electric yellow', 'Fluorescent yellow', 'Highlighter yellow']
    },

    'neon_cyan': {
        'hue_range': [85, 95],      # Cyan hues
        'lower': [85, 200, 200],
        'upper': [95, 255, 255],
        'examples': ['Electric cyan', 'Bright turquoise', 'Fluorescent aqua']
    },

    'neon_orange': {
        'hue_range': [5, 15],       # Orange hues
        'lower': [5, 200, 200],
        'upper': [15, 255, 255],
        'examples': ['Electric orange', 'Safety orange', 'Fluorescent orange']
    }
}

# Tips for adjusting detection:
"""
To make detection more/less sensitive:

1. More Sensitive (detect more colors):
   - Lower the saturation minimum (e.g., 150 instead of 200)
   - Lower the value minimum (e.g., 150 instead of 200)
   - Widen hue ranges

2. Less Sensitive (detect only very bright neons):
   - Raise saturation minimum (e.g., 240 instead of 200)
   - Raise value minimum (e.g., 240 instead of 200)
   - Narrow hue ranges

3. Different lighting conditions:
   - Lower value ranges for dim lighting
   - Adjust saturation for color purity requirements
"""
