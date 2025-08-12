import cv2
import os
import pandas as pd

# Paths
dataset_path = "C:/Users/Dell/Documents/opencv/dataset"
excel_path = "C:/Users/Dell/Documents/opencv/attendance.xlsx"

# Ensure dataset folder exists
if not os.path.exists(dataset_path):
    os.makedirs(dataset_path)

# Open camera
cap = cv2.VideoCapture(0)

# Get student details
roll_no = input("Enter Roll No: ")
name = input("Enter Student Name: ")

# Capture image
ret, frame = cap.read()
if ret:
    image_filename = f"{roll_no}.jpg"
    image_path = os.path.join(dataset_path, image_filename)
    cv2.imwrite(image_path, frame)
    print(f"✅ Image saved as {image_path}")

    # Update Excel file
    df = pd.read_excel(excel_path)
    new_data = pd.DataFrame({"Roll No": [roll_no], "Name": [name], "Image File": [image_filename]})
    df = pd.concat([df, new_data], ignore_index=True)
    df.to_excel(excel_path, index=False)

cap.release()
cv2.destroyAllWindows()
print("✅ Student registered successfully!")
