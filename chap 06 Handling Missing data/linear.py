import pandas as pd
data = {
  "Name": ["Hamza", "Nabeel", "Bilal", "Abdullah", "Israr", "Zahoor"],
  "Age": [23, None, 20, 21, 19, 24],
}
df = pd.DataFrame(data)
print(df)

df['Age'] = df['Age'].interpolate(method="linear")    # is ma is method ne aik estimated value nikal ke dede
print(df)
