import arc_agi
import copy

arcade = arc_agi.Arcade()
env = arcade.make("ls20")
env.reset()

try:
    env_copy = copy.deepcopy(env)
    print("deepcopy successful!")
except Exception as e:
    print(f"deepcopy failed: {e}")
