import pandas as pd
data = pd.read_csv("data.csv")
print(data)
print(data.head())
print(data.info())
print(data.describe())
print("Average Marks:",data["marks"].mean())
print("Max Marks:",data["marks"].max())
print("Min Marks:",data["marks"].min())

import matplotlib.pyplot as plt
plt.scatter(data["study_hours"],data["marks"])
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")
plt.show()

plt.figure()


plt.scatter(data["phone_hours"],data["marks"])
plt.xlabel("Phone Hours")
plt.ylabel("Marks")
plt.title("Phone Usage vs Marks")
plt.show()

