import pandas as pd

df= pd.read_csv("sales_data.csv")
copy_df= df.copy()
df["including_A"]= df["Customer_Name"].str.contains("A")
print(df)
dataf= pd.DataFrame({"Name": ["Ahmed", "Jak", "Sama", "Jon", "Jon"],
                     "Age": [20,43,24,32, 98],
                     "Job": ["Data Analysis", "Front End", "Back End", "Web engineer", "Desiner"]})

melted= pd.melt(dataf,
                id_vars= "Name",
                var_name= "Info",
                value_name= "Job_asks")
print(melted)

# print(copy_df)
df_melted= pd.melt(copy_df, 
                   value_vars= ["Price", "Quantity"],
                   var_name= "Price_Info",
                   value_name= "final_Price")
# print(df_melted)
df_Pivot= melted.pivot_table(index= "Name", 
                             values= "Job_asks", 
                             columns= "Info", 
                             aggfunc= "min")
print(df_Pivot)

st_df= df.set_index("Customer_Name").stack()
print(st_df)