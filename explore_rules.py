import arc_agi
import numpy as np

# Let's map action names
ACTION_NAMES = {1: "UP", 2: "DOWN", 3: "LEFT", 4: "RIGHT"}

def find_player(grid):
    # Player is a 5x5 sprite: top 2 rows are 12 (blue), bottom 3 rows are 9 (green)
    for r in range(60):
        for c in range(60):
            sub = grid[r:r+5, c:c+5]
            if (sub[0:2, :] == 12).all() and (sub[2:5, :] == 9).all():
                return (c, r)
    return None

def get_carried_key(grid):
    # The carried key is displayed at (col 3..8, row 55..60) inside a frame.
    # Let's crop this 6x6 area and print the unique colors (excluding 3, which is background).
    crop = grid[55:61, 3:9]
    unique_colors = [int(x) for x in np.unique(crop) if x != 3 and x != -1]
    return unique_colors, crop.tolist()

def main():
    arcade = arc_agi.Arcade()
    env = arcade.make("ls20")
    obs = env.reset()
    
    grid = obs.frame[0]
    pos = find_player(grid)
    key_colors, key_pixels = get_carried_key(grid)
    
    print("--- Initial State ---")
    print(f"Player Position: {pos}")
    print(f"Carried Key unique colors: {key_colors}")
    print("Carried Key pixels visual:")
    for row in key_pixels:
        print(" ".join(f"{x:2d}" if x >= 0 else "  " for x in row))
        
    # Let's execute the path to the rotation modifier R: Left 3, Up 3
    path = [3, 3, 3, 1, 1, 1]
    for step_idx, act in enumerate(path):
        print(f"\n--- Step {step_idx+1}: Move {ACTION_NAMES[act]} ---")
        obs = env.step(env.action_space[act - 1])
        grid = obs.frame[0]
        pos = find_player(grid)
        key_colors, key_pixels = get_carried_key(grid)
        print(f"Player Position: {pos}")
        print(f"Carried Key unique colors: {key_colors}")
        
    print("\n--- Examining Carried Key after landing on R ---")
    print("Carried Key pixels visual:")
    for row in key_pixels:
        print(" ".join(f"{x:2d}" if x >= 0 else "  " for x in row))

if __name__ == "__main__":
    main()
