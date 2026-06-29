import arc_agi

def main():
    arcade = arc_agi.Arcade()
    env = arcade.make("ls20")
    env.reset()
    env._game.set_level(5)
    
    game = env._game
    print("Goal 0 target requirements:")
    print(f"  Shape: {game.ldxlnycps[0]}")
    print(f"  Color: {game.yjdexjsoa[0]}")
    print(f"  Rotation: {game.ehwheiwsk[0]}")
    
    print("\nGoal 1 target requirements:")
    print(f"  Shape: {game.ldxlnycps[1]}")
    print(f"  Color: {game.yjdexjsoa[1]}")
    print(f"  Rotation: {game.ehwheiwsk[1]}")

if __name__ == "__main__":
    main()
