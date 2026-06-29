import arc_agi
import numpy as np

def find_player(grid):
    for r in range(60):
        for c in range(60):
            sub = grid[r:r+5, c:c+5]
            if (sub[0:2, :] == 12).all() and (sub[2:5, :] == 9).all():
                return (c, r)
    return None

def find_boosters(grid):
    # Boosters are 3x3 blocks of color 11 with a hole in the middle
    boosters = []
    for r in range(62):
        for c in range(62):
            sub = grid[r:r+3, c:c+3]
            # check outer border has 11
            if sub[0,0] == 11 and sub[0,1] == 11 and sub[0,2] == 11 and \
               sub[1,0] == 11 and sub[1,2] == 11 and \
               sub[2,0] == 11 and sub[2,1] == 11 and sub[2,2] == 11:
                boosters.append((c, r))
    return boosters

def find_goals(grid):
    # Goals are 5x5 regions of color 5 (or containing color 5 border)
    # Let's find all 5x5 goal border patterns
    goals = []
    for r in range(60):
        for c in range(60):
            sub = grid[r:r+7, c:c+7]
            # Goal border is 7x7 outer border of color 5
            if (sub[0, :] == 5).all() and (sub[-1, :] == 5).all() and \
               (sub[:, 0] == 5).all() and (sub[:, -1] == 5).all():
                # Centered goal is at c+1, r+1
                goals.append((c+1, r+1))
    return goals

def main():
    arcade = arc_agi.Arcade()
    env = arcade.make("ls20")
    
    # Test Level 1
    obs = env.reset()
    grid = obs.frame[0]
    
    player_pos = find_player(grid)
    boosters = find_boosters(grid)
    goals = find_goals(grid)
    
    print("Level 1:")
    print(f"  Player: {player_pos}")
    print(f"  Boosters: {boosters}")
    print(f"  Goals: {goals}")
    
    # Move to Level 2 to test detection there
    # Level 1 solution: Left 3, Up 3, Up 1, Right 3, Up 3
    path = [3, 3, 3, 1, 1, 1, 1, 4, 4, 4, 1, 1, 1]
    for act in path:
        obs = env.step(env.action_space[act - 1])
        
    grid = obs.frame[0]
    player_pos = find_player(grid)
    boosters = find_boosters(grid)
    goals = find_goals(grid)
    
    print("\nLevel 2:")
    print(f"  Player: {player_pos}")
    print(f"  Boosters: {boosters}")
    print(f"  Goals: {goals}")

if __name__ == "__main__":
    main()
