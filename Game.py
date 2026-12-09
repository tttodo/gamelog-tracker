
# Game Class
class Game:
    def __init__(self, name, rating, genre, platform, playtime, status, description):
        self.name = name
        self.rating = rating
        self.genre = genre
        self.platform = platform
        self.playtime = playtime
        self.status = "Played" if status else "Not Played"
        self.description = description


# 4 Premade games with descriptions
premade_games = [
    Game("Minecraft", 4.5, "Sandbox", "PC", 200, True,
         "Minecraft is a game made up of blocks, creatures, and community. You can survive the night or build a work of art - the choice is all yours."),

    Game("Fortnite", 4.0, "Battle Royale", "PC", 150, True,
         "Fortnite is a battle royale game where players fight to be the last one standing. It features building mechanics and a vibrant community."),

    Game("Pokemon Emerald", 4.8, "RPG", "Game Boy Advance", 100, True,
         "Pokemon Emerald takes Trainers back to the land of Hoenn for an expanded adventure against Team Magma and Team Aqua!"),

    Game("Star Wars Battlefront II", 4.2, "Shooter", "PlayStation 4", 80, True,
         "A Star Wars multiplayer universe where players fight as iconic heroes, troopers, and vehicles across the galaxy.")
]
