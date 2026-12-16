# Spotify Tracks Analysis

This project explores the Spotify Tracks Dataset from Kaggle (about 114,000
tracks across 114 genres).

## Research question

Which audio features are associated with a track's popularity, and how do
genres differ in their audio profiles?

The analysis will also compare explicit and non-explicit tracks. A popularity
prediction model (popular means popularity above 70) is an optional extension.
The dataset does not include release dates, so it cannot be used to analyze
trends over time.

## Get the data

From this directory, install the dependency and run the main script:

```bash
python -m pip install -r requirements.txt
python main.py
```

The script reads the dataset directly from Kaggle into a pandas DataFrame and
prints the number of tracks and columns. The CSV is inside Kaggle's ZIP
download, so the script tells pandas to read the ZIP directly. It does not
create a local data file. You need an internet connection.

## Analysis roadmap

- Profile and clean the tracks, including missing values, duplicates, and
  popularity values of zero.
- Explore the dataset and summarize tracks and genres.
- Compare explicit and non-explicit tracks.
- Calculate and visualize correlations between audio features and popularity.
- Compare audio-feature profiles across genres.
- Optionally predict whether a track has popularity above 70.

## Dataset source

[Spotify Tracks Dataset on Kaggle](https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset)

## Documentation

For the analysis, we use the lib panda. Here is the link of the documentation: [pandas.pydata.org](https://pandas.pydata.org/docs/)