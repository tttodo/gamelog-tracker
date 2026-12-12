GameLog Tracker - Test Log

Tested on: Python 3 (macOS Terminal)
Entry File: python3 Start.py

--------------------------------------------------
Part 1: Normal / Valid Input Tests
--------------------------------------------------

Test 1: View All Games (Menu Option 1)
Input: 1
Expected Result: Displays all 4 starter games (Minecraft, Fortnite, Pokemon Emerald, Star Wars Battlefront II) with their rating, genre, platform, playtime, status, and description.
Actual Result: All 4 starter games printed cleanly under GAMES RETURNED.
Status: PASS

Test 2: View Game Details (Menu Option 2)
Input: 2 -> 1
Expected Result: Displays the full details for Game #1 (Minecraft).
Actual Result: Displayed Minecraft (4.5 / 5, Sandbox, PC, 200 hours, Played, full description).
Status: PASS

Test 3: Add a New Game (Menu Option 3)
Input: 3 -> Name: "Valoranat", Rating: "5", Genre: "Shooter", Platform: "PC", Playtime: "1000", Played: "yes", Description: "A first-person shooter game to fight over bombsites to secure the round with guns and abilities of different agents."
Expected Result: Adds the new game to the library as Game #5 and confirms with a success message.
Actual Result: Printed "Game added successfully!" and Option 1 displayed Valoranat as Game #5.
Status: PASS

Test 4: Edit an Existing Game (Menu Option 4)
Input: 4 -> 5 -> Name: "Valorant", Rating: "5", Genre: "Shooter", Platform: "PC", Playtime: "2000", Status: "yes", Description: "A first-person shooter game to fight over bombsites to secure the round with guns and abilities of different agents."
Expected Result: Updates Game #5 name from "Valoranat" to "Valorant" and playtime from 1000.0 to 2000.0 hours.
Actual Result: Printed "Game updated successfully!" and Option 5 confirmed the updated name and playtime.
Status: PASS

Test 5: Delete a Game - Confirmed (Menu Option 5)
Input: 5 -> 5 -> "yes"
Expected Result: Deletes Game #5 (Valorant) after confirmation.
Actual Result: Printed "Game deleted successfully!" and returned the library to the original 4 games.
Status: PASS

Test 6: Sort by Genre - Match Found (Menu Option 6)
Input: 6 -> "Sandbox"
Expected Result: Filters and displays only games matching the "Sandbox" genre.
Actual Result: Displayed only Game #1 (Minecraft).
Status: PASS

Test 7: Sort by Rating (Menu Option 7)
Input: 7
Expected Result: Displays all games ordered from highest rating to lowest (4.8, 4.5, 4.2, 4.0).
Actual Result: Displayed Pokemon Emerald (4.8), Minecraft (4.5), Star Wars Battlefront II (4.2), and Fortnite (4.0).
Status: PASS

Test 8: Filter by Status - Valid Input (Menu Option 8)
Input: 8 -> "played"
Expected Result: Displays all games with status "Played".
Actual Result: Displayed all 4 games with status "Played".
Status: PASS

Test 9: Exit Program (Menu Option 9)
Input: 9
Expected Result: Prints exit message and closes the program cleanly.
Actual Result: Printed "Exiting Game Library." and terminated without errors.
Status: PASS

--------------------------------------------------
Part 2: Edge Cases & Invalid Input Tests
--------------------------------------------------

Test 10: Negative Number at Main Menu
Input: -1
Expected Result: Rejects negative menu option and re-prompts without crashing.
Actual Result: Printed "Invalid choice. Please try again." and reloaded the main menu.
Status: PASS

Test 11: Non-Numeric String at Main Menu
Input: "this option should not work because this is a string"
Expected Result: Rejects text input at the main menu and re-prompts cleanly.
Actual Result: Printed "Invalid choice. Please try again." and reloaded the main menu.
Status: PASS

Test 12: Out-of-Range Game Number in View Details (Menu Option 2)
Input: 2 -> 10
Expected Result: Rejects game number 10 when only 4 games exist and returns to the menu.
Actual Result: Printed "Invalid game number." and returned to the main menu.
Status: PASS

Test 13: Cancel Game Deletion (Menu Option 5)
Input: 5 -> 4 -> "no"
Expected Result: Cancels deletion when user enters "no" and keeps Star Wars Battlefront II in the list.
Actual Result: Printed "Deletion cancelled." and kept all 4 games in the library.
Status: PASS

Test 14: Sort by Genre - No Match Found (Menu Option 6)
Input: 6 -> "racing"
Expected Result: Handles a genre with zero matches cleanly without crashing.
Actual Result: Printed "No game found." followed by "Your library is empty." and returned to the menu.
Status: PASS

Test 15: Filter by Status - Repeated Invalid Inputs (Menu Option 8)
Input: 8 -> "maybe", "maybe", "maybe", "yes", then "played"
Expected Result: Re-prompts repeatedly until "played" or "not played" is entered, then filters correctly.
Actual Result: Printed "Please type played or not played:" on each invalid input and displayed all 4 Played games once "played" was entered.
Status: PASS

Test 16: Delete First Item & Verify Index Re-ordering (Menu Option 5 & Option 1)
Input: 5 -> 1 -> "yes", followed by Option 1
Expected Result: Removes Game #1 (Minecraft) and shifts remaining games up to Game #1-#3.
Actual Result: Printed "Game deleted successfully!" and Option 1 displayed Fortnite, Pokemon Emerald, and Star Wars Battlefront II numbered 1 through 3.
Status: PASS