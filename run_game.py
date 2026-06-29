import arc_agi
import copy
import time
from collections import deque
from arcengine import GameAction, ActionInput

def get_state_key(game):
    player_pos = (game.gudziatsk.x, game.gudziatsk.y)
    player_key = (game.fwckfzsyc, game.hiaauhahz, game.cklxociuu)
    goals = tuple(game.lvrnuajbl)
    modifiers = tuple((mod._sprite.x, mod._sprite.y, mod._dir) for mod in game.wsoslqeku)
    boosters = tuple(sorted((s.x, s.y) for s in game.current_level.get_sprites_by_tag("npxgalaybz") if s.is_visible))
    steps = game._step_counter_ui.current_steps
    lives = game.aqygnziho
    return (player_pos, player_key, goals, modifiers, boosters, steps, lives)

def solve_level(game_obj):
    start_key = get_state_key(game_obj)
    start_level_idx = game_obj._current_level_index
    
    print(f"Solving Level {start_level_idx + 1}...")
    print(f"  Start State: {start_key}")
    
    # queue holds (game_copy, path)
    queue = deque([(copy.deepcopy(game_obj), [])])
    
    # visited maps config to max steps remaining
    visited = {}
    config = start_key[:-2] + (start_key[-1],)
    visited[config] = start_key[-2]
    
    nodes_visited = 0
    start_time = time.time()
    
    while queue:
        curr_game, path = queue.popleft()
        nodes_visited += 1
        
        if nodes_visited % 1000 == 0:
            elapsed = time.time() - start_time
            print(f"  Visited {nodes_visited} nodes... Queue size: {len(queue)}, Speed: {nodes_visited/elapsed:.1f} nodes/sec")
            
        for act in [1, 2, 3, 4]:
            next_game = copy.deepcopy(curr_game)
            action_input = ActionInput(id=act, data={})
            next_game.perform_action(action_input, raw=True)
            
            # Prune if player died (lost a life) or game is lost
            if next_game.aqygnziho < curr_game.aqygnziho or next_game._state.name == "LOST":
                continue
                
            if next_game._current_level_index > start_level_idx or next_game._state.name == "FINISHED":
                elapsed = time.time() - start_time
                print(f"  Level completed in {len(path)+1} steps! Visited {nodes_visited} nodes in {elapsed:.2f} seconds.")
                return path + [act]
                
            key = get_state_key(next_game)
            cfg = key[:-2] + (key[-1],)
            steps_rem = key[-2]
            
            if cfg in visited and visited[cfg] >= steps_rem:
                continue
                
            visited[cfg] = steps_rem
            queue.append((next_game, path + [act]))
            
    print(f"  No solution found! Visited {nodes_visited} nodes.")
    return None

def main():
    arcade = arc_agi.Arcade()
    env = arcade.make("ls20")
    
    obs = env.reset()
    
    while obs.state.name == "NOT_FINISHED":
        current_level = obs.levels_completed
        print(f"\n--- Starting Level {current_level + 1} / {obs.win_levels} ---")
        
        path = solve_level(env._game)
        if not path:
            print("Failed to find path. Stopping solver.")
            break
            
        print(f"Executing solution path of length {len(path)} on main environment...")
        for step_idx, act in enumerate(path):
            game_action = env.action_space[act - 1]
            obs = env.step(game_action)
            
        print(f"Level completed. levels_completed is now: {obs.levels_completed}")
        
    print("\n--- Final Game Status ---")
    print(f"State: {obs.state}")
    print(f"Levels completed: {obs.levels_completed}")
    print(f"Scorecard: {arcade.get_scorecard()}")

if __name__ == "__main__":
    main()
