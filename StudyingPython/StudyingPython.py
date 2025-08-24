import cv2
import numpy as np
from datetime import datetime

def main():
    # Initialize camera (0 is usually the default camera)
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open camera")
        return
    
    # Set camera resolution 
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    # Initialize background subtractor
    back_sub = cv2.createBackgroundSubtractorMOG2(
        detectShadows=True,
        varThreshold=50,
        history=500
    )
    
    # Motion detection parameters
    min_contour_area = 500  # Minimum area to consider as motion
    motion_detected = False
    
    print("Motion sensor started. Press 'q' to quit.")
    print("Press 's' to save a screenshot when motion is detected.")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Failed to capture frame")
            break
        
        # Apply background subtraction
        fg_mask = back_sub.apply(frame)
        
        # Remove noise with morphological operations
        kernel = np.ones((5, 5), np.uint8)
        fg_mask = cv2.morphologyEx(fg_mask, cv2.MORPH_CLOSE, kernel)
        fg_mask = cv2.morphologyEx(fg_mask, cv2.MORPH_OPEN, kernel)
        
        # Find contours
        contours, _ = cv2.findContours(
            fg_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
        )
        
        # Create a copy of the frame for drawing
        motion_frame = frame.copy()
        current_motion = False
        
        # Draw bounding boxes around detected motion
        for contour in contours:
            area = cv2.contourArea(contour)
            
            if area > min_contour_area:
                current_motion = True
                
                # Get bounding rectangle
                x, y, w, h = cv2.boundingRect(contour)
                
                # Draw bounding box
                cv2.rectangle(motion_frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                
                # Add area text
                cv2.putText(motion_frame, f'Area: {int(area)}', 
                           (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        
        # Update motion status
        if current_motion and not motion_detected:
            motion_detected = True
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"Motion detected at {timestamp}")
        elif not current_motion and motion_detected:
            motion_detected = False
            print("Motion stopped")
        
        # Add status text to frame
        status_text = "Motion Detected!" if motion_detected else "No Motion"
        status_color = (0, 0, 255) if motion_detected else (0, 255, 0)
        
        cv2.putText(motion_frame, status_text, (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, status_color, 2)
        
        # Add timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cv2.putText(motion_frame, timestamp, (10, motion_frame.shape[0] - 10), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Display the frames
        cv2.imshow('Motion Sensor', motion_frame)
        cv2.imshow('Foreground Mask', fg_mask)
        
        # Handle key presses
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord('q'):
            break
        elif key == ord('s') and motion_detected:
            # Save screenshot when motion is detected
            filename = f"motion_capture_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
            cv2.imwrite(filename, motion_frame)
            print(f"Screenshot saved as {filename}")
        elif key == ord('r'):
            # Reset background model
            back_sub = cv2.createBackgroundSubtractorMOG2(
                detectShadows=True,
                varThreshold=50,
                history=500
            )
            print("Background model reset")
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    print("Motion sensor stopped.")

if __name__ == "__main__":
    main()