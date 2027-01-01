import pandas as pd

# 9. Create a Series
arr1 = pd.Series([10,20,30,40,50])
print("\nseries: \n", arr1)
print("indexes: ", arr1.index)

# 10. Create a DataFrame
data = {
    "Name": ["Gaurav", "tejas", "nachiket", "rushi", "raj"],
    "Age": [20,30,40,50,60],
    "Marks": [1,2,3,4,5]
}
df = pd.DataFrame(data)
print("\nData Frame: \n", df)

# 11. Load a dataset
df = pd.read_csv('student.csv')
print("\n",df)

# 12. Data inspection – head() and tail()
print("\nfirst five rows: \n", df.head())
print("last 3 rows: \n", df.tail(3))

# 13. Data inspection – info() and shape
print()
df.info()
print("\nshape: \n", df.shape)

# 14. Statistical summary – describe()
print()
print("statical summary: \n", df.describe())

# 15. Select rows using iloc
print("first 3 rows: \n", df.iloc[0:3])
print("values in first row & 2nd col: ", df.iloc[0,1])

# 16. Select rows using loc
print("row's with label 1 to 3: \n", df.loc[1:3])
print("row with label 2: \n", df.loc[2])

# 17. Select one specific column
print("\nGPA col: \n", df["gpa"])

# 18. Select two specific columns
print("\ndisplaying last name and gpa: \n", df[["last_name", "gpa"]])

# 19. Filter rows using one condition
print("student's having gpa > 8.3: \n", df.loc[df["gpa"]>8.3])

# 20. Filter rows using two conditions
print("\nstudent's have age > 20 and gpa > 8.3: \n", df.loc[(df["age"]>20) & (df["gpa"]>8.3)])