import arc_agi
import numpy as np

arcade = arc_agi.Arcade()
env = arcade.make("ls20")
obs = env.reset()

print("obs type:", type(obs))
print("obs.frame type:", type(obs.frame))
if obs.frame:
    print("obs.frame length:", len(obs.frame))
    # Let's inspect the first element of frame list
    first_elem = obs.frame[0]
    print("first element type:", type(first_elem))
    if isinstance(first_elem, list):
        print("first element shape/dimensions: inner list length:", len(first_elem))
        # check if it's 2D list
        if len(first_elem) > 0 and isinstance(first_elem[0], list):
            print("2D inner list dimensions:", len(first_elem), "x", len(first_elem[0]))
            
    # Let's print unique values in the frame if possible
    try:
        arr = np.array(obs.frame)
        print("Array shape:", arr.shape)
        print("Unique values in frame:", np.unique(arr))
    except Exception as e:
        print(f"Error converting to numpy array: {e}")
