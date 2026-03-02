import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Lakshmi", "Arun", "Divya"],
    "Marks": [85, 90, 78]
}

df = pd.DataFrame(data)

average = df["Marks"].mean()
print("Average Marks:", average)

plt.bar(df["Name"], df["Marks"])
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()