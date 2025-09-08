# Create summary tables to save as CSV
import pandas as pd

# 1. Department Analysis
dept_summary = pd.DataFrame({
    'Department': ['HR', 'Accounting', 'Technical', 'Support', 'Sales', 'Marketing', 'IT', 'Product Management', 'R&D', 'Management'],
    'Turnover_Rate_Percent': [29.09, 26.60, 25.62, 24.90, 24.49, 23.66, 22.25, 21.95, 15.37, 14.44],
    'Employee_Count': [739, 767, 2720, 2229, 4140, 858, 1227, 902, 787, 630]
})

# 2. Salary Analysis  
salary_summary = pd.DataFrame({
    'Salary_Level': ['Low', 'Medium', 'High'],
    'Turnover_Rate_Percent': [29.69, 20.43, 6.63],
    'Employee_Count': [7316, 6446, 1237]
})

# 3. Key Factors Summary
key_factors_summary = pd.DataFrame({
    'Factor': ['Satisfaction Level', 'Salary Level', 'Promotion Status', 'Work Accident', 'Working Hours', 'Tenure'],
    'Key_Finding': [
        'Strong negative correlation (-0.388). Very low satisfaction (0-0.3) has 48.8% turnover',
        'Low salary employees have 29.7% turnover vs 6.6% for high salary',
        'Promoted employees have only 6.0% turnover vs 24.2% for non-promoted',
        'Work accident reduces turnover to 7.8% vs 26.5% (possibly due to benefits/compensation)',
        'Very high hours (>250h) lead to 38.8% turnover, optimal is 160-200h (2.6%)',
        'Medium tenure (3-5 years) has highest turnover at 42.8%'
    ]
})

# 4. High Risk Profiles
high_risk_profiles = pd.DataFrame({
    'Risk_Profile': ['Low satisfaction + Low salary', 'Low satisfaction + High hours', 'No promotion + Long tenure'],
    'Employee_Count': [1570, 1038, 5181],
    'Turnover_Rate_Percent': [60.7, 77.6, 37.2]
})

# Save to CSV files
dept_summary.to_csv('department_turnover_analysis.csv', index=False)
salary_summary.to_csv('salary_turnover_analysis.csv', index=False)  
key_factors_summary.to_csv('key_turnover_factors.csv', index=False)
high_risk_profiles.to_csv('high_risk_employee_profiles.csv', index=False)

print("Analysis files saved:")
print("- department_turnover_analysis.csv")
print("- salary_turnover_analysis.csv")
print("- key_turnover_factors.csv")
print("- high_risk_employee_profiles.csv")

# Create overall summary statistics
print("\n" + "="*50)
print("FINAL KEY INSIGHTS")
print("="*50)
print(f"Total employees analyzed: {len(df):,}")
print(f"Overall turnover rate: {df['left'].mean()*100:.1f}%")
print(f"Employees who left: {df['left'].sum():,}")

print(f"\nMost predictive factor: Satisfaction Level (correlation: {df[['satisfaction_level', 'left']].corr().iloc[0,1]:.3f})")
print(f"Highest risk department: HR ({29.09}% turnover)")
print(f"Highest risk salary group: Low salary ({29.69}% turnover)")
print(f"Highest risk profile: Low satisfaction + High hours ({77.6}% turnover)")