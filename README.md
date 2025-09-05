# Neon Color Detection Program Setup & Usage Guide

## Overview
This program uses your device camera to detect neon colors appearing above dark blue backgrounds in real-time. It's built with Python and OpenCV, utilizing HSV color space for accurate color detection.

## Installation

### Prerequisites
- Python 3.7 or higher
- A working camera (webcam, built-in camera, or USB camera)
- pip (Python package installer)

### Step-by-Step Installation

1. **Download the program files:**
   - `neon_color_detector.py` - Main detection program
   - `hsv_color_reference.py` - HSV color ranges reference
   - `requirements.txt` - Required packages

2. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```
   
   Or install manually:
   ```bash
   pip install opencv-python numpy
   ```

3. **Verify camera access:**
   - Ensure your camera is connected and working
   - No other applications are using the camera

## Usage

### Basic Usage
```bash
python neon_color_detector.py
```

### Advanced Usage
```bash
# Start with debug windows enabled
python neon_color_detector.py --debug
```

### Controls
- **'q'** - Quit the program
- **'d'** - Toggle debug windows on/off

## How It Works

### Detection Process
1. **Camera Capture**: Captures real-time video from your device camera
2. **Color Space Conversion**: Converts BGR to HSV for better color detection
3. **Background Detection**: Identifies dark blue background areas
4. **Neon Color Detection**: Detects bright, saturated neon colors
5. **Intersection Analysis**: Determines if neon colors appear over dark blue areas
6. **Visual Feedback**: Shows detection results with statistics

### Supported Neon Colors
- **Neon Green** - Bright lime/electric green
- **Neon Pink/Magenta** - Hot pink, electric magenta
- **Neon Yellow** - Fluorescent/highlighter yellow
- **Neon Cyan** - Electric cyan, bright turquoise
- **Neon Orange** - Safety orange, fluorescent orange
- **Electric Blue** - Bright electric blue

### Dark Blue Background Detection
- Targets navy blue, dark blue, deep blue backgrounds
- HSV range: Hue 100-130°, Saturation 50-255, Value 20-100

## Understanding the Interface

### Main Window Display
- **Detection Status**: Shows if neon colors are detected over dark blue
- **Coverage Statistics**: Percentage of neon colors over dark blue background
- **Detected Colors List**: Shows which neon colors are currently detected
- **Pixel Counts**: Number of pixels detected for each color

### Debug Windows (Optional)
- **Dark Blue Background Mask**: Shows detected dark blue areas in white
- **Neon Colors Combined**: Shows all detected neon colors
- **Intersection Mask**: Shows overlap of neon colors and dark blue background

## Customization

### Adjusting Sensitivity

To modify detection sensitivity, edit the HSV ranges in `neon_color_detector.py`:

**More Sensitive Detection:**
```python
# Lower saturation/value minimums
'lower': np.array([60, 150, 150])  # Instead of [60, 200, 200]
```

**Less Sensitive Detection:**
```python
# Higher saturation/value minimums
'lower': np.array([60, 240, 240])  # Instead of [60, 200, 200]
```

**Adjust Detection Threshold:**
```python
# In detect_neon_colors method
if pixel_count > 50:  # Lower for more sensitivity (was 100)
```

### Adding New Colors

To add new neon colors, add entries to the `neon_colors` dictionary:

```python
'neon_purple': {
    'lower': np.array([120, 200, 200]),
    'upper': np.array([140, 255, 255]),
    'color_bgr': (255, 0, 128),
    'description': 'Neon Purple'
}
```

## Troubleshooting

### Camera Issues
**Problem**: "Could not open camera" error
**Solutions**:
- Check if camera is connected and working
- Close other applications using the camera
- Try different camera indices (the program automatically tries 0-3)
- On Linux, ensure proper permissions for camera access

### Performance Issues
**Problem**: Slow frame rate or lag
**Solutions**:
- Lower camera resolution in code
- Close unnecessary applications
- Ensure adequate lighting for better detection
- Use a computer with better processing power

### Detection Issues
**Problem**: Colors not being detected
**Solutions**:
- Ensure adequate lighting
- Check if colors are truly "neon" (bright and saturated)
- Adjust HSV ranges for your specific colors
- Use debug mode to see detection masks

**Problem**: False positive detections
**Solutions**:
- Increase detection thresholds
- Adjust HSV ranges to be more restrictive
- Improve lighting conditions
- Ensure dark blue background is actually dark blue

### Lighting Conditions
- **Good Lighting**: Natural daylight or bright white LED lighting
- **Avoid**: Dim lighting, colored lighting, direct sunlight causing glare
- **Background**: Use consistent dark blue background for best results

## Technical Details

### HSV Color Space
- **Hue**: 0-179° (color type)
- **Saturation**: 0-255 (color purity)
- **Value**: 0-255 (brightness)

### Neon Color Characteristics
- High saturation (200-255): Very pure colors
- High value (200-255): Bright, not dim
- Specific hue ranges for each color type

### Morphological Operations
The program uses opening and closing operations to:
- Remove noise and small artifacts
- Fill gaps in detected color regions
- Improve detection accuracy

## Applications

This program can be used for:
- **Quality Control**: Checking neon signs or displays
- **Art Projects**: Interactive color-responsive installations
- **Education**: Learning about color detection and computer vision
- **Accessibility**: Color-based interaction systems
- **Gaming**: Color-based game controls

## Support

For issues or questions:
1. Check this documentation
2. Verify all requirements are installed
3. Test with known neon colors and dark blue background
4. Use debug mode to understand detection behavior