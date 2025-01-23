#Create a program to merge two data frame and display the result using pandas.
import pandas as pd

# Create the first DataFrame
data1 = {
    'Student_ID': [1, 2, 3, 4],
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [20, 21, 19, 22]
}
df1 = pd.DataFrame(data1)

# Create the second DataFrame
data2 = {
    'Student_ID': [3, 4, 5, 6],
    'Score': [85, 90, 88, 92]
}
df2 = pd.DataFrame(data2)

# Merge the two DataFrames on 'Student_ID'
merged_df = pd.merge(df1, df2, on='Student_ID', how='inner')

# Display the merged DataFrame
print(merged_df)
