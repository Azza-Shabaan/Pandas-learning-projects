import pandas as pd

df= pd.read_excel("mysales.xlsx")
print(df)

copy_df= df.copy()
# Empty fields
# print(copy_df.isnull().sum())

# How to print 2 Columns
#print(copy_df[["Unit_Price", "Product"]])

# Dropna
copy_df= copy_df.dropna(subset= "City")
#print(df.isnull().sum())

# Add Value
copy_df= copy_df.fillna({
    "Unit_Price": 0,
    "Region": "Not Found",
    "Product": "Unknown"
})
# print(copy_df[copy_df["Product"] == "Unknown"])
# print(copy_df.isnull().sum())

# Rename
copy_df= copy_df.rename(columns= {"Product": "Order"})
#print(copy_df)

# Add A New Column
#print(copy_df.shape)
copy_df["The_Number"]= ([1,3,7,2] * 499) [:499]
#print(copy_df)

#GroupBy
group_copy_df= copy_df.groupby("Order")["The_Number"].mean().round()
#print(group_copy_df)

# Edit
copy_df["Unit_Price"]= copy_df["Unit_Price"] * 7
#print(copy_df["Unit_Price"])
