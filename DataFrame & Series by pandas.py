import pandas as pd
# DataFrame
students= {
    "Std_Name": ("Ahmed", "Khaled", "Omar", "Ziad"),
    "Std_ID": [1001, 1002, 10003, 1004],
    "Marks": [588, 490, 596, 400],
    "Avaerage": [81, 75, 79, 62]
}

df1= pd.DataFrame(students)
print(df1)
print(df1["Marks"])
print("~" * 80)

# Series
student= ("Ahmed", "Khaled", "Omar", "Ziad")
ID_std= [1001, 1002, 1003, 1004]
df2= pd.Series(data= student, index= ID_std)
print(df2)
print(df2[1003])
