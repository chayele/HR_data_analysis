import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Data from the provided data_json
data = [
    {"Factor": "Satisfaction Level", "Correlation": -0.388, "Relationship": "Negative"},
    {"Factor": "Time Spend Company", "Correlation": 0.145, "Relationship": "Positive"},  
    {"Factor": "Average Monthly Hours", "Correlation": 0.071, "Relationship": "Positive"},
    {"Factor": "Number of Projects", "Correlation": 0.024, "Relationship": "Positive"},
    {"Factor": "Last Evaluation", "Correlation": 0.007, "Relationship": "Positive"}
]

df = pd.DataFrame(data)

# Abbreviate factor names to meet 15 character limit
df['Factor_Short'] = df['Factor'].map({
    'Satisfaction Level': 'Satisfaction',
    'Time Spend Company': 'Time at Co.',
    'Average Monthly Hours': 'Avg Mo. Hours',
    'Number of Projects': 'Num Projects', 
    'Last Evaluation': 'Last Evaluation'
})

# Create color mapping for positive vs negative correlations
color_map = {'Negative': '#DB4545', 'Positive': '#1FB8CD'}

# Create scatter plot
fig = go.Figure()

# Add scatter points for each relationship type
for relationship in df['Relationship'].unique():
    subset = df[df['Relationship'] == relationship]
    fig.add_trace(go.Scatter(
        x=subset['Factor_Short'],
        y=subset['Correlation'],
        mode='markers',
        name=relationship,
        marker=dict(
            color=color_map[relationship],
            size=12
        ),
        hovertemplate='<b>%{x}</b><br>Correlation: %{y:.3f}<extra></extra>'
    ))

# Update layout
fig.update_layout(
    title='Employee Turnover Correlation',
    xaxis_title='Factor',
    yaxis_title='Correlation',
    legend=dict(orientation='h', yanchor='bottom', y=1.05, xanchor='center', x=0.5)
)

# Add horizontal line at y=0 for reference
fig.add_hline(y=0, line_dash="dash", line_color="gray", opacity=0.5)

# Update traces
fig.update_traces(cliponaxis=False)

# Save the chart
fig.write_image('turnover_correlation_chart.png')