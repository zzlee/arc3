import arc_agi

arcade = arc_agi.Arcade()
env = arcade.make("ls20")
env.reset()

game = env._game
for k, v in game.__dict__.items():
    print(f"{k}: {type(v)}")

# Let's inspect properties or class attributes
print("\nClass attributes:")
for k in dir(game.__class__):
    val = getattr(game.__class__, k)
    if isinstance(val, property):
        print(f"Property {k}")
