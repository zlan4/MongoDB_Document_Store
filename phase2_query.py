from DatabaseManager import DatabaseManager
from datetime import datetime
import sys

def main():
    DBMAN.connect()
    while True:
        print_options()
        user_choice = input("Select Option (1-4): ")
        if user_choice == "1":
            while True:
                media_choice = input("Enter a media type- news or blog: ")
                media_choice = media_choice.lower()
                if media_choice not in ["news", "blog"]:
                    print("Please enter valid media type\n")
                    continue
                break
            print_most_common_words(media_choice)
        elif user_choice == "2":
            while True:
                date_input = input("Enter a date(e.g- September 1, 2015): ")
                splitDate = date_input.split(' ')
                if len(splitDate) != 3:
                    print("Please enter valid date")
                    continue
                month, day, year = splitDate[0], splitDate[1][0:-1], splitDate[2]
                if not check_month_validity(month, day, year):
                    print("Please enter valid date")
                    continue
                break
            print_article_count_difference(month, day, year)
        elif user_choice == "3":
            print_top_news_sources()
        elif user_choice == "4":
            media_source = input("Enter a media source: ")
            print_recent_articles(media_source)
        elif user_choice == "5":
            break
        else:
            print("Please enter a number from 1-4\n")

def print_most_common_words(media_choice):
    """Prints the top 5 most common words from a provided media_choice
    
    Args:
        media_choice: Either "blog" or "news"
    """
    if media_choice == "blog":
        print("Top 5 in blogs")
        # Code here to find top 5 most common words in blogs
        pass
    elif media_choice == "news":
        print("Top 5 in news")
        # Code here to find top 5 most common words in news
        pass

def print_article_count_difference(month, day, year):
    print("Count diff")
    # Print number of news articles, number of blog articles, which has more and by how many
    # If both are 0, print("No articles were published on this day")
    return

def print_top_news_sources():
    print("Top news sources from 2015")
    # Find the top 5 news sources that produced the most articles in 2015
    # Print Number of articles and names of news sources
    return

def print_recent_articles(media_source):
    print("Recent articles from source")
    # Check if the media source exists in teh database
    if True:
        # Print the top 5 articles from the provided 
    else:
        print("The source provided was not found")
    
def print_options():
    print("__________MENU OPTIONS__________")
    print("1. Most Common Words by Media Type")
    print("2. Article Count Difference Between News and Blogs")
    print("3. Top 5 News Sources by Article Count (2015)")
    print("4. 5 Most Recent Articles by Source")
    print("5. Exit Program")

def check_month_validity(month, day, year):
    """Checks if the date provided is valid.

    Args:
        month (str): The month provided, for valid month, the full month name should be provided
        day (str): The day of the month
        year (str): The year provided

    """
    try:
        date_str = f"{month} {day} {year}"
        datetime.strptime(date_str, "%B %d %Y")
        return True
    except ValueError:
        return False

if __name__ == "__main__":
    if len(sys.argv) == 2:
        serverPort = int(sys.argv[1])
    DBMAN = DatabaseManager(serverPort, None, False)
    main()