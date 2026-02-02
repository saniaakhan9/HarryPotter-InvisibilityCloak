"""
HSV Color Tuner for Invisibility Cloak
=======================================
Use this tool to find the perfect HSV values for your blue cloth.
Adjust the trackbars until only your blue cloth is visible in the mask.

Then use those values in the main invisibility_cloak.py file.
"""

import cv2
import numpy as np


def nothing(x):
    """Callback function for trackbars (required but not used)."""
    pass


def main():
    print("=" * 50)
    print("  HSV COLOR TUNER")
    print("  Adjust sliders to detect your blue cloth")
    print("=" * 50)
    print()
    print("Instructions:")
    print("1. Hold your blue cloth in front of the camera")
    print("2. Adjust the sliders until ONLY the cloth is white in the mask")
    print("3. Note down the HSV values")
    print("4. Press 'q' to quit")
    print()
    
    # Initialize webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open webcam!")
        return
    
    # Create window with trackbars
    cv2.namedWindow("HSV Tuner")
    
    # Default values for blue color
    cv2.createTrackbar("H Min", "HSV Tuner", 90, 179, nothing)
    cv2.createTrackbar("H Max", "HSV Tuner", 130, 179, nothing)
    cv2.createTrackbar("S Min", "HSV Tuner", 50, 255, nothing)
    cv2.createTrackbar("S Max", "HSV Tuner", 255, 255, nothing)
    cv2.createTrackbar("V Min", "HSV Tuner", 50, 255, nothing)
    cv2.createTrackbar("V Max", "HSV Tuner", 255, 255, nothing)
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Flip frame for mirror effect
        frame = cv2.flip(frame, 1)
        
        # Get trackbar positions
        h_min = cv2.getTrackbarPos("H Min", "HSV Tuner")
        h_max = cv2.getTrackbarPos("H Max", "HSV Tuner")
        s_min = cv2.getTrackbarPos("S Min", "HSV Tuner")
        s_max = cv2.getTrackbarPos("S Max", "HSV Tuner")
        v_min = cv2.getTrackbarPos("V Min", "HSV Tuner")
        v_max = cv2.getTrackbarPos("V Max", "HSV Tuner")
        
        # Create HSV bounds
        lower = np.array([h_min, s_min, v_min])
        upper = np.array([h_max, s_max, v_max])
        
        # Convert to HSV and create mask
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, lower, upper)
        
        # Apply mask to get result
        result = cv2.bitwise_and(frame, frame, mask=mask)
        
        # Add text showing current values
        info_text = f"Lower: [{h_min}, {s_min}, {v_min}]  Upper: [{h_max}, {s_max}, {v_max}]"
        cv2.putText(frame, info_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        cv2.putText(frame, "Press 'q' to quit", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        
        # Stack images horizontally
        mask_colored = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
        display = np.hstack([frame, mask_colored, result])
        
        # Resize if too wide
        height, width = display.shape[:2]
        if width > 1200:
            scale = 1200 / width
            display = cv2.resize(display, None, fx=scale, fy=scale)
        
        cv2.imshow("HSV Tuner", display)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print()
            print("=" * 50)
            print("  FINAL HSV VALUES")
            print("=" * 50)
            print(f"  lower_blue = np.array([{h_min}, {s_min}, {v_min}])")
            print(f"  upper_blue = np.array([{h_max}, {s_max}, {v_max}])")
            print("=" * 50)
            print()
            print("Copy these values to invisibility_cloak.py!")
            break
    
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
