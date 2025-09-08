# Create bins for continuous variables for better analysis
df_analysis = df.copy()

# Create satisfaction level bins
df_analysis['satisfaction_bin'] = pd.cut(df_analysis['satisfaction_level'], 
                                        bins=[0, 0.3, 0.6, 0.8, 1.0], 
                                        labels=['Very Low (0-0.3)', 'Low (0.3-0.6)', 'High (0.6-0.8)', 'Very High (0.8-1.0)'])

# Create working hours bins
df_analysis['hours_bin'] = pd.cut(df_analysis['average_montly_hours'],
                                 bins=[0, 160, 200, 250, 400],
                                 labels=['Low (<160h)', 'Normal (160-200h)', 'High (200-250h)', 'Very High (>250h)'])

# Create tenure bins
df_analysis['tenure_bin'] = pd.cut(df_analysis['time_spend_company'],
                                  bins=[0, 3, 5, 7, 15],
                                  labels=['Short (2-3y)', 'Medium (3-5y)', 'Long (5-7y)', 'Very Long (7-10y)'])

print("DETAILED TURNOVER ANALYSIS BY BINS")
print("="*45)

# Satisfaction bins
print("\n1. Turnover by Satisfaction Level:")
satisfaction_analysis = df_analysis.groupby('satisfaction_bin')['left'].agg(['mean', 'count']).round(3)
satisfaction_analysis.columns = ['Turnover_Rate', 'Count']
satisfaction_analysis['Turnover_Rate'] = (satisfaction_analysis['Turnover_Rate'] * 100).round(1)
print(satisfaction_analysis)

# Working hours bins  
print("\n2. Turnover by Working Hours:")
hours_analysis = df_analysis.groupby('hours_bin')['left'].agg(['mean', 'count']).round(3)
hours_analysis.columns = ['Turnover_Rate', 'Count']
hours_analysis['Turnover_Rate'] = (hours_analysis['Turnover_Rate'] * 100).round(1)
print(hours_analysis)

# Tenure bins
print("\n3. Turnover by Tenure:")
tenure_analysis = df_analysis.groupby('tenure_bin')['left'].agg(['mean', 'count']).round(3)
tenure_analysis.columns = ['Turnover_Rate', 'Count']  
tenure_analysis['Turnover_Rate'] = (tenure_analysis['Turnover_Rate'] * 100).round(1)
print(tenure_analysis)

# Identify highest risk combinations
print("\n4. High Risk Combinations:")
print("\nLow satisfaction + Low salary:")
high_risk1 = df_analysis[(df_analysis['satisfaction_level'] < 0.4) & (df_analysis['salary'] == 'low')]
print(f"Count: {len(high_risk1)}, Turnover Rate: {high_risk1['left'].mean()*100:.1f}%")

print("\nLow satisfaction + High hours:")
high_risk2 = df_analysis[(df_analysis['satisfaction_level'] < 0.4) & (df_analysis['average_montly_hours'] > 250)]
print(f"Count: {len(high_risk2)}, Turnover Rate: {high_risk2['left'].mean()*100:.1f}%")

print("\nNo promotion + Long tenure:")
high_risk3 = df_analysis[(df_analysis['promotion_last_5years'] == 0) & (df_analysis['time_spend_company'] >= 4)]
print(f"Count: {len(high_risk3)}, Turnover Rate: {high_risk3['left'].mean()*100:.1f}%")