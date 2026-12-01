# import pandas as pd

# data = {
#   "Name": ["Hamza", "bilal", "osama"],
#   "Age": [23, 20, 25],
#   "Salary": [50000, 40000, 65000]
# }
# df = pd.DataFrame(data)
# avg_salary = df['Salary'].mean()
# print(avg_salary)



import pandas as pd

data = {
  "Name": ["Hamza", "bilal", "osama"],
  "Age": [23, 20, 25],
  "Salary": [50000, 40000, 65000]
}
df = pd.DataFrame(data)
avg_salary = df['Salary'].mode()
print(avg_salary)