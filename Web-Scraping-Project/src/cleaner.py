import pandas as pd

RATING = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

def clean_data():
    df = pd.read_csv("data/raw_books.csv")

    df["Price"] = (
        df["Price"]
        .str.replace(r"[^0-9.]", "", regex=True)
        .astype(float)
    )

    df["Rating"] = df["Rating"].map(RATING)

    df.to_csv("data/cleaned_books.csv", index=False)

    print("Clean dataset saved.")