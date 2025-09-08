# Analyze turnover rates by different factors
print("TURNOVER ANALYSIS BY DIFFERENT FACTORS")
print("="*50)

# Turnover by Department
print("\n1. Turnover Rate by Department:")
dept_turnover = df.groupby('sales')['left'].agg(['mean', 'count']).sort_values('mean', ascending=False)
dept_turnover.columns = ['Turnover_Rate', 'Employee_Count']
dept_turnover['Turnover_Rate'] = (dept_turnover['Turnover_Rate'] * 100).round(2)
print(dept_turnover)

# Turnover by Salary Level  
print("\n2. Turnover Rate by Salary Level:")
salary_turnover = df.groupby('salary')['left'].agg(['mean', 'count']).sort_values('mean', ascending=False)
salary_turnover.columns = ['Turnover_Rate', 'Employee_Count']
salary_turnover['Turnover_Rate'] = (salary_turnover['Turnover_Rate'] * 100).round(2)
print(salary_turnover)

# Turnover by Promotion Status
print("\n3. Turnover Rate by Promotion Status:")
promo_turnover = df.groupby('promotion_last_5years')['left'].agg(['mean', 'count'])
promo_turnover.columns = ['Turnover_Rate', 'Employee_Count']  
promo_turnover['Turnover_Rate'] = (promo_turnover['Turnover_Rate'] * 100).round(2)
promo_turnover.index = ['No Promotion', 'Promoted']
print(promo_turnover)

# Turnover by Work Accident Status
print("\n4. Turnover Rate by Work Accident Status:")
accident_turnover = df.groupby('Work_accident')['left'].agg(['mean', 'count'])
accident_turnover.columns = ['Turnover_Rate', 'Employee_Count']
accident_turnover['Turnover_Rate'] = (accident_turnover['Turnover_Rate'] * 100).round(2)
accident_turnover.index = ['No Accident', 'Had Accident']
print(accident_turnover)