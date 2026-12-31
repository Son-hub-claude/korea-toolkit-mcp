# packages: plotly pandas numpy
# task: interactive charts saved as HTML
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

rng = np.random.default_rng(2)
df = pd.DataFrame({
    "month": pd.date_range("2024-01-01", periods=12, freq="MS"),
    "revenue": rng.integers(80, 150, 12),
    "cost": rng.integers(50, 100, 12),
})
df["profit"] = df["revenue"] - df["cost"]

scatter = px.scatter(df, x="cost", y="revenue", size="revenue", color="profit",
                     hover_data=["month"], title="Cost vs revenue")
scatter.write_html("scatter.html", include_plotlyjs="cdn")

fig = make_subplots(rows=2, cols=1, shared_xaxes=True, subplot_titles=("Revenue vs cost", "Profit"))
fig.add_trace(go.Scatter(x=df["month"], y=df["revenue"], mode="lines+markers", name="revenue"), row=1, col=1)
fig.add_trace(go.Scatter(x=df["month"], y=df["cost"], name="cost", line={"dash": "dash"}), row=1, col=1)
colors = np.where(df["profit"] > 40, "seagreen", "indianred")
fig.add_trace(go.Bar(x=df["month"], y=df["profit"], marker_color=colors, name="profit"), row=2, col=1)
fig.add_hline(y=df["profit"].mean(), line_dash="dot", row=2, col=1)
fig.update_layout(template="plotly_white", height=600, hovermode="x unified", title_text="Finance")
fig.update_yaxes(title_text="k$", row=1, col=1)
fig.write_html("dashboard.html")

print(len(fig.data), "traces")
print(df.describe())
print(fig.to_json()[:120])
