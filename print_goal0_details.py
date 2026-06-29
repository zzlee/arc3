import dotenv
dotenv.load_dotenv()

import arc_agi
from arcengine import ActionInput

def main():
    arcade = arc_agi.Arcade()
    env = arcade.make("ls20")
    env.reset()
    env._game.set_level(5)
    
    # 1. 1st goal (25 steps)
    path_to_first = [1, 1, 3, 4, 4, 4, 4, 1, 1, 1, 1, 2, 3, 3, 4, 4, 1, 4, 1, 4, 1, 1, 4, 2, 2]
    # 2. Booster at (40, 6) (7 steps)
    path_to_booster = [1, 1, 3, 1, 1, 1, 1]
    # 3. Match Color & Shape (17 steps)
    path_to_match = [2, 1, 2, 3, 3, 3, 3, 3, 3, 2, 2, 2, 4, 4, 2, 4, 3]
    # 4. Booster A at (10, 6) (7 steps)
    path_to_booster_a = [1, 3, 3, 1, 1, 1, 1]
    # 5. Path to Goal 0 (36 steps)
    path_to_goal0 = [2, 2, 2, 2, 2, 2, 2, 4, 4, 4, 3, 3, 3, 1, 1, 1, 4, 4, 1, 2, 4, 4, 4, 4, 1, 1, 4, 4, 1, 1, 4, 2, 2, 2, 2, 2]
    
    full_path = path_to_first + path_to_booster + path_to_match + path_to_booster_a + path_to_goal0
    
    print("Tracing execution of Option A path...")
    
    # Run setup path
    for act in path_to_first + path_to_booster + path_to_match + path_to_booster_a:
        action_input = ActionInput(id=act, data={})
        env._game.perform_action(action_input, raw=True)
        
    action_names = {1: "UP", 2: "DOWN", 3: "LEFT", 4: "RIGHT"}
    
    print(f"\nCollected Booster A. Player at: ({env._game.gudziatsk.x}, {env._game.gudziatsk.y})")
    print(f"Initial Key properties: Shape={env._game.fwckfzsyc}, Color={env._game.hiaauhahz}, Rotation={env._game.cklxociuu}")
    print(f"Step counter: {env._game._step_counter_ui.current_steps}")
    
    for idx, act in enumerate(path_to_goal0):
        action_input = ActionInput(id=act, data={})
        env._game.perform_action(action_input, raw=True)
        print(f"Step {idx+1:02d} ({action_names[act]}): "
              f"Pos=({env._game.gudziatsk.x}, {env._game.gudziatsk.y}), "
              f"Key=(S={env._game.fwckfzsyc}, C={env._game.hiaauhahz}, R={env._game.cklxociuu}), "
              f"StepsLeft={env._game._step_counter_ui.current_steps}")

if __name__ == "__main__":
    main()
