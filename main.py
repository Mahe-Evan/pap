import pandas as pd

from data_cleaning import clean_tracks


DATASET_URL = (
    "https://www.kaggle.com/api/v1/datasets/download/"
    "maharshipandya/-spotify-tracks-dataset"
)


def main() -> None:
    raw_tracks = pd.read_csv(DATASET_URL, compression="zip")
    result = clean_tracks(raw_tracks)
    print(
        f"Prepared {len(result.tracks_unique):,} unique-track rows and "
        f"{len(result.track_genre_rows):,} track-genre rows."
    )


if __name__ == "__main__":
    main()
