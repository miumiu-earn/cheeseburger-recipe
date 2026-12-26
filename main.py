recipe = "Toast sesame bun; sear salted beef patty, melt American cheese, stack pickles, onion, ketchup, mustard, lettuce, tomato; wrap warm, serve hot."
assert 1 <= len(recipe) <= 160, len(recipe)
import os
os.makedirs("output", exist_ok=True)
with open("output/entry.txt", "w", encoding="utf-8") as f:
    f.write(recipe + "\n")
print(len(recipe), recipe)
