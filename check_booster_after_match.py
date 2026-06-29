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
    
    # Path to 1st goal (25 steps)
    path_to_first = [1, 1, 3, 4, 4, 4, 4, 1, 1, 1, 1, 2, 3, 3, 4, 4, 1, 4, 1, 4, 1, 1, 4, 2, 2]
    # Path from 1st goal to booster at (40, 6) (7 steps)
    path_to_booster = [1, 1, 3, 1, 1, 1, 1]
    # Path to match Color and Shape (17 steps)
    path_to_match = [2, 1, 2, 3, 3, 3, 3, 3, 3, 2, 2, 2, 4, 4, 2, 4, 3]
    
    full_path = path_to_first + path_to_booster + path_to_match
    
    print("Executing full path to color/shape match...")
    for idx, act in enumerate(full_path):
        action_input = ActionInput(id=act, data={})
        env._game.perform_action(action_input, raw=True)
        
    state = get_state_key(env._game)
    player_pos, player_key, goals_unlocked, _, visible_boosters, steps_remaining, lives = state
    
    print(f"\nState after Color & Shape Match:")
    print(f"  Player Position: {player_pos}")
    print(f"  Carried Key: (Shape={player_key[0]}, Color={player_key[1]}, Rotation={player_key[2]})")
    print(f"  Steps Remaining: {steps_remaining}")
    print(f"  Remaining Boosters: {visible_boosters}")
    
    # Let's search for paths to remaining boosters from this state
    for booster in visible_boosters:
        print(f"\nChecking reachability for booster at {booster}...")
        queue = deque([(copy.deepcopy(env._game), [])])
        visited = set()
        visited.add((player_pos, steps_remaining))
        
        found = False
        while queue:
            curr_game, sub_path = queue.popleft()
            
            curr_boosters = tuple(sorted((s.x, s.y) for s in curr_game.current_level.get_sprites_by_tag("npxgalaybz") if s.is_visible))
            if booster not in curr_boosters:
                print(f"  SUCCESS! Reachable in {len(sub_path)} steps!")
                action_names = {1: "UP", 2: "DOWN", 3: "LEFT", 4: "RIGHT"}
                print("  Path steps to Booster:")
                for step_idx, a in enumerate(sub_path):
                    print(f"    Step {step_idx+1}: {action_names[a]}")
                found = True
                break
                
            if len(sub_path) >= steps_remaining:
                continue
                
            for act in [1, 2, 3, 4]:
                next_game = copy.deepcopy(curr_game)
                action_input = ActionInput(id=act, data={})
                next_game.perform_action(action_input, raw=True)
                
                if next_game.aqygnziho < curr_game.aqygnziho:
                    continue
                    
                next_pos = (next_game.gudziatsk.x, next_game.gudziatsk.y)
                next_steps = next_game._step_counter_ui.current_steps
                
                state_rep = (next_pos, next_steps)
                if state_rep in visited:
                    continue
                    
                visited.add(state_rep)
                queue.append((next_game, sub_path + [act]))
                
        if not found:
            print(f"  UNREACHABLE: No valid path found within {steps_remaining} steps.")

if __name__ == "__main__":
    main()
