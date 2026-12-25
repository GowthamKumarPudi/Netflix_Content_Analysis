# Netflix Content Intelligence

Data Analysis Using Python internship project (Auspify Technologies) by Pudi Gowtham Kumar.

**Question:** which markets and audiences does this Netflix catalogue serve?

## Summary
The catalogue is mostly movies, concentrated in a few countries and aimed mainly at adults and teens.

## Tools
Python, pandas, Matplotlib, Seaborn, Plotly, Streamlit, Jupyter

## Data and cleaning
The raw data has 8,790 records and 10 columns, with titles added up to 25 September 2021.

| Issue | Action | Records |
|---|---|---|
| Director marked `Not Given` | Relabelled `Unknown` | 2,588 before deduplication |
| Country marked `Not Given` | Relabelled `Unknown` | 287 before deduplication |
| Duplicates apart from `show_id` | Kept the first copy | 4 removed |
| Date-like titles | Restored three, flagged the rest | see `title_suspect` |

The cleaned data has **8,786 titles**.

## Findings

### Content types
6,123 movies (69.7%) and 2,663 TV shows (30.3%).

### Countries
| Country | Titles | Share of known | TV share |
|---|---|---|---|
| United States | 3,240 | 38.1% | 26.1% |
| India | 1,056 | 12.4% | 7.7% |
| United Kingdom | 638 | 7.5% | 39.3% |
| Pakistan | 420 | 4.9% | 83.1% |

The top three countries account for 58.1% of titles with a known country.

### Release year trend
Titles by release year rose from 555 (2015) to 901 (2016) and peaked at 1,144 (2018). They fell 10.1% in 2019 and 7.4% in 2020. 2021 is partial.

### Ratings and genres
| Audience group | Share |
|---|---|
| Adults | 45.6% |
| Teens | 30.1% |
| Older kids | 16.9% |
| Kids | 6.5% |
| Unrated | 0.9% |

Audience groups are my own grouping of the ratings. Drama and comedy lead in both movies and TV shows.

## Recommendations
- Check viewing hours before changing the content mix.
- Consider wider country sourcing, and test demand for more Indian series.
- Consider more family movies if families are a priority.
- Investigate the recent fall in release-year counts before calling it a strategy change.

## Dashboard features
- Filters for type, country, rating and release year
- Release-year and date-added trends
- Years from release to arrival
- Genre mix by country
- Movie length, TV seasons and director credits
- Similar-title finder using Jaccard similarity on genre tags
- Filtered data download

## Project structure
```
app.py              Streamlit dashboard
requirements.txt    Dashboard packages
Netflix_logo.png    Header image
data/               Raw and cleaned data
notebooks/          Task notebooks
images/             Exported charts
```

## Run the dashboard
```
pip install -r requirements.txt
streamlit run app.py
```

## Limitations
- Each title lists only one country.
- There is no viewing, revenue or cost data.
- The data does not show where a title can be streamed.
- A title can have several genres.

## Disclaimer
Independent internship project. Not affiliated with or endorsed by Netflix.
