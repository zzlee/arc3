import arc_agi

arcade = arc_agi.Arcade()
env = arcade.make("ls20")
obs = env.reset()

print("Initial level index:", env._game._current_level_index)

# Manually transition to Level 6 (index 5)
env._game._current_level_index = 5
env._game.on_set_level()

print("New level index:", env._game._current_level_index)
print("Player position:", env._game.gudziatsk.x, env._game.gudziatsk.y)
print("Number of goals:", len(env._game.lvrnuajbl))
