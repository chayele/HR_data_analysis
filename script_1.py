# Explore the target variable and categorical variables
print("Turnover Rate:")
print(df['left'].value_counts(normalize=True))
print(f"\nTotal employees who left: {df['left'].sum()}")
print(f"Total employees who stayed: {len(df) - df['left'].sum()}")

print("\n\nDepartment Distribution:")
print(df['sales'].value_counts())

print("\n\nSalary Distribution:")
print(df['salary'].value_counts())

print("\n\nPromotion Distribution:")
print(df['promotion_last_5years'].value_counts(normalize=True))

print("\n\nWork Accident Distribution:")  
print(df['Work_accident'].value_counts(normalize=True))

# Check for missing values
print("\n\nMissing Values:")
print(df.isnull().sum())