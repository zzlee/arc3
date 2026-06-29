import arc_agi
from arcengine import GameAction, ActionInput

def save_game_state(game):
    # Shallow copy the dict
    state = dict(game.__dict__)
    # Copy all lists
    for k, v in state.items():
        if isinstance(v, list):
            state[k] = list(v)
            
    # Save the properties of all sprites in the current level
    sprites_list = list(game.current_level._sprites)
    sprite_props = {}
    for s in sprites_list:
        sprite_props[s] = (s.x, s.y, s.is_visible, s.rotation, s.pixels.copy() if hasattr(s, 'pixels') else None)
    state['_sprites_list'] = sprites_list
    state['_sprite_props'] = sprite_props
    
    # Save step counter UI steps
    state['_step_counter_steps'] = game._step_counter_ui.current_steps
    
    # Save moving modifiers
    modifier_states = []
    for mod in game.wsoslqeku:
        modifier_states.append((mod._sprite.x, mod._sprite.y, mod._dir, mod._undo_x, mod._undo_y, mod._undo_dir))
    state['_modifier_states'] = modifier_states
    
    return state

def restore_game_state(game, state):
    # Restore the dict
    game.__dict__.update(state)
    # Restore lists
    for k, v in state.items():
        if isinstance(v, list):
            game.__dict__[k] = list(v)
            
    # Restore carried key properties
    game.htkmubhry.pixels = game.ijessuuig[game.fwckfzsyc].pixels.copy()
    game.htkmubhry.color_remap(0, game.tnkekoeuk[game.hiaauhahz])
    game.htkmubhry.set_rotation(game.dhksvilbb[game.cklxociuu])
    
    # Restore step counter UI steps
    game._step_counter_ui.current_steps = state['_step_counter_steps']
    
    # Restore level sprites list
    game.current_level._sprites = list(state['_sprites_list'])
    
    # Restore sprite properties
    for s, props in state['_sprite_props'].items():
        s.set_position(props[0], props[1])
        s.set_visible(props[2])
        s.set_rotation(props[3])
        if props[4] is not None:
            s.pixels = props[4].copy()
            
    # Restore moving modifiers
    for mod, mod_state in zip(game.wsoslqeku, state['_modifier_states']):
        mod._sprite.set_position(mod_state[0], mod_state[1])
        mod._dir = mod_state[2]
        mod._undo_x = mod_state[3]
        mod._undo_y = mod_state[4]
        mod._undo_dir = mod_state[5]

# Test
arcade = arc_agi.Arcade()
env = arcade.make("ls20")
env.reset()

game = env._game
print(f"Start level: {game._current_level_index}")
print(f"Start pos: ({game.gudziatsk.x}, {game.gudziatsk.y})")
state = save_game_state(game)

# Trigger a transition (step)
action_input = ActionInput(id=GameAction.ACTION3.value, data={})
game.perform_action(action_input, raw=True)
print(f"After step pos: ({game.gudziatsk.x}, {game.gudziatsk.y})")

# Restore
restore_game_state(game, state)
print(f"After restore pos: ({game.gudziatsk.x}, {game.gudziatsk.y})")
print(f"After restore level: {game._current_level_index}")
