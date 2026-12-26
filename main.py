line = "Toast bun, smash-sear thin salted beef, drape melty American cheese, swipe ketchup and mustard, shower diced onion, add two tangy pickles, wrap to steam."

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
except OSError:
    pass

print(line)
