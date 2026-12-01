# import pandas as pd

# df_customer = pd.DataFrame ({
#   "CustomerID": [1, 2, 3],
#   "Name": ["HamzaNoor", "OsamaNoor", "BilalNoor"]
# })

# df_order = pd.DataFrame({
#   "CustomerID": [1, 2, 4],
#   "OrderAmount": [250, 350, 450]
# })

# df_merge = pd.merge(df_customer, df_order, on="CustomerID", how="inner")
# print("Inner Join")
# print(df_merge)               #ya inner join





# import pandas as pd

# df_customer = pd.DataFrame ({
#   "CustomerID": [1, 2, 3],
#   "Name": ["HamzaNoor", "OsamaNoor", "BilalNoor"]
# })

# df_order = pd.DataFrame({
#   "CustomerID": [1, 2, 4],
#   "OrderAmount": [250, 350, 450]
# })

# df_merge = pd.merge(df_customer, df_order, on="CustomerID", how="outer")
# print("outer Join")
# print(df_merge)       




# import pandas as pd

# df_customer = pd.DataFrame ({
#   "CustomerID": [1, 2, 3],
#   "Name": ["HamzaNoor", "OsamaNoor", "BilalNoor"]
# })

# df_order = pd.DataFrame({
#   "CustomerID": [1, 2, 4],
#   "OrderAmount": [250, 350, 450]
# })

# df_merge = pd.merge(df_customer, df_order, on="CustomerID", how="cross", right_index=True)
# print("cross Join")
# print(df_merge)             # ya nahi chala