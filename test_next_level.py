import arc_agi

arcade = arc_agi.Arcade()
env = arcade.make("ls20")
obs = env.reset()

print("Initial level index:", env._game._current_level_index)

try:
    for i in range(5):
        env._game.next_level()
    print("New level index:", env._game._current_level_index)
    print("Player position:", env._game.gudziatsk.x, env._game.gudziatsk.y)
except Exception as e:
    print("Error:", e)
