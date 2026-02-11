import gymnasium as gym
import torch
import numpy as np
from agent import DQNAgent
import time
import os

def visualize():
    model_path = "cartpole_dqn.pth"
    if not os.path.exists(model_path):
        print(f"Model file {model_path} not found. Please run train.py first.")
        return

    try:
        env = gym.make('CartPole-v1', render_mode='human')
    except Exception as e:
        print(f"Error creating environment with render_mode='human': {e}")
        return
    
    state_dim = int(np.prod(env.observation_space.shape))
    action_dim = int(env.action_space.n)
    
    agent = DQNAgent(state_dim, action_dim)
    
    try:
        agent.q_net.load_state_dict(torch.load(model_path, map_location=agent.device))
        agent.q_net.eval()
        print(f"Model loaded from {model_path}")
    except Exception as e:
        print(f"Error loading model: {e}")
        return

    episodes = 5
    print(f"Running {episodes} episodes...")
    
    for e in range(episodes):
        state, _ = env.reset()
        done = False
        score = 0
        
        # Set epsilon to 0 to ensure greedy policy (best action)
        agent.epsilon = 0.0
        
        while not done:
            env.render()
            
            action = agent.act(state)
            next_state, reward, terminated, truncated, _ = env.step(action)
            done = terminated or truncated
            
            state = next_state
            score += 1
            
            # Control frame rate
            time.sleep(0.02)
            
        print(f"Episode {e+1}/{episodes} | Score: {score}")

    env.close()

if __name__ == "__main__":
    visualize()
