# memory_graph.py

import plotly.graph_objects as go
import pandas as pd
from datetime import datetime

def create_memory_graph(memory_state):
    
    if not memory_state:
        return go.Figure()
    
    df = pd.DataFrame(memory_state)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    color_map = {
        'full': 'green',
        'partial': 'yellow',
        'none': 'red'
    }
    
    df['color'] = df['memory_level'].map(color_map)
    df['memory_label'] = df['memory_level'].map({
        'full': '🟢 Remembered',
        'partial': '🟡 Partially Forgotten',
        'none': '🔴 Completely Forgotten'
    })
    
    fig = go.Figure()
    
    for i, row in df.iterrows():
        fig.add_trace(go.Scatter(
            x=[row['timestamp']],
            y=[i],
            mode='markers+text',
            marker=dict(size=20, color=row['color']),
            text=[row['topic']],
            textposition="top center",
            name=row['memory_label']
        ))
    
    fig.update_layout(
        title="🧠 Memory Timeline",
        xaxis_title="Time",
        yaxis_title="Conversation Turns",
        height=400,
        showlegend=True,
        template="plotly_dark"
    )
    
    return fig