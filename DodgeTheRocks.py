# --------------------------------------------------------------
# DODGE THE ROCKS
# A simple text game to practice while loops, conditionals, and variables.
# You’ll move your character left or right to dodge falling rocks.
# --------------------------------------------------------------

import random
import time

# --------------------------------------------------------------
# 1️⃣ GAME INTRO
# --------------------------------------------------------------
print("🌑 Welcome to DODGE THE ROCKS!")
print("Avoid the falling rocks as long as you can!")
print("Use 'L' to move left, 'R' to move right, and 'Q' to quit.\n")

# --------------------------------------------------------------
# 2️⃣ SETUP GAME VARIABLES
# --------------------------------------------------------------

player_position = 3
score = 0
speed = 1.0
streak = 0
# TODO 1: Create a variable named score and set it to 0.
# TODO 2: Create a variable named speed and set it to 1.0.
# TODO 3: Create a variable named streak and set it to 0.
# TODO 4: Create a variable named game_running and set it to True.



game_running = True

# --------------------------------------------------------------
# 3️⃣ MAIN GAME LOOP
# --------------------------------------------------------------
while True:

    # TODO 5: Create a variable rock_position = random.randint(1, 5)
    # TODO 6: Print out which lane the rock is falling in.
    # TODO 7: Print the player’s current lane and score.
    rock_position = random.randint(1, 5)
    print(f"Rock is falling in lane:, {rock_position}")
    print(f"Player position:, {player_position}")
    print(f"Score:, {score}")

    move = input("Move (L/R/Q): ").strip().upper()

    # TODO 8: If move == "Q", print "You quit the game!" and break the loop.
    if move == "Q":
      print("You quit the game!")
      break
    # ----------------------------------------------------------
    # 5️⃣ MOVEMENT LOGIC
    # ----------------------------------------------------------
    # TODO 9: If move == "L" and player_position > 1: subtract 1
    #         elif move == "R" and player_position < 5: add 1
    #         else: print("You stayed in the same lane.")
    # TODO 10: Print the player’s new lane.
if move == "L": print("player_position =- 1")
elif move == "R": ("player_position += 1")
else: print("You stayed in the same lane.")
print(f"player_position, {player_position}")

    # ----------------------------------------------------------
    # 6️⃣ COLLISION DETECTION
    # ----------------------------------------------------------
    # TODO 11: If player_position == rock_position, print hit and break.
    # TODO 12: Else, print "✅ You dodged the rock!" and add to score/streak.
if player_position == rock_position:
  print("hit")

else:
 print("✅ You dodged the rock!")
print("score += 1")
    # ----------------------------------------------------------
    # 7️⃣ SPEED INCREASE (DIFFICULTY)
    # ----------------------------------------------------------
    # TODO 13: Every 5 points, reduce speed by 0.1 (but not below 0.2).
    #          Print "⚡ The rocks are falling faster!"
print("speed += 1")

    # ----------------------------------------------------------
    # 8️⃣ BONUS SYSTEM
    # ----------------------------------------------------------
    # TODO 14: If streak == 3, print "🔥 DODGE STREAK!" +2 points, reset streak.
if streak == 3:
    print(streak)
    print("🔥 DODGE STREAK!")


    # ----------------------------------------------------------
    # 9️⃣ VISUALIZATION (OPTIONAL)
    # ----------------------------------------------------------
    # TODO 15: Print a simple lane map using f-strings:
    #          Example:
    #          print(f"[1][2][3][4][5]")
    #          print(f"Rock in {rock_position} | Player in {player_position}")

    # ----------------------------------------------------------
    # 🔟 DELAY BETWEEN ROUNDS
    # ----------------------------------------------------------
    # TODO 16: Pause using time.sleep(speed)
    time.sleep(speed)
# --------------------------------------------------------------
# 11️⃣ GAME OVER MESSAGE
# --------------------------------------------------------------
# TODO 17: Print the final score and a thank-you message.