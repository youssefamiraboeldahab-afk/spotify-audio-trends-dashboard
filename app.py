import dash
from dash import dcc, html, Input, Output
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# 1. LOAD CLEANED DATA
df = pd.read_csv("DATA/cleaned_data.csv")

# Sort duration bins logically
duration_order = ["<2 mins", "2-3 mins", "3-4 mins", "4-5 mins", "5+ mins"]

# 2. SPOTIFY DARK THEME PALETTE
COLORS = {
    "bg_dark": "#121212",
    "card_bg": "#181818",
    "spotify_green": "#1DB954",
    "text_light": "#FFFFFF",
    "text_muted": "#B3B3B3",
    "accent_blue": "#2E77D0",
    "accent_orange": "#E66D00",
}

ALL_GENRES = sorted(df["track_genre"].unique())

# 3. APP SETUP WITH DARK THEME (CYBORG)
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.CYBORG], title="Spotify Dashboard")
server = app.server

def kpi_card(kpi_id, label):
    return dbc.Col(
        dbc.Card(
            dbc.CardBody(
                [
                    html.H3(id=kpi_id, className="fw-bold mb-0", style={"color": COLORS["spotify_green"]}),
                    html.Small(label, style={"color": COLORS["text_muted"]}),
                ]
            ),
            style={"backgroundColor": COLORS["card_bg"], "border": "1px solid #282828"},
            className="text-center h-100 shadow-sm",
        ),
        md=3, xs=6, className="mb-3",
    )

def chart_card(graph_id, insight_text, width=6):
    return dbc.Col(
        dbc.Card(
            [
                dcc.Graph(id=graph_id, config={"displayModeBar": False}),
                dbc.CardFooter(html.Small(f"💡 {insight_text}", style={"color": COLORS["text_muted"]}), style={"backgroundColor": "#202020"}),
            ],
            style={"backgroundColor": COLORS["card_bg"], "border": "1px solid #282828"},
            className="h-100 shadow-sm",
        ),
        md=width,
        className="mb-4",
    )

# 4. LAYOUT
app.layout = dbc.Container(
    [
        dbc.Row(
            dbc.Col(
                [
                    html.H1("🎧 Spotify Trends & Audio Analysis", className="fw-bold mb-1", style={"color": COLORS["text_light"]}),
                    html.P(f"Interactive exploratory data analysis across {len(df):,} tracks.", style={"color": COLORS["text_muted"]}),
                ]
            ),
            className="my-4",
        ),
        dbc.Row(
            [
                kpi_card("kpi-total-tracks", "Tracks in View"),
                kpi_card("kpi-avg-pop", "Avg. Popularity"),
                kpi_card("kpi-top-genre", "Top Genre"),
                kpi_card("kpi-avg-duration", "Avg. Duration"),
            ],
            className="mb-3",
        ),
        dbc.Card(
            dbc.CardBody(
                dbc.Row(
                    [
                        dbc.Col(
                            [
                                html.Label("Select Genres", className="fw-bold mb-1", style={"color": COLORS["text_light"]}),
                                dcc.Dropdown(
                                    id="genre-dropdown",
                                    options=[{"label": g, "value": g} for g in ALL_GENRES],
                                    value=ALL_GENRES[:6],
                                    multi=True,
                                    className="text-dark",
                                ),
                            ],
                            md=5,
                        ),
                        dbc.Col(
                            [
                                html.Label("Popularity Range", className="fw-bold mb-1", style={"color": COLORS["text_light"]}),
                                dcc.RangeSlider(
                                    id="popularity-slider",
                                    min=0, max=100, step=1, value=[0, 100],
                                    marks={i: {"label": str(i), "style": {"color": COLORS["text_muted"]}} for i in range(0, 101, 20)},
                                ),
                            ],
                            md=4,
                        ),
                        dbc.Col(
                            [
                                html.Label("Content Type", className="fw-bold mb-1", style={"color": COLORS["text_light"]}),
                                dcc.Checklist(
                                    id="explicit-checklist",
                                    options=[{"label": " Explicit", "value": "Explicit"}, {"label": " Clean", "value": "Clean"}],
                                    value=["Explicit", "Clean"],
                                    inline=True,
                                    inputStyle={"marginRight": "5px", "marginLeft": "10px"},
                                    style={"color": COLORS["text_light"]},
                                ),
                            ],
                            md=3,
                        ),
                    ]
                )
            ),
            style={"backgroundColor": COLORS["card_bg"], "border": "1px solid #282828"},
            className="mb-4 shadow-sm",
        ),
        
        # CATEGORY 1: COMPARISON (6 Charts)
        html.H4("📊 Comparison Analysis", style={"color": COLORS["spotify_green"]}, className="mb-3"),
        dbc.Row([chart_card("col-chart-pop-genre", "Average popularity per selected genre."), chart_card("bar-chart-top-artists", "Most frequent artists in filtered dataset.")]),
        dbc.Row([chart_card("stacked-col-explicit", "Explicit vs. Clean content breakdown."), chart_card("stacked-bar-mode", "Major vs. Minor musical key distribution.")]),
        dbc.Row([chart_card("clustered-col-energy-dance", "Clustered Column: Energy vs Danceability by genre."), chart_card("clustered-bar-acoustic-inst", "Clustered Bar: Acousticness vs Instrumentalness.")]),

        # CATEGORY 2: RELATIONSHIP (2 Charts)
        html.H4("🔗 Audio Relationships", style={"color": COLORS["spotify_green"]}, className="mb-3 mt-2"),
        dbc.Row([chart_card("scatter-energy-loudness", "Energy correlates strongly with loudness."), chart_card("bubble-dance-valence", "Danceability vs Valence (Size = Popularity).")]),
        
        # CATEGORY 3: DISTRIBUTION (3 Charts)
        html.H4("📈 Distributions", style={"color": COLORS["spotify_green"]}, className="mb-3 mt-2"),
        dbc.Row([chart_card("hist-popularity", "Overall popularity score distribution.", width=6), chart_card("box-duration", "Track duration spread by genre.", width=6)]),
        dbc.Row([chart_card("violin-tempo", "Violin Chart: Tempo density spread across genres.", width=12)]),

        # CATEGORY 4: TREND (2 Charts)
        html.H4("⏳ Trends across Duration", style={"color": COLORS["spotify_green"]}, className="mb-3 mt-2"),
        dbc.Row([chart_card("line-pop-duration", "Line Chart: Popularity trends over duration length.", width=6), chart_card("area-energy-dance", "Area Chart: Energy & Danceability intensity across duration buckets.", width=6)]),
    ],
    fluid=True,
    style={"backgroundColor": COLORS["bg_dark"], "minHeight": "100vh", "padding": "20px"},
)

def apply_dark_style(fig, title, xaxis_title, yaxis_title, show_legend=True):
    fig.update_layout(
        title=dict(text=title, font=dict(size=15, color=COLORS["text_light"]), x=0.02),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Arial, sans-serif", size=11, color=COLORS["text_muted"]),
        margin=dict(l=60, r=30, t=50, b=40),
        showlegend=show_legend,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, font=dict(color=COLORS["text_light"])),
        xaxis=dict(title=xaxis_title, showgrid=False, color=COLORS["text_muted"]),
        yaxis=dict(title=yaxis_title, showgrid=True, gridcolor="#282828", color=COLORS["text_muted"]),
    )
    return fig

@app.callback(
    [
        Output("kpi-total-tracks", "children"), Output("kpi-avg-pop", "children"), Output("kpi-top-genre", "children"), Output("kpi-avg-duration", "children"),
        Output("col-chart-pop-genre", "figure"), Output("bar-chart-top-artists", "figure"), Output("stacked-col-explicit", "figure"),
        Output("stacked-bar-mode", "figure"), Output("clustered-col-energy-dance", "figure"), Output("clustered-bar-acoustic-inst", "figure"),
        Output("scatter-energy-loudness", "figure"), Output("bubble-dance-valence", "figure"), Output("hist-popularity", "figure"),
        Output("box-duration", "figure"), Output("violin-tempo", "figure"), Output("line-pop-duration", "figure"), Output("area-energy-dance", "figure"),
    ],
    [Input("genre-dropdown", "value"), Input("popularity-slider", "value"), Input("explicit-checklist", "value")],
)
def update_dashboard(selected_genres, pop_range, explicit_filter):
    if not selected_genres: selected_genres = ALL_GENRES
    if not explicit_filter: explicit_filter = ["Explicit", "Clean"]

    f_df = df[df["track_genre"].isin(selected_genres) & df["popularity"].between(pop_range[0], pop_range[1]) & df["explicit_str"].isin(explicit_filter)]

    if f_df.empty:
        empty = go.Figure().update_layout(annotations=[dict(text="No data found", showarrow=False, font=dict(color="white"))], paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
        return ("0", "—", "—", "—") + tuple(empty for _ in range(13))

    kpi_total = f"{len(f_df):,}"
    kpi_avg_pop = f"{f_df['popularity'].mean():.1f}"
    kpi_top_genre = f_df.groupby("track_genre")["popularity"].mean().idxmax()
    kpi_avg_dur = f"{f_df['duration_min'].mean():.1f} min"

    # 1. Avg Popularity by Genre
    avg_pop = f_df.groupby("track_genre")["popularity"].mean().reset_index().sort_values("popularity", ascending=False)
    fig1 = apply_dark_style(px.bar(avg_pop, x="track_genre", y="popularity", color_discrete_sequence=[COLORS["spotify_green"]]), "Average Popularity by Genre", "Genre", "Avg Popularity", False)

    # 2. Top 10 Artists
    top_art = f_df["artists"].value_counts().nlargest(10).reset_index()
    top_art.columns = ["artists", "count"]
    fig2 = px.bar(top_art.sort_values("count"), x="count", y="artists", orientation="h", color_discrete_sequence=[COLORS["accent_blue"]])
    fig2 = apply_dark_style(fig2, "Top 10 Artists", "Tracks", "", False)
    fig2.update_layout(margin=dict(l=160, r=20, t=50, b=40), yaxis=dict(autorange="reversed", tickfont=dict(size=10)))

    # 3. Explicit vs Clean
    exp_cnt = f_df.groupby(["track_genre", "explicit_str"]).size().reset_index(name="count")
    fig3 = apply_dark_style(px.bar(exp_cnt, x="track_genre", y="count", color="explicit_str", barmode="stack", color_discrete_map={"Clean": COLORS["spotify_green"], "Explicit": COLORS["accent_orange"]}), "Explicit vs Clean Mix", "Genre", "Count")

    # 4. Major vs Minor Key
    mode_cnt = f_df.groupby(["track_genre", "mode_str"]).size().reset_index(name="count")
    fig4 = apply_dark_style(px.bar(mode_cnt, x="count", y="track_genre", color="mode_str", barmode="stack", orientation="h", color_discrete_map={"Major": COLORS["accent_blue"], "Minor": "#E91E63"}), "Major vs Minor Key", "Count", "Genre")

    # 5. Clustered Column: Energy vs Danceability by genre (Week 2)
    clust_col_data = f_df.groupby("track_genre")[["energy", "danceability"]].mean().reset_index()
    clust_col_melt = clust_col_data.melt(id_vars="track_genre", value_vars=["energy", "danceability"], var_name="Feature", value_name="Value")
    fig5 = apply_dark_style(px.bar(clust_col_melt, x="track_genre", y="Value", color="Feature", barmode="group", color_discrete_map={"energy": COLORS["spotify_green"], "danceability": COLORS["accent_blue"]}), "Clustered Column: Energy vs Danceability", "Genre", "Average Value")

    # 6. Clustered Bar: Acousticness vs Instrumentalness (Week 2)
    clust_bar_data = f_df.groupby("track_genre")[["acousticness", "instrumentalness"]].mean().reset_index()
    clust_bar_melt = clust_bar_data.melt(id_vars="track_genre", value_vars=["acousticness", "instrumentalness"], var_name="Feature", value_name="Value")
    fig6 = apply_dark_style(px.bar(clust_bar_melt, x="Value", y="track_genre", color="Feature", barmode="group", orientation="h", color_discrete_map={"acousticness": COLORS["accent_orange"], "instrumentalness": "#9C27B0"}), "Clustered Bar: Acousticness vs Instrumentalness", "Average Value", "Genre")

    # 7. Scatter Energy vs Loudness
    fig7 = apply_dark_style(px.scatter(f_df.sample(min(len(f_df), 400)), x="energy", y="loudness", color="track_genre"), "Energy vs Loudness Correlation", "Energy", "Loudness (dB)")

    # 8. Bubble Danceability vs Valence
    rel_df = f_df.groupby("track_genre", as_index=False)[["danceability", "valence", "popularity"]].mean()
    fig8 = apply_dark_style(px.scatter(rel_df, x="danceability", y="valence", size="popularity", color="track_genre"), "Danceability vs Valence", "Danceability", "Valence")

    # 9. Histogram Popularity
    fig9 = apply_dark_style(px.histogram(f_df, x="popularity", nbins=20, color_discrete_sequence=[COLORS["spotify_green"]]), "Popularity Score Distribution", "Popularity Score", "Track Count", False)

    # 10. Box Plot Duration
    fig10 = apply_dark_style(px.box(f_df, x="track_genre", y="duration_min", color="track_genre"), "Track Duration Spread", "Genre", "Duration (mins)", False)

    # 11. Violin Chart: Tempo Density (Week 7)
    fig11 = apply_dark_style(px.violin(f_df, x="track_genre", y="tempo", color="track_genre", box=True, points=False), "Violin Chart: Tempo Density Distribution", "Genre", "Tempo (BPM)", False)

    # 12. Line Chart (Duration Trend)
    avg_dur = f_df.groupby("duration_bin", observed=True)["popularity"].mean().reindex(duration_order).dropna().reset_index()
    fig12 = apply_dark_style(px.line(avg_dur, x="duration_bin", y="popularity", markers=True, color_discrete_sequence=[COLORS["spotify_green"]]), "Popularity Trend by Track Duration", "Duration Range", "Avg Popularity", False)

    # 13. Area Chart: Energy & Danceability Intensity across Duration (Week 9)
    area_dur = f_df.groupby("duration_bin", observed=True)[["energy", "danceability"]].mean().reindex(duration_order).dropna().reset_index()
    area_melt = area_dur.melt(id_vars="duration_bin", value_vars=["energy", "danceability"], var_name="Feature", value_name="Intensity")
    fig13 = apply_dark_style(px.area(area_melt, x="duration_bin", y="Intensity", color="Feature", color_discrete_map={"energy": COLORS["spotify_green"], "danceability": COLORS["accent_blue"]}), "Area Chart: Energy & Danceability across Duration", "Duration Range", "Mean Intensity")

    return (kpi_total, kpi_avg_pop, kpi_top_genre, kpi_avg_dur, fig1, fig2, fig3, fig4, fig5, fig6, fig7, fig8, fig9, fig10, fig11, fig12, fig13)

if __name__ == "__main__":
    app.run(debug=True, port=8050)