from src.scraper import scrape_books
from src.cleaner import clean_data
from src.utils import show_summary


def main():

    scrape_books()

    clean_data()

    show_summary()


if __name__ == "__main__":

    main()