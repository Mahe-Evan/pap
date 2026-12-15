import pandas as pd


DATASET_URL = (
    "https://www.kaggle.com/api/v1/datasets/download/"
    "maharshipandya/-spotify-tracks-dataset"
)


def main() -> None:
    tracks = pd.read_csv(DATASET_URL, compression="zip")

    print(f"Loaded {len(tracks):,} tracks and {len(tracks.columns)} columns.")


if __name__ == "__main__":
    main()
