import arc_agi

arcade = arc_agi.Arcade()
env = arcade.make("ls20")
obs = env.reset()

path = [3, 3, 3, 1, 1, 1, 1, 4, 4, 4, 1, 1, 1]
for idx, act in enumerate(path):
    obs = env.step(env.action_space[act - 1])
    print(f"Step {idx+1}: completed={obs.levels_completed}")

# Let's print the player position from the frame now
from test_visual_parser import find_player
print(f"Player pos right after step 13: {find_player(obs.frame[0])}")

# Let's take one more step (e.g. UP) on the new level
obs = env.step(env.action_space[0])
print(f"Player pos after one more step: {find_player(obs.frame[0])}")
print(f"completed={obs.levels_completed}")
