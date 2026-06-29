import arc_agi
from arcengine import GameAction

arcade = arc_agi.Arcade()
env = arcade.make("ls20")

# Reset the env
obs = env.reset()

print("Initial state:")
print(f"Level completed: {obs.levels_completed}")
print(f"Game State: {obs.state}")

# Path:
# 1. Left 3 steps
# 2. Up 3 steps (to R)
# 3. Up 1 step
# 4. Right 3 steps
# 5. Up 3 steps (to G)
actions = [
    GameAction.ACTION3, GameAction.ACTION3, GameAction.ACTION3,  # Left 3
    GameAction.ACTION1, GameAction.ACTION1, GameAction.ACTION1,  # Up 3
    GameAction.ACTION1,                                          # Up 1
    GameAction.ACTION4, GameAction.ACTION4, GameAction.ACTION4,  # Right 3
    GameAction.ACTION1, GameAction.ACTION1, GameAction.ACTION1,  # Up 3
]

for idx, act in enumerate(actions):
    print(f"\nStep {idx+1}: Executing {act}")
    obs = env.step(act)
    # Print player position
    player = env._game.gudziatsk
    col = (player.x - 4) // 5
    row = player.y // 5
    print(f"Player pos: ({col}, {row}) [x={player.x}, y={player.y}]")
    print(f"Key Rotation: {env._game.dhksvilbb[env._game.cklxociuu]}")
    print(f"Levels completed: {obs.levels_completed}")
    print(f"Game State: {obs.state}")
