import dotenv
dotenv.load_dotenv()

import arc_agi
import copy
import time
import heapq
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

def get_heuristic(game, player_pos):
    # Find all unlocked goals
    unlocked_goals = [game.plrpelhym[i] for i, unlocked in enumerate(game.lvrnuajbl) if not unlocked]
    if not unlocked_goals:
        return 0
        
    # Find the nearest goal index
    nearest_goal_idx = min(range(len(game.plrpelhym)), key=lambda i: abs(player_pos[0] - game.plrpelhym[i].x) + abs(player_pos[1] - game.plrpelhym[i].y))
    goal = game.plrpelhym[nearest_goal_idx]
    
    # Distance to goal
    g_dist = abs(player_pos[0] - goal.x) + abs(player_pos[1] - goal.y)
    
    # Mismatch penalty
    mismatch_dist = 0
    
    # Shape mismatch
    if game.fwckfzsyc != game.ldxlnycps[nearest_goal_idx]:
        shapes = game.current_level.get_sprites_by_tag("ttfwljgohq")
        if shapes:
            mismatch_dist += min(abs(player_pos[0] - s.x) + abs(player_pos[1] - s.y) for s in shapes)
            
    # Color mismatch
    if game.hiaauhahz != game.yjdexjsoa[nearest_goal_idx]:
        colors = game.current_level.get_sprites_by_tag("soyhouuebz")
        if colors:
            mismatch_dist += min(abs(player_pos[0] - c.x) + abs(player_pos[1] - c.y) for c in colors)
            
    # Rotation mismatch
    if game.cklxociuu != game.ehwheiwsk[nearest_goal_idx]:
        rotations = game.current_level.get_sprites_by_tag("rhsxkxzdjz")
        if rotations:
            mismatch_dist += min(abs(player_pos[0] - r.x) + abs(player_pos[1] - r.y) for r in rotations)
            
    return g_dist + mismatch_dist

def solve_second_goal(game_obj):
    start_key = get_state_key(game_obj)
    
    print(f"Solving Second Goal of Level 6 with fast state-saving A*...")
    print(f"  Start State: {start_key}")
    
    start_state_data = save_game_state(game_obj)
    
    # Heap elements: (f_score, unique_id, saved_state, path)
    unique_id = 0
    start_h = get_heuristic(game_obj, start_key[0])
    heap = [(start_h, unique_id, start_state_data, [])]
    
    visited = {}
    config = start_key[:-2] + (start_key[-1],)
    visited[config] = start_key[-2]
    
    nodes_visited = 0
    start_time = time.time()
    
    while heap:
        f_score, _, curr_state_data, path = heapq.heappop(heap)
        nodes_visited += 1
        
        if nodes_visited % 1000 == 0:
            elapsed = time.time() - start_time
            print(f"  Visited {nodes_visited} nodes... Heap size: {len(heap)}, Speed: {nodes_visited/elapsed:.1f} nodes/sec")
            
        for act in [1, 2, 3, 4]:
            restore_game_state(game_obj, curr_state_data)
            action_input = ActionInput(id=act, data={})
            game_obj.perform_action(action_input, raw=True)
            
            # Prune if player died (lost a life) or game is lost
            if game_obj.aqygnziho < curr_state_data['aqygnziho'] or game_obj._state.name == "LOST":
                continue
                
            # Check if completed Goal 0
            if all(game_obj.lvrnuajbl) or game_obj._current_level_index > 5:
                elapsed = time.time() - start_time
                print(f"  Second goal completed in {len(path)+1} steps! Visited {nodes_visited} nodes in {elapsed:.2f} seconds.")
                restore_game_state(game_obj, start_state_data)
                return path + [act]
                
            key = get_state_key(game_obj)
            cfg = key[:-2] + (key[-1],)
            steps_rem = key[-2]
            
            if cfg in visited and visited[cfg] >= steps_rem:
                continue
                
            visited[cfg] = steps_rem
            next_state_data = save_game_state(game_obj)
            
            # A* scores
            g_score = len(path) + 1
            h_score = get_heuristic(game_obj, key[0])
            next_f = g_score + h_score
            
            unique_id += 1
            heapq.heappush(heap, (next_f, unique_id, next_state_data, path + [act]))
            
    restore_game_state(game_obj, start_state_data)
    print(f"  No path to second goal found! Visited {nodes_visited} nodes.")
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
    
    print("Fast-forwarding to booster state...")
    for act in path_to_first + path_to_booster:
        action_input = ActionInput(id=act, data={})
        env._game.perform_action(action_input, raw=True)
        
    path_to_second = solve_second_goal(env._game)
    
    if path_to_second:
        action_names = {1: "UP", 2: "DOWN", 3: "LEFT", 4: "RIGHT"}
        print("\n=== Shortest Path from Booster to Second Goal Completion ===")
        print(f"Length: {len(path_to_second)} actions")
        print("Steps:")
        for idx, act in enumerate(path_to_second):
            print(f"  Step {idx+1:02d}: {action_names[act]}")
    else:
        print("Failed to find path.")

if __name__ == "__main__":
    main()
