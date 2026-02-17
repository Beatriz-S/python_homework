"""Assignment 12 Task 4: Dash dashboard - GDP per capita by country."""

from dash import Dash, dcc, html, Input, Output, callback
import plotly.express as px

df = px.data.gapminder()
countries = df["country"].drop_duplicates().sort_values()

app = Dash(__name__)
server = app.server

app.layout = html.Div(
    [
        html.H1("GDP per Capita Over Time"),
        dcc.Dropdown(
            id="country-dropdown",
            options=[{"label": c, "value": c} for c in countries],
            value="Canada",
        ),
        dcc.Graph(id="gdp-growth"),
    ]
)


@callback(
    Output("gdp-growth", "figure"),
    Input("country-dropdown", "value"),
)
def update_graph(country):
    filtered_df = df[df["country"] == country]
    fig = px.line(
        filtered_df,
        x="year",
        y="gdpPercap",
        title=f"GDP per Capita ({country})",
    )
    fig.update_layout(xaxis_title="Year", yaxis_title="GDP per Capita")
    return fig


if __name__ == "__main__":
    app.run(debug=True)
