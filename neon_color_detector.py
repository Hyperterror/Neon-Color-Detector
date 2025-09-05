#!/usr/bin/env python3
"""
Neon Color Detection Program
Detects neon colors above dark blue background using device camera

Requirements:
- opencv-python (cv2)
- numpy

Usage:
    python neon_color_detector.py

Controls:
- Press 'q' to quit
- Press 'd' to toggle debug windows (optional)
"""

import cv2
import numpy as np
import sys

class NeonColorDetector:
    def __init__(self):
        """Initialize the neon color detector with predefined HSV ranges"""

        # Dark blue background HSV range
        # Hue: 100-130 (blue range), Saturation: 50-255, Value: 20-100 (darker blues)
        self.dark_blue_lower = np.array([100, 50, 20])
        self.dark_blue_upper = np.array([130, 255, 100])

        # Neon colors HSV ranges - characterized by high saturation (200+) and high value (200+)
        self.neon_colors = {
            'neon_green': {
                'lower': np.array([60, 200, 200]),    # Bright green (H:60-80)
                'upper': np.array([80, 255, 255]),
                'color_bgr': (0, 255, 0),             # BGR format for OpenCV
                'description': 'Bright Green'
            },
            'neon_pink_magenta': {
                'lower': np.array([140, 200, 200]),   # Bright magenta/pink (H:140-170)
                'upper': np.array([170, 255, 255]),
                'color_bgr': (255, 0, 255),
                'description': 'Neon Pink/Magenta'
            },
            'neon_yellow': {
                'lower': np.array([20, 200, 200]),    # Bright yellow (H:20-30)
                'upper': np.array([30, 255, 255]),
                'color_bgr': (0, 255, 255),
                'description': 'Neon Yellow'
            },
            'neon_cyan': {
                'lower': np.array([85, 200, 200]),    # Bright cyan (H:85-95)
                'upper': np.array([95, 255, 255]),
                'color_bgr': (255, 255, 0),
                'description': 'Neon Cyan'
            },
            'neon_orange': {
                'lower': np.array([5, 200, 200]),     # Bright orange (H:5-15)
                'upper': np.array([15, 255, 255]),
                'color_bgr': (0, 165, 255),
                'description': 'Neon Orange'
            },
            'electric_blue': {
                'lower': np.array([100, 200, 200]),   # Electric blue (H:100-110)
                'upper': np.array([110, 255, 255]),
                'color_bgr': (255, 100, 0),
                'description': 'Electric Blue'
            }
        }

        # Initialize camera
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            print("Error: Could not open camera. Please check if camera is available.")
            print("Trying alternative camera indices...")
            # Try other camera indices
            for i in range(1, 4):
                self.cap = cv2.VideoCapture(i)
                if self.cap.isOpened():
                    print(f"Camera found at index {i}")
                    break
            else:
                print("No camera found. Exiting...")
                sys.exit(1)

        # Set camera properties for optimal performance
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.cap.set(cv2.CAP_PROP_FPS, 30)

        print("Camera initialized successfully!")

    def detect_dark_blue_background(self, hsv_frame):
        """
        Detect dark blue background in the frame
        Returns a binary mask where white pixels represent dark blue areas
        """
        dark_blue_mask = cv2.inRange(hsv_frame, self.dark_blue_lower, self.dark_blue_upper)

        # Apply morphological operations to clean up the mask
        kernel = np.ones((5, 5), np.uint8)
        dark_blue_mask = cv2.morphologyEx(dark_blue_mask, cv2.MORPH_CLOSE, kernel)
        dark_blue_mask = cv2.morphologyEx(dark_blue_mask, cv2.MORPH_OPEN, kernel)

        return dark_blue_mask

    def detect_neon_colors(self, hsv_frame):
        """
        Detect all neon colors in the frame
        Returns dictionary of detected colors and combined mask
        """
        detected_colors = {}
        combined_neon_mask = np.zeros(hsv_frame.shape[:2], dtype=np.uint8)

        for color_name, color_info in self.neon_colors.items():
            # Create mask for this specific neon color
            color_mask = cv2.inRange(hsv_frame, color_info['lower'], color_info['upper'])

            # Apply morphological operations to reduce noise
            kernel = np.ones((3, 3), np.uint8)
            color_mask = cv2.morphologyEx(color_mask, cv2.MORPH_CLOSE, kernel)
            color_mask = cv2.morphologyEx(color_mask, cv2.MORPH_OPEN, kernel)

            # Count pixels and check if color is significantly present
            pixel_count = cv2.countNonZero(color_mask)

            # Threshold for detection (adjustable based on requirements)
            if pixel_count > 100:  # Minimum 100 pixels to consider detection
                detected_colors[color_name] = {
                    'mask': color_mask,
                    'color_bgr': color_info['color_bgr'],
                    'pixel_count': pixel_count,
                    'description': color_info['description']
                }

                # Add to combined neon mask
                combined_neon_mask = cv2.bitwise_or(combined_neon_mask, color_mask)

        return detected_colors, combined_neon_mask

    def analyze_neon_on_dark_blue(self, dark_blue_mask, neon_mask):
        """
        Analyze if neon colors appear over dark blue background
        Returns detection status, coverage percentage, and intersection mask
        """
        # Find intersection of dark blue background and neon colors
        intersection_mask = cv2.bitwise_and(dark_blue_mask, neon_mask)
        intersection_pixels = cv2.countNonZero(intersection_mask)

        # Calculate statistics
        total_neon_pixels = cv2.countNonZero(neon_mask)
        total_dark_blue_pixels = cv2.countNonZero(dark_blue_mask)

        # Determine if neon colors are significantly present on dark blue
        has_neon_on_blue = intersection_pixels > 50  # Minimum threshold

        # Calculate coverage percentages
        if total_neon_pixels > 0:
            neon_on_blue_percentage = (intersection_pixels / total_neon_pixels) * 100
        else:
            neon_on_blue_percentage = 0

        if total_dark_blue_pixels > 0:
            blue_covered_percentage = (intersection_pixels / total_dark_blue_pixels) * 100
        else:
            blue_covered_percentage = 0

        return {
            'detected': has_neon_on_blue,
            'neon_on_blue_percentage': neon_on_blue_percentage,
            'blue_covered_percentage': blue_covered_percentage,
            'intersection_pixels': intersection_pixels,
            'intersection_mask': intersection_mask
        }

    def draw_detection_overlay(self, frame, detected_colors, analysis_result):
        """
        Draw detection information and status overlay on the frame
        """
        height, width = frame.shape[:2]

        # Create semi-transparent background for text
        overlay = frame.copy()

        # Main status box
        cv2.rectangle(overlay, (10, 10), (450, 180), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        cv2.rectangle(frame, (10, 10), (450, 180), (255, 255, 255), 2)

        # Detection status
        if analysis_result['detected']:
            status_text = "✓ NEON COLORS ON DARK BLUE DETECTED"
            status_color = (0, 255, 0)  # Green
        else:
            status_text = "✗ NO NEON ON DARK BLUE"
            status_color = (0, 0, 255)  # Red

        cv2.putText(frame, status_text, (20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.6, status_color, 2)

        # Statistics
        cv2.putText(frame, f"Neon Coverage: {analysis_result['neon_on_blue_percentage']:.1f}%", 
                   (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

        cv2.putText(frame, f"Blue Coverage: {analysis_result['blue_covered_percentage']:.1f}%", 
                   (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

        # Detected neon colors
        cv2.putText(frame, "Detected Neon Colors:", (20, 105), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

        if detected_colors:
            y_offset = 125
            for i, (color_name, color_info) in enumerate(detected_colors.items()):
                if i >= 3:  # Limit display to 3 colors to avoid overflow
                    cv2.putText(frame, f"... and {len(detected_colors)-3} more", 
                               (25, y_offset + 15), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1)
                    break

                color_text = f"• {color_info['description']} ({color_info['pixel_count']} px)"
                cv2.putText(frame, color_text, (25, y_offset), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.4, color_info['color_bgr'], 1)
                y_offset += 15
        else:
            cv2.putText(frame, "• None detected", (25, 125), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (128, 128, 128), 1)

        # Controls
        cv2.putText(frame, "Controls: 'q' = quit, 'd' = debug", (20, height - 20), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)

        # Frame rate info
        cv2.putText(frame, f"Frame: {width}x{height}", (width - 150, 25), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.4, (200, 200, 200), 1)

    def run(self, show_debug_windows=False):
        """
        Main detection loop
        """
        print("\n" + "="*60)
        print("🎨 NEON COLOR DETECTOR STARTED")
        print("="*60)
        print("Detection Target: Neon colors above dark blue background")
        print("\nSupported Neon Colors:")
        for color_name, color_info in self.neon_colors.items():
            print(f"  • {color_info['description']}")
        print(f"\nCamera Resolution: {int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))}x{int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))}")
        print("\nControls:")
        print("  • Press 'q' to quit")
        print("  • Press 'd' to toggle debug windows")
        print("\nStarting detection...")

        debug_mode = show_debug_windows

        try:
            while True:
                # Capture frame
                ret, frame = self.cap.read()
                if not ret:
                    print("Warning: Failed to capture frame")
                    continue

                # Flip frame horizontally for mirror effect (more intuitive for user)
                frame = cv2.flip(frame, 1)

                # Convert to HSV color space for better color detection
                hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

                # Detect dark blue background
                dark_blue_mask = self.detect_dark_blue_background(hsv_frame)

                # Detect neon colors
                detected_colors, combined_neon_mask = self.detect_neon_colors(hsv_frame)

                # Analyze neon colors on dark blue background
                analysis_result = self.analyze_neon_on_dark_blue(dark_blue_mask, combined_neon_mask)

                # Draw detection overlay
                self.draw_detection_overlay(frame, detected_colors, analysis_result)

                # Display main window
                cv2.imshow('Neon Color Detection on Dark Blue Background', frame)

                # Debug windows (optional)
                if debug_mode:
                    cv2.imshow('Dark Blue Background Mask', dark_blue_mask)
                    cv2.imshow('Neon Colors Combined', combined_neon_mask)
                    cv2.imshow('Neon on Dark Blue Intersection', analysis_result['intersection_mask'])

                # Handle keyboard input
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    print("\nQuitting...")
                    break
                elif key == ord('d'):
                    debug_mode = not debug_mode
                    if debug_mode:
                        print("Debug mode: ON")
                    else:
                        print("Debug mode: OFF")
                        # Close debug windows
                        cv2.destroyWindow('Dark Blue Background Mask')
                        cv2.destroyWindow('Neon Colors Combined')
                        cv2.destroyWindow('Neon on Dark Blue Intersection')

        except KeyboardInterrupt:
            print("\nProgram interrupted by user")

        finally:
            # Cleanup
            self.cleanup()

    def cleanup(self):
        """Clean up resources"""
        self.cap.release()
        cv2.destroyAllWindows()
        print("Camera released and windows closed.")
        print("Neon Color Detector stopped.")

def print_requirements():
    """Print installation requirements"""
    print("Requirements:")
    print("pip install opencv-python numpy")
    print("\nOptional for better performance:")
    print("pip install opencv-contrib-python")

def main():
    """Main function"""
    print("Neon Color Detection Program")
    print("Detects neon colors above dark blue background using camera")

    try:
        # Check if running with command line arguments
        import argparse
        parser = argparse.ArgumentParser(description='Detect neon colors on dark blue background')
        parser.add_argument('--debug', action='store_true', help='Start with debug windows enabled')
        args = parser.parse_args()

        # Initialize and run detector
        detector = NeonColorDetector()
        detector.run(show_debug_windows=args.debug)

    except ImportError as e:
        print(f"Import Error: {e}")
        print("\nMissing required packages!")
        print_requirements()

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        # Ensure cleanup
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
