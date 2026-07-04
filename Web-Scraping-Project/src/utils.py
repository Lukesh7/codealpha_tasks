import pandas as pd


def show_summary():

    df = pd.read_csv("data/cleaned_books.csv")

    print()

    print(df.head())

    print()

    print("Total Books :", len(df))

    print("Average Price :", round(df["Price"].mean(),2))

    print("Highest Price :", df["Price"].max())

    print("Lowest Price :", df["Price"].min())