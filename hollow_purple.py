import streamlit as st
import numpy as np
import plotly.graph_objects as go
import time

# Function f(x) determines the vertical shift of the techniques
def f(x):
    return (x**3) / 4 - 2.5 * x

# Grid configuration
x = np.linspace(-4, 4, 150)  # Balanced resolution for speed
y = np.linspace(-4, 4, 150)
X, Y = np.meshgrid(x, y)
radius_sq = 2.25 

chart_placeholder = st.empty()

# Dynamic counter to prevent identical element keys within the rapid loop execution
if "frame_counter" not in st.session_state:
    st.session_state.frame_counter = 0

while True:
    for t in np.linspace(0, 2 * np.pi, 120):
        a = 2.0 * np.sin(t)
        
        x_shift = abs(a)
        y_shift = f(abs(a))

        # Equation of spheres
        circle1 = (X - x_shift)**2 + (Y - y_shift)**2
        circle2 = (X + x_shift)**2 + (Y + y_shift)**2

        # Generate overlapping masks
        blue_mask = (circle1 <= radius_sq) & (circle2 > radius_sq)
        red_mask = (circle2 <= radius_sq) & (circle1 > radius_sq)
        purple_mask = (circle1 <= radius_sq) & (circle2 <= radius_sq)

        fig = go.Figure()

        # Blue Lapse
        fig.add_contour(
            x=x, y=y, z=blue_mask.astype(int),
            showscale=False, contours_coloring='none',
            line=dict(color="rgba(0, 130, 255, 0.9)", width=2.5)
        )

        # Red Reversal
        fig.add_contour(
            x=x, y=y, z=red_mask.astype(int),
            showscale=False, contours_coloring='none',
            line=dict(color="rgba(255, 20, 60, 0.9)", width=2.5)
        )

        # Imaginary Purple
        if np.any(purple_mask):
            fig.add_contour(
                x=x, y=y, z=purple_mask.astype(int),
                showscale=False, contours_coloring='none',
                line=dict(color="rgba(180, 50, 255, 1)", width=5)
            )

        fig.update_layout(
            xaxis=dict(scaleanchor="y", scaleratio=1, range=[-4, 4], visible=False),
            yaxis=dict(range=[-4, 4], visible=False),
            width=550,
            height=550,
            showlegend=False,
            template="plotly_dark",
            margin=dict(l=20, r=20, t=20, b=20),
            transition_duration=0 
        )

        # Increment frame key explicitly to clear duplicate element registers
        st.session_state.frame_counter += 1
        unique_key = f"hollow_purple_frame_{st.session_state.frame_counter}"

        # Overwrite the element container cleanly using the temporary key
        chart_placeholder.plotly_chart(fig, width="stretch", key=unique_key)
        
        time.sleep(0.02)
