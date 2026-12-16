from dataclasses import dataclass
from typing import Tuple

import pandas as pd


@dataclass(frozen=True)
class CleaningResult:
    tracks_unique: pd.DataFrame
    track_genre_rows: pd.DataFrame


def _remove_source_index(tracks: pd.DataFrame) -> pd.DataFrame:
    if "Unnamed: 0" not in tracks:
        return tracks.copy()

    source_index = tracks["Unnamed: 0"].reset_index(drop=True)
    expected_index = pd.Series(range(len(tracks)), name="Unnamed: 0")
    if source_index.equals(expected_index):
        return tracks.drop(columns="Unnamed: 0").copy()
    return tracks.copy()


def _make_analysis_tables(
    tracks: pd.DataFrame,
) -> Tuple[pd.DataFrame, pd.DataFrame]:
    identified = tracks.loc[tracks["track_id"].notna()]
    unidentified = tracks.loc[tracks["track_id"].isna()]

    metadata = [
        column
        for column in tracks.columns
        if column not in {"track_id", "track_genre", "popularity"}
    ]
    if metadata:
        conflicts = identified.groupby("track_id")[metadata].nunique(
            dropna=False
        ).gt(1).any(axis=1)
        if conflicts.any():
            examples = conflicts[conflicts].index[:5].tolist()
            raise ValueError(
                f"Conflicting non-genre metadata for track IDs: {examples}"
            )

    pair_popularity = identified.groupby(["track_id", "track_genre"])[
        "popularity"
    ].nunique(dropna=False)
    if pair_popularity.gt(1).any():
        raise ValueError(
            "Some track_id/track_genre pairs have conflicting popularity values."
        )

    track_genre_rows = pd.concat(
        [
            identified.drop_duplicates(["track_id", "track_genre"]),
            unidentified,
        ],
        ignore_index=True,
    )
    tracks_unique = identified.drop_duplicates("track_id").copy()
    median_popularity = identified.groupby("track_id")["popularity"].median()
    tracks_unique["popularity"] = tracks_unique["track_id"].map(median_popularity)
    tracks_unique = pd.concat(
        [tracks_unique, unidentified], ignore_index=True
    ).drop(columns="track_genre")

    return tracks_unique, track_genre_rows


def clean_tracks(raw_tracks: pd.DataFrame) -> CleaningResult:
    required = {"track_id", "track_genre", "popularity"}
    missing_columns = required.difference(raw_tracks.columns)
    if missing_columns:
        raise ValueError(f"Dataset is missing columns: {sorted(missing_columns)}")

    tracks = _remove_source_index(raw_tracks).drop_duplicates()
    tracks_unique, track_genre_rows = _make_analysis_tables(tracks)
    return CleaningResult(
        tracks_unique=tracks_unique,
        track_genre_rows=track_genre_rows,
    )
