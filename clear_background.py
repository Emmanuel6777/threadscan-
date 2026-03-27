import cv2
import numpy as np
import os

input_path = r'c:\latest\Tyre-Wear-Detection\frontend\public\spanner.png'
if os.path.exists(input_path):
    # Load with alpha channel
    img = cv2.imread(input_path, cv2.IMREAD_UNCHANGED)
    
    if img is not None:
        if img.shape[2] == 3:
            # If no alpha channel, add one
            b, g, r = cv2.split(img)
            alpha = np.ones(b.shape, dtype=b.dtype) * 255
            img = cv2.merge((b, g, r, alpha))
        
        # Detect white/near-white background
        # Threshold for transparency
        lower = np.array([240, 240, 240, 0])
        upper = np.array([255, 255, 255, 255])
        
        # Mask for white pixels
        white_mask = cv2.inRange(img, lower, upper)
        
        # Set alpha to 0 for white pixels
        img[white_mask > 0, 3] = 0
        
        cv2.imwrite(input_path, img)
        print("Successfully removed background box from spanner.png")
    else:
        print("Failed to read image")
else:
    print("File not found")
