import streamlit as st
import numpy as np
import plotly.graph_objects as go

# Function f(x)
def f(x):
    return x**3/4 - 5*x/2

st.title("Gojou's Hollow Purple Visualizer ⚫🟣🔴")

# Slider for 'a'
a = st.slider("Adjust a", -2.0, 2.0, 0.0, step=0.1)

# Generate grid
x = np.linspace(-3, 3, 400)
y = np.linspace(-3, 3, 400)
X, Y = np.meshgrid(x, y)

circle1 = (X - abs(a))**2 + (Y - f(abs(a)))**2
circle2 = (X + abs(a))**2 + (Y + f(abs(a)))**2

blue_region = (circle1 <= 1) & (circle2 >= 1)
red_region = (circle2 <= 1) & (circle1 >= 1)
purple_region = (circle1 <= 1) & (circle2 <= 1)

m = -a/f(a) if f(a) != 0 else 0
blue_line = (Y >= m*X) & (circle2 >= 1)
red_line = (Y <= m*X) & (circle1 >= 1)

fig = go.Figure()

# Regions
fig.add_contour(z=blue_region, x=x, y=y, showscale=False, colorscale=[[0, "blue"], [1, "blue"]], opacity=0.3)
fig.add_contour(z=red_region, x=x, y=y, showscale=False, colorscale=[[0, "red"], [1, "red"]], opacity=0.3)
fig.add_contour(z=purple_region, x=x, y=y, showscale=False, colorscale=[[0, "purple"], [1, "purple"]], opacity=0.3)

# Circles
fig.add_contour(z=circle1, x=x, y=y, showscale=False, contours=dict(showlines=False, start=1, end=1, size=1),
                line=dict(color="black", dash="dash"))
fig.add_contour(z=circle2, x=x, y=y, showscale=False, contours=dict(showlines=False, start=1, end=1, size=1),
                line=dict(color="black", dash="dash"))

fig.update_layout(
    xaxis=dict(scaleanchor="y", title="x"),
    yaxis=dict(title="y"),
    width=600,
    height=600
)

st.plotly_chart(fig, use_container_width=True)
