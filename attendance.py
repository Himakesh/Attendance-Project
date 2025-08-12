import pandas as pd

# Define new columns with Attendance %
columns = ["Roll No", "Name", "Total Days Attended", "Total Working Days", "Attendance %"]

# Create an empty DataFrame
df = pd.DataFrame(columns=columns)

# Save it as an Excel file
excel_path = "C:/Users/Dell/Documents/opencv/attendance.xlsx"
df.to_excel(excel_path, index=False)

print(f"✅ Excel file 'attendance.xlsx' created successfully at {excel_path}!")
