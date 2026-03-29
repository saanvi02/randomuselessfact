import requests

def factfetching(url:str):

    try:
        response = requests.get(url)

        if response.status_code == 200:

            facts = response.json()

            print(f"Did you know? {facts['text']}")

        else:
            print("Facts not retrieved")
    
    except:

        print("Error")


def main():

    print("Welcome to fact fetcher game")

    print("Choose a random fact category")

    categories = { "1" : "General Fact",
                  "2": "Technology fact",
                  "3" : "History fact",
                  "4": "Science fact"}
    
    for key,category in categories.items():
        print(f"{key}.{category}")
    
    while True:

        choice = input("Enter a category number or 'q' to quit")

        if choice.lower() == 'q':
            print('Goodbye!')
            break

        elif choice == "1":
            url = "https://uselessfacts.jsph.pl/random.json?language=en"

        elif choice == "2":
            url = "https://uselessfacts.jsph.pl/Technology.json?language=en"

        elif choice == "3":
            url = "https://uselessfacts.jsph.pl/History.json?language=en"

        elif choice == "4":
            url = "https://uselessfacts.jsph.pl/Science.json?language=en"

        else:
            print("Please enter a valid choice")
            continue

        factfetching(url)

        continuechoice = input("Do you want to continue?").strip().lower()

        if continuechoice != "yes":

            print("Goodbye!")

            break

if __name__ == "__main__":
    main()



    

