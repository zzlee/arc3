import arc_agi

arcade = arc_agi.Arcade()
env = arcade.make("ls20")

# Let's inspect Level 1
level = env._game._levels[0]
print(f"Level 1 Grid Size: {level.grid_size}")

# Let's find all sprites and their (col, row) in the 12x12 grid:
# x = 5 * col + 4 => col = (x - 4) // 5
# y = 5 * row => row = y // 5

grid = [["." for _ in range(12)] for _ in range(12)]

# Let's categorize sprites
for sprite in level._sprites:
    if not sprite.is_visible and sprite.name not in ["ghizzeqtoh", "xfmluydglp"]:
        continue
    # compute grid pos
    col = (sprite.x - 4) // 5
    row = sprite.y // 5
    
    # We want to identify the type of sprite
    name = sprite.name
    tags = sprite.tags or []
    
    symbol = "?"
    if "sfqyzhzkij" in tags: # Player
        symbol = "P"
    elif "ihdgageizm" in tags: # Wall
        symbol = "#"
    elif "rjlbuycveu" in tags: # Goal
        symbol = "G"
    elif "ttfwljgohq" in tags: # Shape modifier
        symbol = "S"
    elif "soyhouuebz" in tags: # Color modifier
        symbol = "C"
    elif "rhsxkxzdjz" in tags: # Rotation modifier
        symbol = "R"
    elif "npxgalaybz" in tags: # Energy booster
        symbol = "E"
    elif "gbvqrjtaqo" in tags: # Piston
        if name.endswith("_t"): symbol = "^"
        elif name.endswith("_b"): symbol = "v"
        elif name.endswith("_l"): symbol = "<"
        elif name.endswith("_r"): symbol = ">"
    elif "wgmbtyhvbc" in tags: # Key display
        symbol = "K"
    elif "eqatonpohu" in tags: # Status display frame
        symbol = "F"
    elif "vjotnebuqo" in tags: # Outer border for goal
        symbol = "B"
    elif "xvrpzkggig" in tags: # Overlay background frame
        continue
    elif name == "kvynsvxbpi": # Target key shape
        symbol = "T"
        
    if 0 <= col < 12 and 0 <= row < 12:
        grid[row][col] = symbol
    else:
        print(f"Sprite {name} at ({sprite.x}, {sprite.y}) is outside 12x12 grid: col={col}, row={row}")

print("Grid representation:")
print("    " + " ".join(f"{c:2d}" for c in range(12)))
for r in range(12):
    print(f"{r:2d}: " + "  ".join(grid[r]))

print("\nLevel data:")
print(f"GoalColor: {level.get_data('GoalColor')}")
print(f"GoalRotation: {level.get_data('GoalRotation')}")
print(f"GoalShape (kvynsvxbpi): {level.get_data('kvynsvxbpi')}")
print(f"StartColor: {level.get_data('StartColor')}")
print(f"StartRotation: {level.get_data('StartRotation')}")
print(f"StartShape: {level.get_data('StartShape')}")
print(f"Steps: {level.get_data('StepCounter')}")
print(f"Fog: {level.get_data('Fog')}")
