"""SpaceX Launch Records Dashboard — corrected IBM Capstone lab."""
from pathlib import Path
import pandas as pd
import dash
from dash import html, dcc
from dash.dependencies import Input, Output
import plotly.express as px

DATA_FILE = Path(__file__).with_name("spacex_launch_dash.csv")
spacex_df = pd.read_csv(DATA_FILE)

required = {
    "Flight Number",
    "Launch Site",
    "class",
    "Payload Mass (kg)",
    "Booster Version Category",
}
missing = required.difference(spacex_df.columns)
if missing:
    raise ValueError(f"CSV is missing required columns: {sorted(missing)}")

spacex_df["class"] = pd.to_numeric(spacex_df["class"], errors="coerce")
spacex_df["Payload Mass (kg)"] = pd.to_numeric(spacex_df["Payload Mass (kg)"], errors="coerce")
spacex_df = spacex_df.dropna(subset=["class", "Payload Mass (kg)", "Launch Site"]).copy()
spacex_df["class"] = spacex_df["class"].astype(int)

max_payload = float(spacex_df["Payload Mass (kg)"].max())
min_payload = float(spacex_df["Payload Mass (kg)"].min())

site_options = [{"label": "All Sites", "value": "ALL"}] + [
    {"label": site, "value": site} for site in sorted(spacex_df["Launch Site"].unique())
]

app = dash.Dash(__name__)
app.title = "SpaceX Launch Records Dashboard"

app.layout = html.Div(
    children=[
        html.H1(
            "SpaceX Launch Records Dashboard",
            style={"textAlign": "center", "color": "#503D36", "fontSize": 38},
        ),
        html.Label("Select a launch site:"),
        dcc.Dropdown(
            id="site-dropdown",
            options=site_options,
            value="ALL",
            placeholder="Select a Launch Site here",
            searchable=True,
        ),
        html.Br(),
        dcc.Graph(id="success-pie-chart"),
        html.Br(),
        html.Label("Payload range (kg):"),
        dcc.RangeSlider(
            id="payload-slider",
            min=0,
            max=10000,
            step=1000,
            marks={i: str(i) for i in range(0, 10001, 1000)},
            value=[min_payload, max_payload],
            tooltip={"placement": "bottom", "always_visible": False},
        ),
        html.Br(),
        dcc.Graph(id="success-payload-scatter-chart"),
    ],
    style={"maxWidth": "1200px", "margin": "auto", "padding": "24px"},
)


@app.callback(
    Output("success-pie-chart", "figure"),
    Input("site-dropdown", "value"),
)
def get_pie_chart(entered_site):
    if entered_site == "ALL":
        site_success = (
            spacex_df.groupby("Launch Site", as_index=False)["class"]
            .sum()
            .rename(columns={"class": "Launches"})
        )
        fig = px.pie(
            site_success,
            values="Launches",
            names="Launch Site",
            title="Successful launches by launch site (all sites)",
        )
    else:
        filtered = spacex_df[spacex_df["Launch Site"] == entered_site]
        counts = filtered["class"].value_counts().reindex([1, 0], fill_value=0)
        outcome = pd.DataFrame(
            {
                "Outcome": ["Success", "Failure"],
                "Count": [int(counts.loc[1]), int(counts.loc[0])],
            }
        )
        fig = px.pie(
            outcome,
            values="Count",
            names="Outcome",
            title=f"Success vs. failure launches — {entered_site}",
        )
    fig.update_layout(legend_title_text="Launch site" if entered_site == "ALL" else "Outcome")
    return fig


@app.callback(
    Output("success-payload-scatter-chart", "figure"),
    [Input("site-dropdown", "value"), Input("payload-slider", "value")],
)
def get_scatter_chart(entered_site, payload_range):
    low, high = payload_range
    filtered = spacex_df[spacex_df["Payload Mass (kg)"].between(low, high)]
    if entered_site != "ALL":
        filtered = filtered[filtered["Launch Site"] == entered_site]
    title = "Payload mass vs. launch outcome"
    title += " — all sites" if entered_site == "ALL" else f" — {entered_site}"
    hover_cols = ["Flight Number", "Launch Site"] + (
        ["Booster Version"] if "Booster Version" in filtered.columns else []
    )
    fig = px.scatter(
        filtered,
        x="Payload Mass (kg)",
        y="class",
        color="Booster Version Category",
        hover_data=hover_cols,
        title=title,
        labels={"class": "Launch outcome (1 = success, 0 = failure)"},
    )
    fig.update_yaxes(tickmode="array", tickvals=[0, 1], ticktext=["Failure", "Success"])
    return fig


if __name__ == "__main__":
    app.run(debug=True)
