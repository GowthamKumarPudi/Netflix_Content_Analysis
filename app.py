from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

LOGO = str(Path(__file__).parent / "Netflix_logo.png")
st.set_page_config(page_title="Netflix Content Intelligence", page_icon=LOGO, layout="wide")


@st.cache_data
def load():
    d = pd.read_csv(Path(__file__).parent / "data" / "netflix_clean.csv")
    d["date_added"] = pd.to_datetime(d["date_added"])
    d["year_added"] = d["date_added"].dt.year
    d["lag"] = (d["year_added"] - d["release_year"]).clip(lower=0)
    d["length"] = d["duration"].str.extract(r"(\d+)", expand=False).astype(int)
    d["genres"] = d["listed_in"].str.split(", ")
    return d


def bar(series, title):
    data = series.rename_axis("item").reset_index(name="titles")
    fig = px.bar(data, x="titles", y="item", orientation="h", title=title)
    fig.update_yaxes(autorange="reversed", title="")
    return fig


df = load()
logo_col, title_col = st.columns([1, 12], vertical_alignment="center")
logo_col.image(LOGO, width=70)
title_col.title("Netflix Content Intelligence")
st.caption("Independent internship project. Not affiliated with or endorsed by Netflix.")
st.caption("Catalogue data to September 2021. Counts show supply, not viewership.")

st.sidebar.header("Filters")
kind = st.sidebar.multiselect("Type", ["Movie", "TV Show"], ["Movie", "TV Show"])
country = st.sidebar.multiselect("Country", sorted(df["country"].unique()))
rating = st.sidebar.multiselect("Rating", sorted(df["rating"].unique()))
lo, hi = int(df["release_year"].min()), int(df["release_year"].max())
years = st.sidebar.slider("Release year", lo, hi, (lo, hi))

view = df[df["type"].isin(kind) & df["release_year"].between(*years)]
if country:
    view = view[view["country"].isin(country)]
if rating:
    view = view[view["rating"].isin(rating)]
if view.empty:
    st.warning("No titles match these filters.")
    st.stop()

a, b, c, d = st.columns(4)
a.metric("Titles", f"{len(view):,}")
b.metric("Movie share", f"{(view['type'] == 'Movie').mean():.1%}")
c.metric("Median years to arrive", f"{view['lag'].median():.0f}")
d.metric("Countries", view.loc[view["country"] != "Unknown", "country"].nunique())

overview, geo, time, audience, deep, finder, data = st.tabs(
    ["Overview", "Countries", "Trends", "Audience", "Deep dive", "Similar titles", "Data & method"])

genres = view["genres"].explode()
genres = genres[~genres.str.startswith("International")]

with overview:
    left, right = st.columns(2)
    left.plotly_chart(px.pie(view, names="type", hole=0.5, title="Movies vs TV shows"))
    right.plotly_chart(bar(genres.value_counts().head(10), "Top genres"))
    st.info(f"**For this selection:** the leading genre is {genres.mode().iat[0] if len(genres) else 'n/a'}, "
            f"and the most common rating is {view['rating'].mode().iat[0]}.")

with geo:
    known = view[view["country"] != "Unknown"]
    if known.empty:
        st.write("No country data for this selection.")
    else:
        top = known["country"].value_counts().head(10)
        st.plotly_chart(bar(top, "Top countries"))
        x = known[known["country"].isin(top.index)].explode("genres", ignore_index=True)
        x = x[~x["genres"].str.startswith("International")]
        x = x[x["genres"].isin(x["genres"].value_counts().head(10).index)]
        if not x.empty:
            heat = pd.crosstab(x["country"], x["genres"], normalize="index") * 100
            st.plotly_chart(px.imshow(heat.round(1), text_auto=True, aspect="auto",
                                      title="Genre mix by country (% of genre tags shown)"))

with time:
    r = view.groupby(["release_year", "type"]).size().reset_index(name="titles")
    st.plotly_chart(px.line(r, x="release_year", y="titles", color="type",
                            title="Titles by release year (2021 is partial)"))
    g = view.groupby(["year_added", "type"]).size().reset_index(name="titles")
    st.plotly_chart(px.bar(g, x="year_added", y="titles", color="type",
                           title="Titles added by year (2021 is partial)"))
    months = view.groupby(view["date_added"].dt.month).size()
    months.index = [pd.Timestamp(2000, m, 1).strftime("%b") for m in months.index]
    st.plotly_chart(px.bar(x=months.index, y=months.values, title="Additions by month, all years",
                           labels={"x": "Month", "y": "Titles"}))

with audience:
    st.plotly_chart(px.histogram(view, x="rating", color="type", barmode="group",
                                 title="Ratings by content type"))

with deep:
    left, right = st.columns(2)
    for col, t, label in [(left, "Movie", "Minutes"), (right, "TV Show", "Seasons")]:
        part = view[view["type"] == t]
        if not part.empty:
            col.plotly_chart(px.histogram(part, x="length", title=f"{t} length",
                                          labels={"length": label}))
    st.plotly_chart(px.histogram(view, x="lag", color="type",
                                 title="Years between release and arrival"))
    directors = view.loc[view["director"] != "Unknown", "director"].value_counts().head(10)
    st.plotly_chart(bar(directors, "Most frequent director credits"))

with finder:
    st.write("Finds titles of the same type with the most similar genre tags. Ignores sidebar filters.")
    labels = df["title"] + " (" + df["release_year"].astype(str) + ", " + df["type"] + ")"
    i = st.selectbox("Pick a title", df.index, format_func=labels.get)
    base = set(df.at[i, "genres"])
    score = df["genres"].map(lambda g: len(base & set(g)) / len(base | set(g)))
    match = df.assign(match=(score * 100).round())
    match = match[(match["type"] == df.at[i, "type"]) & (match.index != i)]
    st.dataframe(match.sort_values(["match", "release_year"], ascending=False).head(10)
                 [["title", "release_year", "country", "rating", "listed_in", "match"]],
                 hide_index=True)

with data:
    st.markdown("""
**Cleaning:** missing directors and countries labelled `Unknown`, 4 duplicates removed,
three date-like titles restored.

**Limits:** one country per title, no viewing or revenue data, 2021 is partial.
""")
    cols = ["title", "type", "director", "country", "date_added", "release_year", "rating", "duration", "listed_in"]
    st.dataframe(view[cols], hide_index=True)
    st.download_button("Download filtered data", view[cols].to_csv(index=False),
                       "netflix_filtered.csv", "text/csv")