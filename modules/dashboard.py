import plotly.graph_objects as go
import plotly.express as px

def ats_gauge(score):
    """Generates an attractive gauge chart for ATS Score."""
    # Determine dynamic gauge color based on score
    if score >= 75:
        bar_color = "#10B981"  # Emerald Green
    elif score >= 50:
        bar_color = "#F59E0B"  # Amber/Yellow
    else:
        bar_color = "#EF4444"  # Coral Red

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        number={'suffix': "%", 'font': {'size': 44, 'color': '#1E293B', 'family': 'Inter, sans-serif'}},
        title={'text': "ATS Score Alignment", 'font': {'size': 18, 'color': '#64748B'}},
        gauge={
            'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "#CBD5E1"},
            'bar': {'color': bar_color, 'thickness': 0.3},
            'bgcolor': "white",
            'borderwidth': 0,
            'steps': [
                {'range': [0, 50], 'color': 'rgba(239, 68, 68, 0.1)'},
                {'range': [50, 75], 'color': 'rgba(245, 158, 11, 0.1)'},
                {'range': [75, 100], 'color': 'rgba(16, 185, 129, 0.1)'}
            ],
        }
    ))

    fig.update_layout(
        margin=dict(l=20, r=20, t=50, b=20),
        height=280,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )
    return fig


def skill_pie_chart(matching_skills, missing_skills):
    """Generates an interactive Donut Chart for Skill Distribution."""
    match_count = len(matching_skills)
    miss_count = len(missing_skills)
    total = match_count + miss_count
    
    # Calculate percentages for the legend labels
    match_pct = (match_count / total * 100) if total > 0 else 0
    miss_pct = (miss_count / total * 100) if total > 0 else 0

    labels = [
        f"Matching Skills: {match_count} ({match_pct:.0f}%)", 
        f"Missing Skills: {miss_count} ({miss_pct:.0f}%)"
    ]
    values = [match_count, miss_count]
    
    # Handle zero skills edge case
    if sum(values) == 0:
        values = [1, 0]

    colors = ['#0EA5E9', '#F43F5E']  # Sky Blue vs Rose Pink

    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=0.6,
        marker=dict(colors=colors, line=dict(color='#FFFFFF', width=2)),
        textinfo='none',        # Removes all text/percentages from around the chart
        hoverinfo='label+value',
        insidetextorientation='radial'
    )])

    fig.update_layout(
        title={'text': "Skill Compatibility Breakdown", 'y': 0.95, 'x': 0.5, 'xanchor': 'center', 'font': {'size': 18, 'color': '#64748B'}},
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=-0.25, xanchor="center", x=0.5),
        margin=dict(l=20, r=20, t=50, b=40),
        height=280,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )
    return fig