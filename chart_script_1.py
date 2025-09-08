import plotly.express as px
import pandas as pd

# Create the data with shortened labels to meet 15 character limit
data = [
    {"Satisfaction_Range": "Very Low", "Turnover_Rate": 48.8, "Employee_Count": 1941},
    {"Satisfaction_Range": "Low", "Turnover_Rate": 34.5, "Employee_Count": 4788},
    {"Satisfaction_Range": "High", "Turnover_Rate": 9.9, "Employee_Count": 4268},
    {"Satisfaction_Range": "Very High", "Turnover_Rate": 13.7, "Employee_Count": 4002}
]

df = pd.DataFrame(data)

# Create the bar chart with different colors for each satisfaction range
fig = px.bar(df, 
             x='Satisfaction_Range', 
             y='Turnover_Rate',
             title='Turnover by Satisfaction Level',
             color='Satisfaction_Range',
             color_discrete_sequence=['#1FB8CD', '#DB4545', '#2E8B57', '#5D878F'])

# Update layout and traces following instructions
fig.update_traces(cliponaxis=False)

# Center legend under title (4 items ≤ 5)
fig.update_layout(legend=dict(orientation='h', yanchor='bottom', y=1.05, xanchor='center', x=0.5))

# Update axes labels (keeping under 15 characters)
fig.update_xaxes(title_text="Satisfaction")
fig.update_yaxes(title_text="Turnover %")

# Add hover information showing employee count
fig.update_traces(
    hovertemplate='<b>%{x}</b><br>Turnover: %{y}%<br>Employees: %{customdata}<extra></extra>',
    customdata=df['Employee_Count']
)

# Save as PNG
fig.write_image('turnover_satisfaction_chart.png')