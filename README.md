# Netflix Content Analysis

Which markets and audiences does this Netflix catalogue serve? Data cleaning, analysis and an interactive dashboard built with Python, pandas, Plotly and Streamlit.

## Dashboard features
- Filters for type, country, rating and release year
- Release-year and date-added trends
- Years from release to arrival
- Genre mix by country
- Movie length, TV seasons and director credits
- Similar-title finder using Jaccard similarity on genre tags
- Filtered data download

## Key findings
- 8,786 titles after cleaning: 6,123 movies and 2,663 TV shows.
- The US, India and the UK account for 58.1% of titles with a known country.
- Adult-rated titles make up 45.6% and teen-rated titles 30.1%.
- TV shows are 83.1% of titles from Pakistan, but only 7.7% of titles from India.
- Drama and comedy are leading genres for both movies and TV shows.

## Data cleaning
- Relabelled `Not Given` directors and countries as `Unknown`.
- Removed 4 records that were duplicates apart from `show_id`.
- Restored three date-like titles and flagged the rest.

## Limitations
- Data runs to September 2021, so 2021 is a partial year.
- Each title lists only one country.
- Counts describe the catalogue, not viewership.
- Audience groups are my own grouping of the ratings.

## Run it
```
pip install -r requirements.txt
streamlit run app.py
```

## Disclaimer
Independent internship project. Not affiliated with or endorsed by Netflix.
