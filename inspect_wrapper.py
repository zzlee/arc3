import arc_agi

arcade = arc_agi.Arcade()
env = arcade.make("ls20")

print("All attributes of LocalEnvironmentWrapper:")
for attr in dir(env):
    try:
        val = getattr(env, attr)
        print(f"  {attr}: {type(val)}")
    except Exception as e:
        print(f"  {attr}: error {e}")
