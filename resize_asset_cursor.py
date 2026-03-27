import cv2
import os

input_path = r'c:\latest\Tyre-Wear-Detection\frontend\src\assets\spanner.png'
if os.path.exists(input_path):
    img = cv2.imread(input_path, cv2.IMREAD_UNCHANGED)
    if img is not None:
        # Resize to 32x32
        resized = cv2.resize(img, (32, 32), interpolation=cv2.INTER_AREA)
        cv2.imwrite(input_path, resized)
        print("Successfully resized src/assets/spanner.png to 32x32")
    else:
        print("Failed to read image")
else:
    print("File not found")
