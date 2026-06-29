import dotenv
dotenv.load_dotenv()

import arc_agi
import copy
import time
import heapq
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
    
    # Mismatch penalty: if key doesn't match, we need to visit modifiers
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

def solve_level_astar(game_obj):
    start_key = get_state_key(game_obj)
    start_level_idx = game_obj._current_level_index
    
    print(f"Solving Level {start_level_idx + 1} with A*...")
    print(f"  Start State: {start_key}")
    
    # Heap elements: (f_score, unique_id, game_copy, path)
    # Using unique_id to avoid object comparison errors in heap
    unique_id = 0
    start_h = get_heuristic(game_obj, start_key[0])
    heap = [(start_h, unique_id, copy.deepcopy(game_obj), [])]
    
    visited = {}
    config = start_key[:-2] + (start_key[-1],)
    visited[config] = start_key[-2]
    
    nodes_visited = 0
    start_time = time.time()
    
    while heap:
        f_score, _, curr_game, path = heapq.heappop(heap)
        nodes_visited += 1
        
        if nodes_visited % 50 == 0:
            elapsed = time.time() - start_time
            print(f"  Visited {nodes_visited} nodes... Heap size: {len(heap)}, Speed: {nodes_visited/elapsed:.1f} nodes/sec")
            
        # Check if we completed the level
        if curr_game._current_level_index > start_level_idx or curr_game._state.name == "FINISHED":
            elapsed = time.time() - start_time
            print(f"  Level completed in {len(path)} steps! Visited {nodes_visited} nodes in {elapsed:.2f} seconds.")
            return path
            
        for act in [1, 2, 3, 4]:
            next_game = copy.deepcopy(curr_game)
            action_input = ActionInput(id=act, data={})
            next_game.perform_action(action_input, raw=True)
            
            # Prune if player died (lost a life) or game is lost
            if next_game.aqygnziho < curr_game.aqygnziho or next_game._state.name == "LOST":
                continue
                
            # Check if this action completes the level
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
            
            # A* scores
            g_score = len(path) + 1
            h_score = get_heuristic(next_game, key[0])
            next_f = g_score + h_score
            
            unique_id += 1
            heapq.heappush(heap, (next_f, unique_id, next_game, path + [act]))
            
    print(f"  No solution found! Visited {nodes_visited} nodes.")
    return None

def main():
    arcade = arc_agi.Arcade()
    env = arcade.make("ls20")
    
    obs = env.reset()
    
    # Let's fast-forward to Level 4 (Level completed = 3)
    # Path for level 1 (13 steps), level 2 (45 steps), level 3 (39 steps)
    level1_path = [3, 3, 3, 1, 1, 1, 1, 4, 4, 4, 1, 1, 1]
    level2_path = [3, 3, 3, 3, 3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 2]
    level3_path = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 4, 4, 4, 4, 4, 4, 4, 4]
    
    print("Fast-forwarding to Level 4...")
    for act in level1_path:
        obs = env.step(env.action_space[act - 1])
    for act in level2_path:
        obs = env.step(env.action_space[act - 1])
    for act in level3_path:
        obs = env.step(env.action_space[act - 1])
        
    print(f"Current levels completed: {obs.levels_completed}")
    
    path = solve_level_astar(env._game)
    print(f"Path: {path}")

if __name__ == "__main__":
    main()
