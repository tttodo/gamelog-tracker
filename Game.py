class Game:
    def __init__(self, name, rating, genre, platform, playtime, status, description):
        self.name = name #Name of the game
        self.rating = rating #out of 5 stars
        self.genre = genre
        self.platform = platform #e.g., PlayStation 5, Xbox Series X, PC
        self.playtime = playtime #In hours
        self.status = "Played" if status else "Not Played" #Played (Yes or No)
        self.description = description #Have 4 premade descriptions of games, and let user choose if they want to add or view them.

#4 Premade games with descriptions
Game = [
    Minecraft = Game("Minecraft", 4.5, "Sandbox", "PC", 200, True, "Minecraft is a game made up of blocks, creatures, and community. You can survive the night or build a work of art – the choice is all yours."),
    Fortnite = Game("Fortnite", 4.0, "Battle Royale", "PC", 150, True, "Fortnite is a battle royale game where players fight to be the last one standing. It features building mechanics and a vibrant community."),
    Pokemon Emerald = Game("Pokemon Emerald", 4.8, "RPG", "Game Boy Advance", 100, True, "Pokémon Emerald Version takes Trainers back to the land of Hoenn for an expanded adventure, this time against both Team Magma and Team Aqua!"),
    StarWars Battlefront II = Game("Star Wars Battlefront II", 4.2, "Shooter", "PlayStation 4", 80, True, "A Star Wars multiplayer universe unmatched in variety and breadth where up to 40 players fight as iconic heroes, authentic-to-era troopers and in a massive array of vehicles on land and in the air as battle rages through the galaxy."),
]