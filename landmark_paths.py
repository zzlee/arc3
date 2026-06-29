import dotenv
dotenv.load_dotenv()

import arc_agi
import copy
from collections import deque
from arcengine import ActionInput

def get_state_key(game):
    player_pos = (game.gudziatsk.x, game.gudziatsk.y)
    return player_pos

def find_shortest_path(game_init, start_pos, end_pos):
    # Set player to start_pos on a clean copy
    game = copy.deepcopy(game_init)
    game.gudziatsk.set_position(start_pos[0], start_pos[1])
    
    # Simple BFS
    queue = deque([(game, [])])
    visited = {start_pos}
    
    while queue:
        curr_game, path = queue.popleft()
        curr_pos = (curr_game.gudziatsk.x, curr_game.gudziatsk.y)
        
        if curr_pos == end_pos:
            return path
            
        for act in [1, 2, 3, 4]:
            next_game = copy.deepcopy(curr_game)
            action_input = ActionInput(id=act, data={})
            next_game.perform_action(action_input, raw=True)
            
            # Prune if player died
            if next_game.aqygnziho < curr_game.aqygnziho:
                continue
                
            next_pos = (next_game.gudziatsk.x, next_game.gudziatsk.y)
            if next_pos in visited:
                continue
                
            visited.add(next_pos)
            queue.append((next_game, path + [act]))
            
    return None

def main():
    arcade = arc_agi.Arcade()
    env = arcade.make("ls20")
    env.reset()
    env._game.set_level(5)
    
    landmarks = {
        "Start": (24, 50),
        "Goal 0": (14, 5),
        "Goal 1": (54, 35),
        "Booster A": (10, 6),
        "Booster B": (10, 46),
        "Booster C": (40, 6),
        "Mod C (Color)": (34, 40),
        "Mod S (Shape)": (14, 10),
        "Mod R (Rotation)": (24, 30),
    }
    
    action_names = {1: "UP", 2: "DOWN", 3: "LEFT", 4: "RIGHT"}
    
    print("Calculating shortest paths between landmarks on Level 6...")
    
    # We will print the results as a clean list of paths
    for name_a, pos_a in sorted(landmarks.items()):
        for name_b, pos_b in sorted(landmarks.items()):
            if name_a == name_b:
                continue
            path = find_shortest_path(env._game, pos_a, pos_b)
            if path:
                steps_str = " -> ".join(action_names[a] for a in path)
                print(f"{name_a} to {name_b}: {len(path)} steps ({steps_str})")
            else:
                print(f"{name_a} to {name_b}: UNREACHABLE")

if __name__ == "__main__":
    main()
