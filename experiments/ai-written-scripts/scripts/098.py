# packages: dash plotly pandas
# task: interactive Dash dashboard
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, callback, dash_table, dcc, html

df = pd.DataFrame({
    "year": [2021, 2022, 2023] * 3,
    "country": ["FR"] * 3 + ["DE"] * 3 + ["ES"] * 3,
    "gdp": [2.9, 2.8, 3.0, 4.2, 4.1, 4.5, 1.4, 1.5, 1.6],
})

app = Dash(__name__)
app.layout = html.Div([
    html.H1("GDP explorer"),
    dcc.Dropdown(id="country", options=sorted(df["country"].unique()), value="FR", clearable=False),
    dcc.Graph(id="chart"),
    dash_table.DataTable(id="table", columns=[{"name": c, "id": c} for c in df.columns]),
])


@callback(
    Output("chart", "figure"),
    Output("table", "data"),
    Input("country", "value"),
)
def update(country):
    subset = df[df["country"] == country]
    fig = px.line(subset, x="year", y="gdp", markers=True, title=f"GDP of {country}")
    return fig, subset.to_dict("records")


client = app.server.test_client()
print(client.get("/").status_code)
print(client.get("/_dash-layout").get_json()["type"])
figure, rows = update("DE")
print(figure.layout.title.text)
print(rows)
print(len(client.get("/_dash-dependencies").get_json()), "callback(s)")
