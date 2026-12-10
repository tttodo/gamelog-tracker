def sort_by_genre(games):
    genre_input = input("Enter genre: ").lower()
    matching_games = []

    for game in games:
        if game.genre.lower() == genre_input:
            matching_games.append(game)

    if len(matching_games) == 0:
        print("No game found.")

    return matching_games


def sort_by_rating(games):
    sorted_games = []
    for game in games:
        sorted_games.append(game)

    for i in range(len(sorted_games)):
        for j in range(len(sorted_games) - 1):
            if sorted_games[j].rating < sorted_games[j + 1].rating:
                temp = sorted_games[j]
                sorted_games[j] = sorted_games[j + 1]
                sorted_games[j + 1] = temp

    return sorted_games


def filter_by_status(games):
    choice = input("Show Played or Not Played games? (played/not played): ").lower()

    while choice != "played" and choice != "not played":
        choice = input("Please type played or not played: ").lower()

    filtered = []
    for game in games:
        if game.status.lower() == choice:
            filtered.append(game)

    if len(filtered) == 0:
        print("No game found.")

    return filtered