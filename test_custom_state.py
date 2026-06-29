import arc_agi
from arcengine import GameAction, ActionInput

def save_game_state(game):
    # Save base variables
    player_pos = (game.gudziatsk.x, game.gudziatsk.y)
    key_status = (game.fwckfzsyc, game.hiaauhahz, game.cklxociuu)
    step_counter = game._step_counter_ui.current_steps
    lives = game.aqygnziho
    goals_unlocked = list(game.lvrnuajbl)
    level_idx = game._current_level_index
    state_enum = game._state
    
    # Save lists of sprites
    sprites_list = list(game.current_level._sprites)
    sprite_props = {}
    for s in sprites_list:
        sprite_props[s] = (s.x, s.y, s.is_visible, s.rotation, s.pixels.copy() if hasattr(s, 'pixels') else None)
        
    # Save modifier states
    modifier_states = []
    for mod in game.wsoslqeku:
        modifier_states.append((mod._sprite.x, mod._sprite.y, mod._dir, mod._undo_x, mod._undo_y, mod._undo_dir))
        
    # Cached lists
    ofoahudlo = list(game.ofoahudlo)
    byotxmvkt = list(game.byotxmvkt)
    alsxlhizr = list(game.alsxlhizr)
    
    akoadfsur = game.akoadfsur
    ebfuxzbvn = game.ebfuxzbvn
    
    return {
        'player_pos': player_pos,
        'key_status': key_status,
        'step_counter': step_counter,
        'lives': lives,
        'goals_unlocked': goals_unlocked,
        'level_idx': level_idx,
        'state_enum': state_enum,
        'sprites_list': sprites_list,
        'sprite_props': sprite_props,
        'modifier_states': modifier_states,
        'ofoahudlo': ofoahudlo,
        'byotxmvkt': byotxmvkt,
        'alsxlhizr': alsxlhizr,
        'akoadfsur': akoadfsur,
        'ebfuxzbvn': ebfuxzbvn
    }

def restore_game_state(game, state):
    game._current_level_index = state['level_idx']
    game._state = state['state_enum']
    
    # Restore player pos and key
    game.gudziatsk.set_position(state['player_pos'][0], state['player_pos'][1])
    game.fwckfzsyc, game.hiaauhahz, game.cklxociuu = state['key_status']
    
    # Re-apply carried key updates
    game.htkmubhry.pixels = game.ijessuuig[game.fwckfzsyc].pixels.copy()
    game.htkmubhry.color_remap(0, game.tnkekoeuk[game.hiaauhahz])
    game.htkmubhry.set_rotation(game.dhksvilbb[game.cklxociuu])
    
    # Restore steps and lives
    game._step_counter_ui.current_steps = state['step_counter']
    game.aqygnziho = state['lives']
    game.lvrnuajbl = list(state['goals_unlocked'])
    
    # Restore level sprites list structure
    game.current_level._sprites = list(state['sprites_list'])
    
    # Restore sprite properties
    for s, props in state['sprite_props'].items():
        s.set_position(props[0], props[1])
        s.set_visible(props[2])
        s.set_rotation(props[3])
        if props[4] is not None:
            s.pixels = props[4].copy()
            
    # Restore moving modifiers
    for mod, mod_state in zip(game.wsoslqeku, state['modifier_states']):
        mod._sprite.set_position(mod_state[0], mod_state[1])
        mod._dir = mod_state[2]
        mod._undo_x = mod_state[3]
        mod._undo_y = mod_state[4]
        mod._undo_dir = mod_state[5]
        
    game.ofoahudlo = list(state['ofoahudlo'])
    game.byotxmvkt = list(state['byotxmvkt'])
    game.alsxlhizr = list(state['alsxlhizr'])
    
    game.akoadfsur = state['akoadfsur']
    game.ebfuxzbvn = state['ebfuxzbvn']

# Test it
arcade = arc_agi.Arcade()
env = arcade.make("ls20")
env.reset()

game = env._game
print(f"Start pos: ({game.gudziatsk.x}, {game.gudziatsk.y})")
state = save_game_state(game)

# Step left
action_input = ActionInput(id=GameAction.ACTION3.value, data={})
game.perform_action(action_input, raw=True)
print(f"After step pos: ({game.gudziatsk.x}, {game.gudziatsk.y})")

# Restore
restore_game_state(game, state)
print(f"After restore pos: ({game.gudziatsk.x}, {game.gudziatsk.y})")
