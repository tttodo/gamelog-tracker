# Import Game class and premade games
from Game import Game, premade_games

# Import features functions
import Features


# Store all games
games = premade_games.copy()

# View all games
def view_games(game_list):
    print("\n======= GAMES RETURNED =======")

    if len(game_list) == 0:
        print("Your library is empty.")
    else:
        index = 0

        while index < len(game_list):
            game = game_list[index]

            print("\n------------------------------")
            print("Game #", index + 1)
            print("Name:", game.name)
            print("Rating:", game.rating, "/ 5")
            print("Genre:", game.genre)
            print("Platform:", game.platform)
            print("Playtime:", game.playtime, "hours")
            print("Status:", game.status)
            print("Description:", game.description)

            index = index + 1

    print("\n===== END OF RETURNED GAMES =====")

# View individual game details
def view_details():
    view_games(games)

    if len(games) == 0:
        return

    choice = input("\nEnter game number: ")

    index = 0

    while index < len(games):
        if choice == str(index + 1):
            game = games[index]

            print("\n===== GAME DETAILS =====")
            print("Name:", game.name)
            print("Rating:", game.rating, "/ 5")
            print("Genre:", game.genre)
            print("Platform:", game.platform)
            print("Playtime:", game.playtime, "hours")
            print("Status:", game.status)
            print("Description:", game.description)

            return

        index += 1

    print("Invalid game number.")

# Add a new game
def add_game():
    print("\n===== ADD GAME =====")

    name = input("Game name: ")
    rating = float(input("Rating (out of 5): "))
    genre = input("Genre: ")
    platform = input("Platform: ")
    playtime = float(input("Playtime (hours): "))

    played = input("Have you played this game? (yes/no): ")
    status = played.lower() == "yes"

    description = input("Game description: ")

    new_game = Game(name, rating, genre, platform,
                    playtime, status, description)

    games.append(new_game)

    print("\nGame added successfully!")

# Edit an existing game
def edit_game():
    view_games(games)

    if len(games) == 0:
        return

    choice = input("\nEnter game number to edit: ")

    index = 0

    while index < len(games):
        if choice == str(index + 1):
            game = games[index]

            print("\nLeave a section blank to keep its current value.")

            name = input("Name (" + game.name + "): ")
            rating = input("Rating (" + str(game.rating) + "): ")
            genre = input("Genre (" + game.genre + "): ")
            platform = input("Platform (" + game.platform + "): ")
            playtime = input("Playtime (" + str(game.playtime) + "): ")
            status = input("Status (" + game.status + ") (yes/no): ")
            description = input("Description: ")

            if name != "":
                game.name = name

            if rating != "":
                game.rating = float(rating)

            if genre != "":
                game.genre = genre

            if platform != "":
                game.platform = platform

            if playtime != "":
                game.playtime = float(playtime)

            if status.lower() == "yes":
                game.status = "Played"

            elif status.lower() == "no":
                game.status = "Not Played"

            if description != "":
                game.description = description

            print("\nGame updated successfully!")
            return

        index += 1

    print("Invalid game number.")

# Delete a game
def delete_game():
    view_games(games)

    if len(games) == 0:
        return

    choice = input("\nEnter game number to delete: ")

    index = 0

    while index < len(games):
        if choice == str(index + 1):
            print("\nGame:", games[index].name)

            confirm = input("Are you sure you want to delete it? (yes/no): ")

            if confirm.lower() == "yes":
                games.pop(index) # Remove the game from the list (.pop() method removes the item at the specified index)
                print("Game deleted successfully!")

            else:
                print("Deletion cancelled.")

            return

        index += 1

    print("Invalid game number.")

# Main Menu
while True:
    print("\n========== GAME LIBRARY ==========")
    print("1. View all games")
    print("2. View game details")
    print("3. Add a game")
    print("4. Edit a game")
    print("5. Delete a game")
    print("6. Sort by Genre")
    print("7. Sort by Rating")
    print("8. Filter by Status")
    print("9. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        view_games(games)

    elif choice == "2":
        view_details()

    elif choice == "3":
        add_game()

    elif choice == "4":
        edit_game()

    elif choice == "5":
        delete_game()

    elif choice == "9":
        print("\nExiting Game Library.")
        break

    elif choice == "6":
        sorted_list = Features.sort_by_genre(games)
        view_games(sorted_list)

    elif choice == "7":
        sorted_list = Features.sort_by_rating(games)
        view_games(sorted_list)

    elif choice == "8":
        filtered_list = Features.filter_by_status(games)
        view_games(filtered_list)
    else:
        print("\nInvalid choice. Please try again.")