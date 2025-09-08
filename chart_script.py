import plotly.graph_objects as go
import plotly.io as pio

# Data for the chart
departments = ["HR", "Accounting", "Technical", "Support", "Sales", "Marketing", "IT", "Prod Mgmt", "R&D", "Management"]
turnover_rates = [29.09, 26.60, 25.62, 24.90, 24.49, 23.66, 22.25, 21.95, 15.37, 14.44]

# Brand colors to use
colors = ["#1FB8CD", "#DB4545", "#2E8B57", "#5D878F", "#D2BA4C", 
          "#B4413C", "#964325", "#944454", "#13343B", "#DB4545"]

# Create horizontal bar chart
fig = go.Figure(data=go.Bar(
    y=departments,
    x=turnover_rates,
    orientation='h',
    marker=dict(color=colors),
    text=[f"{rate}%" for rate in turnover_rates],
    textposition='auto',
    hovertemplate='<b>%{y}</b><br>Turnover: %{x}%<extra></extra>'
))

# Update layout
fig.update_layout(
    title="Employee Turnover by Department",
    xaxis_title="Turnover Rate (%)",
    yaxis_title="Department",
    showlegend=False
)

# Update traces
fig.update_traces(cliponaxis=False)

# Update axes
fig.update_xaxes(range=[0, max(turnover_rates) + 2])

# Save the chart
fig.write_image("turnover_chart.png")