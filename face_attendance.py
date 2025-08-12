import cv2
import face_recognition
import numpy as np
import pandas as pd
import os
from datetime import datetime
import time

# Paths
dataset_path = "C:/Users/Dell/Documents/opencv/dataset"
excel_path = "C:/Users/Dell/Documents/opencv/attendance.xlsx"

df = pd.read_excel(excel_path)

known_face_encodings = []
known_face_names = []
marked_attendance = set()

for index, row in df.iterrows():
    image_file = row["Image File"]
    image_path = os.path.join(dataset_path, image_file)
    
    if os.path.exists(image_path):
        image = face_recognition.load_image_file(image_path)
        face_encoding = face_recognition.face_encodings(image)
        
        if face_encoding:
            known_face_encodings.append(face_encoding[0])
            known_face_names.append(row["Roll No"])

cap = cv2.VideoCapture(0)
last_face_time = time.time()

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Error: Unable to access the camera.")
        break

    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
    rgb_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

    face_locations = face_recognition.face_locations(rgb_frame)
    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)
    
    if face_encodings:
        last_face_time = time.time()
        for face_encoding, face_location in zip(face_encodings, face_locations):
            matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
            face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
            best_match_index = np.argmin(face_distances) if matches else None
            
            if best_match_index is not None and matches[best_match_index]:
                roll_no = known_face_names[best_match_index]
                student_data = df[df["Roll No"] == roll_no].iloc[0]
                name = student_data["Name"]
                
                now = datetime.now()
                date_str = now.strftime("%Y-%m-%d")
                time_str = now.strftime("%H:%M:%S")
                
                if roll_no not in marked_attendance:
                    marked_attendance.add(roll_no)
                    df = pd.concat([df, pd.DataFrame([{ "Roll No": roll_no, "Name": name, "Image File": student_data["Image File"], "Date": date_str, "Time": time_str }])], ignore_index=True)
                    df.to_excel(excel_path, index=False)
                    print(f"✅ Attendance updated for {name} ({roll_no})")
                
                top, right, bottom, left = face_location
                top, right, bottom, left = top * 4, right * 4, bottom * 4, left * 4
                cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
                cv2.putText(frame, f"{name} ({roll_no})", (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    
    else:
        if time.time() - last_face_time > 5:
            print("❌ No faces detected for 5 seconds. Exiting...")
            break
    
    cv2.imshow("Live Attendance", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
