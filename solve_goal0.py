import dotenv
dotenv.load_dotenv()

import arc_agi
import copy
from collections import deque
from arcengine import ActionInput

def get_state_key(game):
    player_pos = (game.gudziatsk.x, game.gudziatsk.y)
    player_key = (game.fwckfzsyc, game.hiaauhahz, game.cklxociuu)
    goals = tuple(game.lvrnuajbl)
    modifiers = tuple((mod._sprite.x, mod._sprite.y, mod._dir) for mod in game.wsoslqeku)
    boosters = tuple(sorted((s.x, s.y) for s in game.current_level.get_sprites_by_tag("npxgalaybz") if s.is_visible))
    steps = game._step_counter_ui.current_steps
    lives = game.aqygnziho
    return (player_pos, player_key, goals, modifiers, boosters, steps, lives)

def main():
    arcade = arc_agi.Arcade()
    env = arcade.make("ls20")
    env.reset()
    env._game.set_level(5)
    
    # Complete Path up to Rotation Match (Option B)
    # 1. 1st goal (25 steps)
    path_to_first = [1, 1, 3, 4, 4, 4, 4, 1, 1, 1, 1, 2, 3, 3, 4, 4, 1, 4, 1, 4, 1, 1, 4, 2, 2]
    # 2. Booster at (40, 6) (7 steps)
    path_to_booster = [1, 1, 3, 1, 1, 1, 1]
    # 3. Match Color & Shape (17 steps)
    path_to_match = [2, 1, 2, 3, 3, 3, 3, 3, 3, 2, 2, 2, 4, 4, 2, 4, 3]
    # 4. Booster B at (10, 46) (7 steps)
    path_to_booster_b = [1, 3, 3, 2, 2, 2, 2]
    # 5. Match Rotation (5 steps)
    path_to_rot = [1, 4, 4, 3, 4]
    
    full_path = path_to_first + path_to_booster + path_to_match + path_to_booster_b + path_to_rot
    
    print("Executing complete path to rotation match...")
    for idx, act in enumerate(full_path):
        action_input = ActionInput(id=act, data={})
        env._game.perform_action(action_input, raw=True)
        
    start_state = get_state_key(env._game)
    print(f"\nState after matching rotation:")
    print(f"  Player Position: {start_state[0]}")
    print(f"  Carried Key: {start_state[1]}")
    print(f"  Steps Remaining: {start_state[5]}")
    print(f"  Goal 0 Requirements: Shape={env._game.ldxlnycps[0]}, Color={env._game.yjdexjsoa[0]}, Rotation={env._game.ehwheiwsk[0]}")
    
    # BFS to Goal 0 (14, 5)
    queue = deque([(copy.deepcopy(env._game), [])])
    visited = {start_state[0]}
    
    goal_pos = (14, 5)
    found = False
    
    while queue:
        curr_game, path = queue.popleft()
        curr_pos = (curr_game.gudziatsk.x, curr_game.gudziatsk.y)
        
        # Did we complete Level 6?
        if curr_game._current_level_index > 5 or curr_game._state.name == "FINISHED" or all(curr_game.lvrnuajbl):
            print(f"\nLevel Completed! Reached Goal 0 in {len(path)} steps.")
            print(f"  Path steps from rotation match to Goal 0:")
            action_names = {1: "UP", 2: "DOWN", 3: "LEFT", 4: "RIGHT"}
            for step_idx, act in enumerate(path):
                print(f"    Step {step_idx+1:02d}: {action_names[act]}")
            print(f"  Steps Remaining: {curr_game._step_counter_ui.current_steps}")
            found = True
            break
            
        for act in [1, 2, 3, 4]:
            next_game = copy.deepcopy(curr_game)
            action_input = ActionInput(id=act, data={})
            next_game.perform_action(action_input, raw=True)
            
            if next_game.aqygnziho < curr_game.aqygnziho:
                continue
                
            next_pos = (next_game.gudziatsk.x, next_game.gudziatsk.y)
            if next_pos in visited:
                continue
                
            visited.add(next_pos)
            queue.append((next_game, path + [act]))
            
    if not found:
        print("Failed to find path to Goal 0.")

if __name__ == "__main__":
    main()
