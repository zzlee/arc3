import arc_agi
import numpy as np

def main():
    arcade = arc_agi.Arcade()
    env = arcade.make("ls20")
    env.reset()
    
    # Transition to Level 6 (index 5)
    env._game.set_level(5)
    
    grid = env._game.camera.render(env._game.current_level.get_sprites())
    
    # Plain text ASCII character mapping
    char_mapping = {
        0: " ",   # Black
        1: "B",   # Blue
        2: "R",   # Red
        3: ".",   # Background (Green)
        4: "#",   # Walls (Yellow)
        5: "G",   # Grey (Goals/Key outline)
        6: "M",   # Magenta
        7: "O",   # Orange
        8: "T",   # Teal
        9: "X",   # Maroon
        10: "L",  # Light Blue
        11: "E",  # Light Green / Booster
        12: "P",  # White / Player top
        14: "C",  # Pink / Color modifier
    }
    
    output = []
    for r in range(grid.shape[0]):
        row_str = ""
        for c in range(grid.shape[1]):
            val = int(grid[r, c])
            char = char_mapping.get(val, "?")
            row_str += char + " " # space separated for aspect ratio
        output.append(row_str)
        
    print("\n".join(output))

if __name__ == "__main__":
    main()
