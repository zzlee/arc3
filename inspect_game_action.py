from arcengine import GameAction

print("GameAction members:")
for member in GameAction:
    print(f"  {member.name}: {member.value} (type: {type(member.value)})")
