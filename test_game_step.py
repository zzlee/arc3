import arc_agi
import copy
from arcengine import GameAction, ActionInput

arcade = arc_agi.Arcade()
env = arcade.make("ls20")
env.reset()

game = env._game
game_copy = copy.deepcopy(game)

# Create an ActionInput
action_input = ActionInput(id=GameAction.ACTION3.value, data={})
game_copy._action = action_input

print(f"Original player pos: ({game.gudziatsk.x}, {game.gudziatsk.y})")
print("Stepping copied game...")
game_copy.step()
print(f"Original player pos: ({game.gudziatsk.x}, {game.gudziatsk.y})")
print(f"Copied player pos: ({game_copy.gudziatsk.x}, {game_copy.gudziatsk.y})")
