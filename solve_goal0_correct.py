import dotenv
dotenv.load_dotenv()

import arc_agi
import copy
import time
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

def save_game_state(game):
    state = dict(game.__dict__)
    for k, v in state.items():
        if isinstance(v, list):
            state[k] = list(v)
            
    sprites_list = list(game.current_level._sprites)
    sprite_props = {}
    for s in sprites_list:
        sprite_props[s] = (s.x, s.y, s.is_visible, s.rotation, s.pixels.copy() if hasattr(s, 'pixels') else None)
    state['_sprites_list'] = sprites_list
    state['_sprite_props'] = sprite_props
    
    state['_step_counter_steps'] = game._step_counter_ui.current_steps
    
    modifier_states = []
    for mod in game.wsoslqeku:
        modifier_states.append((mod._sprite.x, mod._sprite.y, mod._dir, mod._undo_x, mod._undo_y, mod._undo_dir))
    state['_modifier_states'] = modifier_states
    
    return state

def restore_game_state(game, state):
    game.__dict__.update(state)
    for k, v in state.items():
        if isinstance(v, list):
            game.__dict__[k] = list(v)
            
    game.htkmubhry.pixels = game.ijessuuig[game.fwckfzsyc].pixels.copy()
    game.htkmubhry.color_remap(0, game.tnkekoeuk[game.hiaauhahz])
    game.htkmubhry.set_rotation(game.dhksvilbb[game.cklxociuu])
    
    game._step_counter_ui.current_steps = state['_step_counter_steps']
    game.current_level._sprites = list(state['_sprites_list'])
    
    for s, props in state['_sprite_props'].items():
        s.set_position(props[0], props[1])
        s.set_visible(props[2])
        s.set_rotation(props[3])
        if props[4] is not None:
            s.pixels = props[4].copy()
            
    for mod, mod_state in zip(game.wsoslqeku, state['_modifier_states']):
        mod._sprite.set_position(mod_state[0], mod_state[1])
        mod._dir = mod_state[2]
        mod._undo_x = mod_state[3]
        mod._undo_y = mod_state[4]
        mod._undo_dir = mod_state[5]

def find_correct_path_to_goal0(game_obj):
    start_key = get_state_key(game_obj)
    start_state_data = save_game_state(game_obj)
    
    # We want next_game.cklxociuu == 1, fwckfzsyc == 5, hiaauhahz == 1
    # AND we want to reach Goal 0 (which completes the level, transitioning to next level or FINISHED)
    queue = deque([(start_state_data, [])])
    visited = {}
    config = start_key[:-2] + (start_key[-1],)
    visited[config] = start_key[-2]
    
    nodes_visited = 0
    start_time = time.time()
    
    while queue:
        curr_state_data, path = queue.popleft()
        nodes_visited += 1
        
        if nodes_visited % 5000 == 0:
            elapsed = time.time() - start_time
            print(f"    Visited {nodes_visited} nodes... Queue size: {len(queue)}, Speed: {nodes_visited/elapsed:.1f} nodes/sec")
            
        for act in [1, 2, 3, 4]:
            restore_game_state(game_obj, curr_state_data)
            action_input = ActionInput(id=act, data={})
            game_obj.perform_action(action_input, raw=True)
            
            # Prune if player died
            if game_obj.aqygnziho < curr_state_data['aqygnziho']:
                continue
                
            # Check if this action unlocks Goal 0 (level completes)
            if game_obj._current_level_index > 5 or game_obj._state.name == "FINISHED" or all(game_obj.lvrnuajbl):
                elapsed = time.time() - start_time
                print(f"    Goal 0 completed in {len(path)+1} steps! Visited {nodes_visited} nodes in {elapsed:.2f} seconds.")
                restore_game_state(game_obj, start_state_data)
                return path + [act]
                
            key = get_state_key(game_obj)
            cfg = key[:-2] + (key[-1],)
            steps_rem = key[-2]
            
            if cfg in visited and visited[cfg] >= steps_rem:
                continue
                
            visited[cfg] = steps_rem
            next_state_data = save_game_state(game_obj)
            queue.append((next_state_data, path + [act]))
            
    restore_game_state(game_obj, start_state_data)
    return None

def main():
    arcade = arc_agi.Arcade()
    env = arcade.make("ls20")
    env.reset()
    env._game.set_level(5)
    
    # Path to color/shape matched state
    path_to_match = [1, 1, 3, 4, 4, 4, 4, 1, 1, 1, 1, 2, 3, 3, 4, 4, 1, 4, 1, 4, 1, 1, 4, 2, 2, 1, 1, 3, 1, 1, 1, 1, 2, 1, 2, 3, 3, 3, 3, 3, 3, 2, 2, 2, 4, 4, 2, 4, 3]
    
    print("Fast-forwarding to matched state...")
    for act in path_to_match:
        action_input = ActionInput(id=act, data={})
        env._game.perform_action(action_input, raw=True)
        
    matched_state = save_game_state(env._game)
    
    # Option A: Booster at (10, 6)
    print("\n--- Testing Option A: Booster at (10, 6) ---")
    path_to_booster_a = [1, 3, 3, 1, 1, 1, 1]
    for act in path_to_booster_a:
        action_input = ActionInput(id=act, data={})
        env._game.perform_action(action_input, raw=True)
    
    path_to_goal_a = find_correct_path_to_goal0(env._game)
    if path_to_goal_a:
        print(f"Goal 0 path length: {len(path_to_goal_a)}")
    else:
        print("No Path found for Option A")
        
    # Restore to matched state
    restore_game_state(env._game, matched_state)
    
    # Option B: Booster at (10, 46)
    print("\n--- Testing Option B: Booster at (10, 46) ---")
    path_to_booster_b = [1, 3, 3, 2, 2, 2, 2]
    for act in path_to_booster_b:
        action_input = ActionInput(id=act, data={})
        env._game.perform_action(action_input, raw=True)
        
    path_to_goal_b = find_correct_path_to_goal0(env._game)
    if path_to_goal_b:
        print(f"Goal 0 path length: {len(path_to_goal_b)}")
    else:
        print("No Path found for Option B")
        
    action_names = {1: "UP", 2: "DOWN", 3: "LEFT", 4: "RIGHT"}
    
    if path_to_goal_a and (not path_to_goal_b or len(path_to_goal_a) <= len(path_to_goal_b)):
        print("\n=== Best Choice: Option A (Booster at 10, 6) ===")
        print(f"Path to Booster: {[action_names[x] for x in path_to_booster_a]}")
        print(f"Path to Goal 0 ({len(path_to_goal_a)} steps): {[action_names[x] for x in path_to_goal_a]}")
    elif path_to_goal_b:
        print("\n=== Best Choice: Option B (Booster at 10, 46) ===")
        print(f"Path to Booster: {[action_names[x] for x in path_to_booster_b]}")
        print(f"Path to Goal 0 ({len(path_to_goal_b)} steps): {[action_names[x] for x in path_to_goal_b]}")

if __name__ == "__main__":
    main()
