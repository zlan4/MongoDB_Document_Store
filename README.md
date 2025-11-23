[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/THJ5OpUp)
# CMPUT 291 Project 2 - Fall 2025  
Group member names and ccids (2-3 members)  
  polisett, Vijay Polisetti  
  zlan4, Emily Lan

# Steps required to run the code
- In the command line, type “python3 load-json.py chunk_1.json <port number>”, where port number is the one under which the MongoDB server is running.
- To run the program that will allow the user to perform operations on the collection, type “python3 phase2_query.py <port number>” in the command line, where port number is the same as the one used in the previous step.
- The system will continuously prompt the user to enter a number between 1 and 4, with each indicating a type of operation, until the user enters 5 to exit the program.
- If the user enters 1, the system will then prompt the user to enter a media type, either “news” or “blog.” After that, the system will print the top 5 most common words that appear in the content for that media type, along with how many times they appear in descending order of frequency. 
- If the user enters 2, the system prompts the user to enter a date in the form of {full month name} {numerical date}, {numerical full year} (i.e., September 1, 2015). The system will print for that day the number of news and blog articles and which media type had more articles and by how many. If no articles were published that day, the count for both media types will be 0, and the message “No articles were published on this day” will be printed.
- If the user enters 3, the user will be able to see the top 5 news sources that published the most articles in 2015. The system will print the names of those sources and the number of articles published by each.
- If the user enters 4, they will be prompted to enter a source name. If it exists, the top 5 most recent articles from that source will be displayed. Each output includes the article title and publication date in the format YYYY-MM-DD. The articles are sorted from the most recently to the least recently published. If the source provided by the user doesn’t exist, an appropriate message will be printed instead.
- The user can also use keyboard interrupt to exit the program at any time

# Names of anyone you have collaborated with (as much as it is allowed within the course policy) or a line saying that you did not collaborate with anyone else.  
No AI tools were used for this project.
We did not collaborate with anyone else.
