import arc_agi

arcade = arc_agi.Arcade()
env = arcade.make("ls20")
obs = env.reset()

print("type(obs):", type(obs))
print("dir(obs):", dir(obs))
for attr in dir(obs):
    if not attr.startswith('_'):
        try:
            print(f"  {attr}: {type(getattr(obs, attr))}")
        except Exception as e:
            print(f"  {attr}: error {e}")
