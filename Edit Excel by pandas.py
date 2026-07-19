import pandas as pd
import openpyxl 

myexcel= pd.read_excel("mysales.xlsx")

 # Read Excel
     # print(myexcel)
     # print(myexcel.head(3))
     # print(myexcel.tail(7))

# Read Sheets
     # myfile= pd.read_excel("mysales.xlsx", sheet_name= "Days")
     # print(myfile)

# Read Information for DataFram
     # print(myexcel.info())

# Data Not Found
#print(myexcel.isna().sum())

# The Compensation
   # INt
#myexcel["Unit_Price"]= myexcel["Unit_Price"].fillna(0)
   # STR
#mystr= myexcel["Product"].mode()[0]
#myexcel["Product"]= myexcel["Product"].fillna(mystr)
#print(myexcel.isna().sum())
   # anthor way
# myexcel["Product"]= myexcel["Product"].fillna("Books")
# print(myexcel.isna().sum())

# Delete

myexcel.dropna(subset= ["Unit_Price"], inplace= True)
print(myexcel.isna().sum())