"""CP1404 Practical 10 - Wiki exercise"""

import wikipedia
from bs4 import GuessedAtParserWarning

search_choice = input("Enter page title: ")
while search_choice != "":
    try:
        current_page = wikipedia.page(search_choice, auto_suggest=False)
        print(current_page.title)
        print(current_page.summary)
        print(current_page.url)
    except wikipedia.exceptions.DisambiguationError as e:
        print("We need a more specific title. Try one of the following, or a new search: ")
        print(e.options)
    except wikipedia.exceptions.PageError:
        print(f"Page id \"{search_choice}\" does not match any pages. Try another id!")

    search_choice = input("Enter page title: ")

print("Thank you.")
