import arc_agi
import numpy as np

ACTION_NAMES = {1: "UP", 2: "DOWN", 3: "LEFT", 4: "RIGHT"}

def find_player(grid):
    for r in range(60):
        for c in range(60):
            sub = grid[r:r+5, c:c+5]
            if (sub[0:2, :] == 12).all() and (sub[2:5, :] == 9).all():
                return (c, r)
    return None

def main():
    arcade = arc_agi.Arcade()
    env = arcade.make("ls20")
    obs = env.reset()
    
    # Path to solve Level 1: Left 3, Up 3, Up 1, Right 3, Up 3
    full_path = [3, 3, 3, 1, 1, 1, 1, 4, 4, 4, 1, 1, 1]
    
    for step_idx, act in enumerate(full_path):
        obs = env.step(env.action_space[act - 1])
        grid = obs.frame[0]
        pos = find_player(grid)
        print(f"Step {step_idx+1:2d} ({ACTION_NAMES[act]}): Player Pos: {pos}, Levels Completed: {obs.levels_completed}, Game State: {obs.state.name}")

if __name__ == "__main__":
    main()
