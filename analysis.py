import pandas as pd
data=pd.read_excel(r"C:\Users\LENOVO\Downloads\Vrinda Store Data Analysis.xlsx",header=2)
print(data.columns)
print(data.head())
print(data.count())
def print_unique_values(column_name):
    unique_values = data[column_name].unique()
    print(f"Unique values in '{column_name}': {unique_values}")
print_unique_values(' ')
print_unique_values('Sum of Amount')
print_unique_values('Count of Order ID')
print(data.describe())
print(data.count())