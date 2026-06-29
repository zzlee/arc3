import arc_agi
import copy
from arcengine import GameAction

arcade = arc_agi.Arcade()
env = arcade.make("ls20")
env.reset()

env_copy = copy.deepcopy(env)

# Perform action on copy
p1 = env_copy._game.gudziatsk
print(f"Original player pos: ({p1.x}, {p1.y})")

print("Stepping on copy...")
env_copy.step(GameAction.ACTION3)
p2 = env_copy._game.gudziatsk
p1 = env._game.gudziatsk
print(f"Original player pos after copy stepped: ({p1.x}, {p1.y})")
print(f"Copied player pos after copy stepped: ({p2.x}, {p2.y})")
