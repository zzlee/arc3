import arc_agi
import inspect

try:
    print("Arcade list:")
    # Let's see what is inside arc_agi
    print(dir(arc_agi))
except Exception as e:
    print(f"Error importing arc_agi: {e}")

try:
    # Initialize arcade
    arcade = arc_agi.Arcade()
    print("Arcade initialized successfully.")
    
    # Try to list available games/environments if there is a method
    for attr in dir(arcade):
        if not attr.startswith('_'):
            try:
                val = getattr(arcade, attr)
                if callable(val):
                    print(f"Arcade method: {attr}{inspect.signature(val)}")
                else:
                    print(f"Arcade attribute: {attr} = {val}")
            except Exception:
                pass
except Exception as e:
    print(f"Error with Arcade: {e}")

try:
    # Let's try to load 'ls20' (or check if it's 'LS20')
    env = arcade.make("ls20")
    print("Environment 'ls20' loaded successfully.")
    print("Environment type:", type(env))
    print("Environment attributes/methods:")
    for attr in dir(env):
        if not attr.startswith('_'):
            try:
                val = getattr(env, attr)
                if callable(val):
                    print(f"  {attr}{inspect.signature(val)}")
                else:
                    print(f"  {attr} = {val}")
            except Exception:
                pass
except Exception as e:
    print(f"Error loading 'ls20': {e}")
