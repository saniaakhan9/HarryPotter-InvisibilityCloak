"""
Harry Potter Invisibility Cloak using OpenCV
=============================================
This project creates an invisibility effect using a blue cloth.
The blue cloth will become "invisible" by showing the background through it.

How it works:
1. Capture and store the background (first few seconds)
2. Detect blue color in real-time using HSV color space
3. Create a mask for the blue regions
4. Replace blue regions with the stored background
5. Magic! You become invisible!

Author: Your Name
"""

import cv2
import numpy as np
import time


def create_background_with_countdown(cap, num_frames=60):
    """
    Capture background with visual countdown on screen.
    Make sure you're NOT in the frame during this!
    """
    print("\n" + "=" * 50)
    print("  CAPTURING BACKGROUND - STAY OUT OF FRAME!")
    print("=" * 50)
    
    # Show countdown on screen
    countdown_seconds = 5
    for i in range(countdown_seconds, 0, -1):
        ret, frame = cap.read()
        if ret:
            frame = cv2.flip(frame, 1)
            # Add countdown text
            cv2.putText(frame, f"STAY OUT OF FRAME!", (50, 200),
                       cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 4)
            cv2.putText(frame, f"Capturing in: {i}", (150, 300),
                       cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 4)
            cv2.imshow("Harry Potter Invisibility Cloak", frame)
            cv2.waitKey(1000)
        print(f"  Capturing in {i} seconds...")
    
    print("  Capturing now...")
    
    # Capture multiple frames
    backgrounds = []
    for i in range(num_frames):
        ret, frame = cap.read()
        if ret:
            frame = cv2.flip(frame, 1)
            backgrounds.append(frame)
            
            # Show progress
            cv2.putText(frame, "CAPTURING BACKGROUND...", (100, 250),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 3)
            cv2.imshow("Harry Potter Invisibility Cloak", frame)
            cv2.waitKey(30)
    
    # Average all frames to get a clean background
    background = np.median(backgrounds, axis=0).astype(np.uint8)
    
    print("  Background captured successfully!")
    print("=" * 50 + "\n")
    
    return background


def create_mask(frame, lower_blue, upper_blue):
    """
    Create a mask for the blue cloth.
    """
    # Convert frame to HSV color space
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    
    # Create mask for blue color
    mask = cv2.inRange(hsv, lower_blue, upper_blue)
    
    # Clean up the mask using morphological operations
    kernel = np.ones((5, 5), np.uint8)
    
    # Remove small noise
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=2)
    
    # Close small holes inside the mask
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)
    
    # Dilate to expand the mask slightly
    mask = cv2.dilate(mask, kernel, iterations=1)
    
    # Smooth the edges with blur
    mask = cv2.GaussianBlur(mask, (7, 7), 0)
    
    return mask


def apply_invisibility(frame, background, mask):
    """
    Apply the invisibility effect by replacing masked areas with background.
    """
    # Ensure mask is binary
    _, mask = cv2.threshold(mask, 127, 255, cv2.THRESH_BINARY)
    
    # Create inverse mask
    mask_inv = cv2.bitwise_not(mask)
    
    # Convert masks to 3 channel
    mask_3ch = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
    mask_inv_3ch = cv2.cvtColor(mask_inv, cv2.COLOR_GRAY2BGR)
    
    # Normalize masks to 0-1 range for blending
    mask_normalized = mask_3ch.astype(float) / 255
    mask_inv_normalized = mask_inv_3ch.astype(float) / 255
    
    # Blend: where mask is white, show background; where black, show frame
    background_part = (background.astype(float) * mask_normalized).astype(np.uint8)
    frame_part = (frame.astype(float) * mask_inv_normalized).astype(np.uint8)
    
    # Combine both parts
    result = cv2.add(background_part, frame_part)
    
    return result


def main():
    """
    Main function to run the invisibility cloak effect.
    """
    print("\n" + "=" * 50)
    print("  HARRY POTTER INVISIBILITY CLOAK")
    print("  Using Blue Cloth + OpenCV")
    print("=" * 50 + "\n")
    
    # Initialize webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open webcam!")
        return
    
    # Set camera resolution
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    # Wait for camera to initialize
    time.sleep(1)
    
    # Create window
    cv2.namedWindow("Harry Potter Invisibility Cloak", cv2.WINDOW_NORMAL)
    
    # Capture the background with countdown
    background = create_background_with_countdown(cap)
    
    # Define HSV range for BLUE color
    # Hue: 90-130 is typical blue range
    # Saturation: 50+ to avoid grayish colors
    # Value: 50+ to avoid dark colors
    lower_blue = np.array([90, 50, 50])
    upper_blue = np.array([130, 255, 255])
    
    print("Invisibility Cloak is ACTIVE!")
    print("-" * 40)
    print("Controls:")
    print("  'q' - Quit the program")
    print("  'r' - Recapture background")
    print("  'b' - Show BACKGROUND (check what was captured)")
    print("  'm' - Show MASK (check blue detection)")
    print("  's' - Show SIDE-BY-SIDE comparison")
    print("-" * 40 + "\n")
    
    show_mask = False
    show_background = False
    show_side_by_side = False
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Failed to capture frame!")
            break
        
        # Flip frame for mirror effect
        frame = cv2.flip(frame, 1)
        
        # Create mask for blue color
        mask = create_mask(frame, lower_blue, upper_blue)
        
        # Apply invisibility effect
        result = apply_invisibility(frame, background, mask)
        
        # Display based on current mode
        if show_side_by_side:
            # Show side by side: Original | Mask | Result
            mask_colored = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
            # Resize for fitting
            h, w = frame.shape[:2]
            small_w = w // 3
            frame_small = cv2.resize(frame, (small_w, h))
            mask_small = cv2.resize(mask_colored, (small_w, h))
            result_small = cv2.resize(result, (small_w, h))
            display = np.hstack([frame_small, mask_small, result_small])
            cv2.putText(display, "ORIGINAL", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            cv2.putText(display, "MASK", (small_w + 10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            cv2.putText(display, "RESULT", (2*small_w + 10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        elif show_mask:
            # Show the mask for debugging
            display = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
            cv2.putText(display, "MASK VIEW - White = Blue detected (Press 'm' to toggle)", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        elif show_background:
            # Show background only - IMPORTANT for debugging!
            display = background.copy()
            cv2.putText(display, "BACKGROUND - This should be EMPTY room! (Press 'b' to toggle)", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        else:
            # Show the invisibility effect
            display = result
            cv2.putText(display, "INVISIBILITY CLOAK - Cover yourself with BLUE cloth!", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        
        # Show the frame
        cv2.imshow("Harry Potter Invisibility Cloak", display)
        
        # Handle keyboard input
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord('q'):
            print("Exiting...")
            break
        elif key == ord('r'):
            print("\nRecapturing background...")
            show_mask = False
            show_background = False
            show_side_by_side = False
            background = create_background_with_countdown(cap)
            print("Ready! Show your blue cloth now.\n")
        elif key == ord('m'):
            show_mask = not show_mask
            show_background = False
            show_side_by_side = False
        elif key == ord('b'):
            show_background = not show_background
            show_mask = False
            show_side_by_side = False
        elif key == ord('s'):
            show_side_by_side = not show_side_by_side
            show_mask = False
            show_background = False
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    print("\nThank you for using the Invisibility Cloak!")


if __name__ == "__main__":
    main()
