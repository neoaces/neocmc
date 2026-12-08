def setup():
    """Entrypoint function to run MountainCarContinuous-v0 with human rendering."""
    import gymnasium as gym

    env = gym.make("MountainCarContinuous-v0", render_mode="human")
    print("Gymnasium loaded. Starting game loop")

    obs, _ = env.reset()
    try:
        while True:
            action = env.action_space.sample()  # Random action
            obs, reward, terminated, truncated, info = env.step(action)
            if terminated or truncated:
                obs, _ = env.reset()
    finally:
        env.close()
