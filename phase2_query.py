from DatabaseManager import DatabaseManager
from datetime import datetime
import sys
from collections import Counter
import re

def main():
    DBMAN.connect()
    while True:
        print_options()
        print()
        user_choice = input("Select Option (1-5): ")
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
                if len(splitDate) != 3 or ',' not in date_input:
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
            while True:
                media_source = input("Enter a media source: ")
                media_source = re.escape(media_source)
                if print_recent_articles(media_source):
                    break
        elif user_choice == "5":
            break
        else:
            print("Please enter a number from 1-5\n")

def print_most_common_words(media_choice):
    """Prints the top 5 most common words in the content from a provided media_choice. All items tied at the 5th position are displayed
    
    Args:
        media_choice: Either "blog" or "news"
    """
    try:
        cursor = DBMAN.myCollection.find({"media-type": {"$regex": f"^{media_choice}$", "$options": "i"}})
        all_words = []
        for doc in cursor:
            text = doc.get("content", "").lower()
            text = re.sub(r'[\s\u2028]+', ' ', text)
            words = re.findall(r'[a-z0-9_-]+', text)
            all_words.extend(words)
        if not all_words:
            print(f"\nNo {media_choice} articles found or no words to analyze\n")
            return
        word_counts = Counter(all_words)
        all_sorted = word_counts.most_common()
        if len(all_sorted) <= 5:
            top_words = all_sorted
        else:
            fifth_count = all_sorted[4][1]
            top_words = all_sorted[:5]
            index = 5
            while index < len(all_sorted) and all_sorted[index][1] == fifth_count:
                top_words.append(all_sorted[index])
                index += 1
        print(f"\nTop most common words in {media_choice}:\n")
        current_rank = 1
        for i, (word, count) in enumerate(top_words):
            if i > 0 and count < top_words[i-1][1]:
                current_rank = i + 1
            print(f"{current_rank}. '{word}': {count} occurrences")
        print()
    except Exception as e:
        print(f"\nError analyzing words: {e}\n")

def print_article_count_difference(month, day, year):
    """Prints the number of news and blogs articles published on a provided date, including which media had more articles and by how many. If no articles were published that day, an appropriate message is displayed.
    
    Args:
        month: full month name, day: integer date, year: full year
    """
    try:
        month_num = datetime.strptime(month, "%B").month
        formatted_date = f"{year}-{month_num:02d}-{int(day):02d}"
        news_count = DBMAN.myCollection.count_documents({"media-type": {"$regex": "^news$", "$options": "i"}, "published": {"$regex": f"^{formatted_date}"}})
        blog_count = DBMAN.myCollection.count_documents({"media-type": {"$regex": "^blog$", "$options": "i"}, "published": {"$regex": f"^{formatted_date}"}})
        print(f"\nArticle Count for {month} {day}, {year}:\n")
        print(f"News articles: {news_count}")
        print(f"Blog articles: {blog_count}")
        
        if news_count == 0 and blog_count == 0:
            print("No articles were published on this day.")
        else:
            if news_count > blog_count:
                difference = news_count - blog_count
                print(f"News had more articles by {difference}")
            elif blog_count > news_count:
                difference = blog_count - news_count
                print(f"Blogs had more articles by {difference}")
            else:
                print("Both media types had the same number of articles\n")
        print()
    except Exception as e:
        print(f"\nError analyzing words: {e}\n")

def print_top_news_sources():
    """Finds the top 5 news sources that produced the most articles in 2015 and prints the names of the news sources and the number of articles
    
    Args: None
    """
    try:
        pipeline = [
            {
                "$match": {
                    "media-type": {"$regex": "^news$", "$options": "i"},
                    "published": {"$regex": "^2015-"}
                }
            },
            {
                "$group": {
                    "_id": "$source",
                    "article_count": {"$sum": 1}
                }
            },
            {
                "$sort": {"article_count": -1}
            }
        ]
        results = list(DBMAN.myCollection.aggregate(pipeline))
        print("\nTop 5 News Sources by Article Count (2015):\n")
        if not results:
            print("No news articles found for 2015\n")
            return
        if len(results) <= 5:
            top_results = results
        else:
            fifth_position_count = results[4]["article_count"]
            top_results = [r for r in results if r["article_count"] >= fifth_position_count]
        current_rank = 1
        for i, result in enumerate(top_results):
            if i > 0 and result["article_count"] < top_results[i-1]["article_count"]:
                current_rank = i + 1
            source = result["_id"] if result["_id"] else "Unknown Source"
            count = result["article_count"]
            print(f"{current_rank}. {source}: {count} articles")
        print()
    except Exception as e:
        print(f"\nError analyzing words: {e}\n")

def print_recent_articles(media_source):
    """ Finds the five latest articles from the given media source and prints their
    """
    cursor = DBMAN.myCollection.find({"source": {"$regex": f"^{media_source}$", "$options":"i"}}).sort([("published", -1)])
    articles = cursor.to_list()
    if len(articles) != 0:
        print("")
        rankedArticles = []
        previousTimestamp = None
        currentRank = 1
        for item in articles:
            currentTimestamp = item["published"]
            if previousTimestamp is None:
                pass
            elif currentTimestamp != previousTimestamp:
                currentRank += 1
            rankedArticles.append([currentRank, item])
            previousTimestamp = currentTimestamp
        final_list = []
        for rank, article in rankedArticles:
            if rank <= 5:
                final_list.append([rank, article])
            else:
                break
        count = 1
        for rank, item in final_list:
            print(f"{rank}.")
            print("Title         :",item["title"])
            print("Published Date:", item["published"].split("T")[0])
            print("")
            if count == 5 and rank < 5:
                break
            count +=1 
        return True
    else:
        print("\nThe source provided was not found\n")
        return False
    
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
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram exited by user")