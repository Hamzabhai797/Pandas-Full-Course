# import pandas as pd

# data = {
#   "Name": ["Hamza", "bilal", "osama"],
#   "Age": [23, 20, 25],
#   "Salary": [50000, 40000, 65000]
# }
# df = pd.DataFrame(data)
# print(df)


# df.sort_values(by="Age", ascending=True, inplace=True)
# print(df)



# import pandas as pd

# data = {
#   "Name": ["Hamza", "bilal", "osama"],
#   "Age": [23, 20, 25],
#   "Salary": [50000, 40000, 65000]
# }
# df = pd.DataFrame(data)
# print(df)


# df.sort_values(by="Age", ascending=False, inplace=True)  # is ma desending order ma sort hua hay data
# print(df)





import pandas as pd

data = {
  "Name": ["Hamza", "bilal", "osama"],
  "Age": [23, 20, 25],
  "Salary": [50000, 40000, 65000]
}
df = pd.DataFrame(data)
print(df)


df.sort_values(by=["Age", "Salary"], ascending=[True, False], inplace=True)
print(df)