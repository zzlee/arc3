import arc_agi
import copy
from arcengine import GameAction, ActionInput

arcade = arc_agi.Arcade()
env = arcade.make("ls20")
env.reset()

game = env._game
game_copy = copy.deepcopy(game)

# Create ActionInput
action_input = ActionInput(id=GameAction.ACTION3.value, data={})

print(f"Original player pos: ({game.gudziatsk.x}, {game.gudziatsk.y})")
print("Calling perform_action on copied game...")
res = game_copy.perform_action(action_input, raw=True)
print("Return type:", type(res))
print(f"Original player pos: ({game.gudziatsk.x}, {game.gudziatsk.y})")
print(f"Copied player pos: ({game_copy.gudziatsk.x}, {game_copy.gudziatsk.y})")
