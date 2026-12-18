"""World Zomato Network Analysis: an interactive Plotly Dash dashboard."""

import pandas as pd
import plotly.express as px
import plotly.graph_objs as go
import dash
from dash import dcc, html
from dash.dependencies import Input, Output

# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------
DATA_URL = "https://confrecordings.ams3.cdn.digitaloceanspaces.com/expert3chap3%2Fzomato_data1.csv"

df = pd.read_csv(DATA_URL)
df.drop(df.columns[[0, 1]], axis=1, inplace=True)

RATING_COLORS = ["White", "Red", "Orange", "Yellow", "Green", "Dark Green"]
DEFAULT_COUNTRY = "India"
DEFAULT_CITY = "New Delhi"
PLOT_BG = "#f4f4f2"
BRAND_RED = "#E23744"
FONT = "Open Sans, sans-serif"

# ---------------------------------------------------------------------------
# Static figure: restaurants by country
# ---------------------------------------------------------------------------
country_counts = df["Country"].value_counts()
country_counts_df = pd.DataFrame(
    {"Country": country_counts.index, "Restaurants": country_counts.values}
)

pie_country_wise = px.pie(
    country_counts_df,
    values="Restaurants",
    names="Country",
    color_discrete_sequence=px.colors.sequential.Reds_r,
)
pie_country_wise.update_traces(textposition="inside")
pie_country_wise.update_layout(
    uniformtext_minsize=12,
    uniformtext_mode="hide",
    title_text="Zomato's Presence around the World",
    title_x=0.5,
)


def empty_figure(message):
    """Blank figure with a centered message, used when a filter has no data."""
    fig = go.Figure()
    fig.update_layout(
        xaxis={"visible": False},
        yaxis={"visible": False},
        plot_bgcolor=PLOT_BG,
        annotations=[
            {
                "text": message,
                "xref": "paper",
                "yref": "paper",
                "showarrow": False,
                "font": {"size": 16},
            }
        ],
    )
    return fig


# ---------------------------------------------------------------------------
# Layout helpers
# ---------------------------------------------------------------------------
KPI_STYLE = {
    "display": "inline-block",
    "width": "28%",
    "textAlign": "center",
    "backgroundColor": "#2D2D2D",
    "color": "white",
    "margin": "25px",
    "borderRadius": "5px",
    "boxShadow": "2px 2px 2px #1f2c56",
}

BANNER_STYLE = {
    "textAlign": "center",
    "backgroundColor": BRAND_RED,
    "color": "white",
    "fontFamily": FONT,
    "fontStyle": "italic",
    "fontSize": 17,
}

GRAPH_STYLE = {"display": "inline-block", "width": "57vh", "margin": "0 25px"}


def kpi_card(title, value_id=None, value=None):
    value_props = {"id": value_id} if value_id else {}
    return html.Div(
        [
            html.H3(title, style={"fontSize": 25}),
            html.P(value, style={"fontSize": 30}, **value_props),
        ],
        style=KPI_STYLE,
    )


initial_country_count = int((df["Country"] == DEFAULT_COUNTRY).sum())
initial_city_count = int((df["City"] == DEFAULT_CITY).sum())

# ---------------------------------------------------------------------------
# Layout
# ---------------------------------------------------------------------------
app = dash.Dash(__name__)
app.title = "Zomato Dashboard"

app.layout = html.Div(
    children=[
        # Header
        html.Div(
            [
                html.H1("ZOMATO DASHBOARD"),
                html.Div("A one-stop dashboard to get all your information about Zomato"),
            ],
            style={**BANNER_STYLE, "paddingTop": "20px", "paddingBottom": "40px"},
        ),
        # Row 1: KPI cards
        html.Div(
            [
                kpi_card("NUMBER OF RESTAURANTS WORLDWIDE", value=df.shape[0]),
                kpi_card(
                    "NUMBER OF RESTAURANTS IN SELECTED COUNTRY",
                    "numOfRestCountry",
                    initial_country_count,
                ),
                kpi_card(
                    "NUMBER OF RESTAURANTS IN SELECTED CITY",
                    "numOfRestCity",
                    initial_city_count,
                ),
            ]
        ),
        # Row 2: filters + pie + bar
        html.Div(
            [
                html.Div(
                    [
                        html.P("SELECT COUNTRY: ", style={"color": "white"}),
                        dcc.Dropdown(
                            id="countries_dropdown",
                            multi=False,
                            clearable=False,
                            value=DEFAULT_COUNTRY,
                            placeholder="Select Countries:",
                            options=[{"label": c, "value": c} for c in sorted(df["Country"].unique())],
                        ),
                        html.Br(),
                        html.Br(),
                        html.P("SELECT CITY: ", style={"color": "white"}),
                        dcc.Dropdown(
                            id="cities_dropdown",
                            multi=False,
                            clearable=False,
                            value=DEFAULT_CITY,
                            placeholder="Select Cities:",
                            options=[],
                        ),
                        html.Br(),
                        html.Br(),
                        html.P("SELECT RATING: ", style={"color": "white"}),
                        html.Br(),
                        dcc.Slider(
                            id="slider",
                            min=0,
                            max=5,
                            step=1,
                            marks={i: f"{i} *" for i in range(6)},
                            value=5,
                        ),
                    ],
                    style={
                        "display": "inline-block",
                        "textAlign": "left",
                        "backgroundColor": "#2D2D2D",
                        "color": "black",
                        "margin": "0 25px",
                        "width": "30%",
                        "borderRadius": "5px",
                        "boxShadow": "2px 2px 2px #1f2c56",
                        "padding": "25px",
                    },
                ),
                html.Div([dcc.Graph(id="pie-chart1", figure=pie_country_wise, style=GRAPH_STYLE)]),
                html.Div([dcc.Graph(id="bar-chart", style=GRAPH_STYLE)]),
            ],
            style={"display": "flex"},
        ),
        # Row 3: grouped bar + scatter + donut
        html.Div(
            [
                html.Div([dcc.Graph(id="grouped-bar-chart", style=GRAPH_STYLE)]),
                html.Div(
                    [
                        dcc.Graph(
                            id="scatter_plot",
                            style={"display": "inline-block", "width": "62vh", "margin": "0 1px 0 25px"},
                        )
                    ]
                ),
                html.Div([dcc.Graph(id="donut_graph", style=GRAPH_STYLE)]),
            ],
            style={"display": "flex", "marginTop": "25px"},
        ),
        # Row 4: world map
        html.Div(
            [dcc.Graph(id="world_map")],
            style={"width": "90%", "margin": "0 25px"},
        ),
        # Footer
        html.Div(
            "Created by clevered",
            style={**BANNER_STYLE, "paddingTop": "20px", "paddingBottom": "20px"},
        ),
    ]
)

# ---------------------------------------------------------------------------
# Callbacks
# ---------------------------------------------------------------------------


@app.callback(
    Output("cities_dropdown", "options"),
    Output("cities_dropdown", "value"),
    Input("countries_dropdown", "value"),
)
def update_city_dropdown(country):
    """Populate the city dropdown with unique cities and pick a sensible default."""
    cities = sorted(df.loc[df["Country"] == country, "City"].unique())
    options = [{"label": c, "value": c} for c in cities]
    if not cities:
        return options, None
    # Keep the New Delhi default for India; otherwise use the city with most restaurants.
    if country == DEFAULT_COUNTRY and DEFAULT_CITY in cities:
        return options, DEFAULT_CITY
    top_city = df.loc[df["Country"] == country, "City"].value_counts().index[0]
    return options, top_city


@app.callback(Output("numOfRestCountry", "children"), Input("countries_dropdown", "value"))
def update_country_count(country):
    return int((df["Country"] == country).sum())


@app.callback(Output("numOfRestCity", "children"), Input("cities_dropdown", "value"))
def update_city_count(city):
    return int((df["City"] == city).sum())


@app.callback(Output("bar-chart", "figure"), Input("countries_dropdown", "value"))
def update_bar_chart(country):
    city_count = df.loc[df["Country"] == country, "City"].value_counts().head(10)
    if city_count.empty:
        return empty_figure("No data for this country")
    fig = px.bar(
        x=city_count.index,
        y=city_count.values,
        labels={"x": "Cities", "y": "Number of Restaurants"},
        color_discrete_sequence=px.colors.qualitative.Set1,
    )
    fig.update_layout(plot_bgcolor=PLOT_BG, title_text="Top 10 Cities in Selected Country", title_x=0.5)
    return fig


@app.callback(Output("grouped-bar-chart", "figure"), Input("countries_dropdown", "value"))
def update_grouped_bar_chart(country):
    country_df = df[df["Country"] == country]
    top_cities = country_df["City"].value_counts().head(10).index
    top_df = country_df[country_df["City"].isin(top_cities)]
    if top_df.empty:
        return empty_figure("No data for this country")
    fig = px.histogram(
        top_df,
        y="City",
        color="Has Online delivery",
        barmode="group",
        color_discrete_sequence=px.colors.sequential.Reds_r,
    )
    fig.update_layout(
        plot_bgcolor=PLOT_BG,
        title_text="Restaurants Having Online Delivery Service",
        title_x=0.5,
    )
    return fig


@app.callback(Output("scatter_plot", "figure"), Input("cities_dropdown", "value"))
def update_scatter_plot(city):
    city_df = df[df["City"] == city]
    if city_df.empty:
        return empty_figure("Select a city")
    fig = px.scatter(
        city_df,
        x="Average Cost for two",
        y="Aggregate rating",
        color="Average Cost for two",
        color_continuous_scale=px.colors.sequential.Reds_r,
        hover_data=["Restaurant Name"],
    )
    fig.update_layout(plot_bgcolor=PLOT_BG, title_text="Cost for Two vs. Rating per City", title_x=0.2)
    return fig


@app.callback(
    Output("donut_graph", "figure"),
    Input("countries_dropdown", "value"),
    Input("slider", "value"),
)
def update_donut(country, rating):
    color = RATING_COLORS[rating]
    rating_df = df[(df["Country"] == country) & (df["Rating color"] == color)]
    city_counts = rating_df["City"].value_counts()
    if city_counts.empty:
        return empty_figure(f"No {rating}-star restaurants in {country}")
    fig = px.pie(
        values=city_counts.values,
        names=city_counts.index,
        color_discrete_sequence=px.colors.sequential.Reds_r,
        hole=0.6,
    )
    fig.update_traces(textposition="inside")
    fig.update_layout(
        uniformtext_minsize=12,
        uniformtext_mode="hide",
        title_text="% of Restaurants by Rating Tier",
    )
    return fig


@app.callback(Output("world_map", "figure"), Input("slider", "value"))
def update_world_map(rating):
    color = RATING_COLORS[rating]
    counts = df.loc[df["Rating color"] == color, "Country"].value_counts()
    if counts.empty:
        return empty_figure(f"No {rating}-star restaurants found")
    map_df = pd.DataFrame({"Country": counts.index, "Restaurants": counts.values})
    fig = px.choropleth(
        map_df,
        locations="Country",
        locationmode="country names",
        color="Restaurants",
        color_continuous_scale=px.colors.sequential.Reds,
    )
    fig.update_layout(
        geo={"bgcolor": PLOT_BG},
        title_text="Restaurants by Rating Tier and Country",
        title_x=0.5,
    )
    return fig


# ---------------------------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
