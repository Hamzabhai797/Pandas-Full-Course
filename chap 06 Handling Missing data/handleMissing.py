# import pandas as pd
# data = {
#   "Name": ["Hamza", None, "Bilal", "Abdullah", "Israr", "Zahoor"],
#   "Age": [23, None, 20, 21, 19, 24],
#   "Salary": [50000, None, 45000, 42000, 20000, 49000],
#   "performenceScore": [87, None, 82, 80, 75, 70]
# }
# df = pd.DataFrame(data)
# print(df)

# print(df.isnull().sum())


import pandas as pd
data = {
  "Name": ["Hamza", None, "Bilal", "Abdullah", "Israr", "Zahoor"],
  "Age": [23, None, 20, 21, 19, 24],
  "Salary": [50000, None, 45000, 42000, 20000, 49000],
  "performenceScore": [87, None, 82, 80, 75, 70]
}
df = pd.DataFrame(data)
print(df)

df.dropna(inplace=True)  # is ma none wali valuse khatam ho gai
print(df)