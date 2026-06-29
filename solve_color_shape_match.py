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

def solve_color_shape(game_obj):
    start_key = get_state_key(game_obj)
    start_state_data = save_game_state(game_obj)
    
    print("Finding shortest path to match both color and shape...")
    print(f"  Start state: {start_key}")
    
    # We want next_game.hiaauhahz == 1 and next_game.fwckfzsyc == 5 (Goal 0 target color & shape)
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
            print(f"  Visited {nodes_visited} nodes... Queue size: {len(queue)}, Speed: {nodes_visited/elapsed:.1f} nodes/sec")
            
        for act in [1, 2, 3, 4]:
            restore_game_state(game_obj, curr_state_data)
            action_input = ActionInput(id=act, data={})
            game_obj.perform_action(action_input, raw=True)
            
            # Prune if player died
            if game_obj.aqygnziho < curr_state_data['aqygnziho']:
                continue
                
            # Check if both color is 1 and shape is 5
            if game_obj.hiaauhahz == 1 and game_obj.fwckfzsyc == 5:
                elapsed = time.time() - start_time
                print(f"  Color & Shape matched in {len(path)+1} steps! Visited {nodes_visited} nodes in {elapsed:.2f} seconds.")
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
    print("Failed to find path.")
    return None

def main():
    arcade = arc_agi.Arcade()
    env = arcade.make("ls20")
    env.reset()
    env._game.set_level(5)
    
    # Path to 1st goal
    path_to_first = [1, 1, 3, 4, 4, 4, 4, 1, 1, 1, 1, 2, 3, 3, 4, 4, 1, 4, 1, 4, 1, 1, 4, 2, 2]
    # Path from 1st goal to booster at (40, 6)
    path_to_booster = [1, 1, 3, 1, 1, 1, 1]
    
    for act in path_to_first + path_to_booster:
        action_input = ActionInput(id=act, data={})
        env._game.perform_action(action_input, raw=True)
        
    path = solve_color_shape(env._game)
    
    if path:
        action_names = {1: "UP", 2: "DOWN", 3: "LEFT", 4: "RIGHT"}
        print("\n=== Shortest Path to Match Color and Shape ===")
        print(f"Length: {len(path)} actions")
        print("Steps:")
        for idx, act in enumerate(path):
            print(f"  Step {idx+1:02d}: {action_names[act]}")
    else:
        print("No path found.")

if __name__ == "__main__":
    main()
