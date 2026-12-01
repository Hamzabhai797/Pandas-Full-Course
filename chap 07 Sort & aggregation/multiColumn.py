import pandas as pd

data = {
  "Name": ["Hamza", "bilal", "osama", "nabeel", "abdullah", "nazim", "maaz"],
  "Age": [23, 20, 25, 24, 21, 23, 20],
  "Salary": [50000, 40000, 65000, 45000, 35000, 55000, 51000]
}
df = pd.DataFrame(data)
grouped = df.groupby(["Age", "Name"])["Salary"].sum()
print(grouped)