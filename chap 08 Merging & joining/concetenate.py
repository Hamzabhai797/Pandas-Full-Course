# import pandas as pd

# df_region1 = pd.DataFrame({
#   "CustomerID": [1, 2],
#   "Name": ["Hamza", "Osama"]
# })

# df_region2 = pd.DataFrame({
#   "CustomerID": [3, 4],
#   "Name": ["Nabeel", "Bilal"]
# })

# df_concate = pd.concat([df_region1, df_region2], axis=0, ignore_index=True)
# print(df_concate)     # axiz sa vertically hoga 




import pandas as pd

df_region1 = pd.DataFrame({
  "CustomerID": [1, 2],
  "Name": ["Hamza", "Osama"]
})

df_region2 = pd.DataFrame({
  "CustomerID": [3, 4],
  "Name": ["Nabeel", "Bilal"]
})

df_concate = pd.concat([df_region1, df_region2], axis=1, ignore_index=True)
print(df_concate)     