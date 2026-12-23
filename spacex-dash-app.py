import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

df = pd.read_csv("https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_dash.csv")
lo, hi = df["Payload Mass (kg)"].min(), df["Payload Mass (kg)"].max()
app = Dash(__name__)

app.layout = html.Div([
    html.H1("SpaceX Launch Records Dashboard", style={"textAlign": "center"}),
    dcc.Dropdown(id="site-dropdown", value="ALL", searchable=True, clearable=False,
                 options=[{"label": "All Sites", "value": "ALL"}] +
                         [{"label": s, "value": s} for s in df["Launch Site"].unique()]),
    dcc.Graph(id="success-pie-chart"),
    html.P("Payload range (kg):"),
    dcc.RangeSlider(id="payload-slider", min=0, max=10000, step=1000, value=[lo, hi],
                    marks={i: str(i) for i in range(0, 10001, 2500)}),
    dcc.Graph(id="success-payload-scatter-chart"),
])

@app.callback(Output("success-pie-chart", "figure"), Input("site-dropdown", "value"))
def pie(site):
    if site == "ALL":
        return px.pie(df, values="class", names="Launch Site", title="Successful launches by site")
    d = df[df["Launch Site"] == site]["class"].map({1: "Success", 0: "Failure"})
    return px.pie(names=d, title=f"Success vs failure: {site}")

@app.callback(Output("success-payload-scatter-chart", "figure"),
              Input("site-dropdown", "value"), Input("payload-slider", "value"))
def scatter(site, payload):
    d = df[df["Payload Mass (kg)"].between(*payload)]
    if site != "ALL":
        d = d[d["Launch Site"] == site]
    return px.scatter(d, x="Payload Mass (kg)", y="class", color="Booster Version Category",
                      title="Payload vs launch outcome")

if __name__ == "__main__":
    app.run(port=8050)
