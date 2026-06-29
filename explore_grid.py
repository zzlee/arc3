import arc_agi
import numpy as np

arcade = arc_agi.Arcade()
env = arcade.make("ls20")
obs = env.reset()

def find_player(grid):
    # The player is a 5x5 block: 2 rows of color 12, 3 rows of color 9
    for r in range(60):
        for c in range(60):
            sub = grid[r:r+5, c:c+5]
            if (sub[0:2, :] == 12).all() and (sub[2:5, :] == 9).all():
                return (c, r)
    return None

grid = obs.frame[0]
pos = find_player(grid)
print(f"Initial Player Position (col, row): {pos}")

# Let's take a step to the left (Action 3) and see what changes
print("\nTaking 1 step Left (ACTION3)...")
obs = env.step(env.action_space[2]) # ACTION3
grid_after = obs.frame[0]
pos_after = find_player(grid_after)
print(f"New Player Position (col, row): {pos_after}")

# Compare grids to see what moved or changed
changed = np.where(grid != grid_after)
print(f"Number of changed pixels: {len(changed[0])}")
unique_changes = set()
for r, c in zip(changed[0], changed[1]):
    unique_changes.add((grid[r, c], grid_after[r, c]))
print(f"Color transitions (old_color -> new_color): {unique_changes}")
