# Analyze continuous variables by turnover status
print("CONTINUOUS VARIABLES ANALYSIS")
print("="*40)

continuous_vars = ['satisfaction_level', 'last_evaluation', 'number_project', 
                   'average_montly_hours', 'time_spend_company']

stayed = df[df['left'] == 0]
left = df[df['left'] == 1]

print("\nComparison of Means (Stayed vs Left):")
print("-" * 60)
print(f"{'Variable':<20} {'Stayed':<12} {'Left':<12} {'Difference':<12}")
print("-" * 60)

for var in continuous_vars:
    stayed_mean = stayed[var].mean()
    left_mean = left[var].mean()
    diff = left_mean - stayed_mean
    print(f"{var:<20} {stayed_mean:<12.3f} {left_mean:<12.3f} {diff:<12.3f}")

# Calculate correlation matrix for continuous variables
print("\n\nCorrelation with Turnover ('left'):")
correlations = df[continuous_vars + ['left']].corr()['left'].drop('left').sort_values(key=abs, ascending=False)
print(correlations)

# Look at satisfaction level distribution
print("\n\nSatisfaction Level Distribution for those who Left:")
left_satisfaction = df[df['left'] == 1]['satisfaction_level']
print(f"Mean: {left_satisfaction.mean():.3f}")
print(f"Median: {left_satisfaction.median():.3f}")  
print(f"Std: {left_satisfaction.std():.3f}")
print(f"Min: {left_satisfaction.min():.3f}")
print(f"Max: {left_satisfaction.max():.3f}")

# Identify very low satisfaction employees
very_low_satisfaction = df[df['satisfaction_level'] < 0.2]
print(f"\nEmployees with satisfaction < 0.2: {len(very_low_satisfaction)}")
print(f"Turnover rate for low satisfaction employees: {very_low_satisfaction['left'].mean()*100:.1f}%")