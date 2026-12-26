import os

recipe = "Butter-toast sesame bun; smash-sear salted beef, steam-melt American cheese, stack pickles, onion, lettuce, tomato, ketchup, mustard; wrap, rest, serve hot."
assert 1 <= len(recipe) <= 160, len(recipe)
os.makedirs("output", exist_ok=True)
with open("output/entry.txt", "w", encoding="utf-8") as f:
    f.write(recipe + "\n")
print(len(recipe), recipe)  # verified
