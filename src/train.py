import gymnasium as gym
import numpy as np
import torch
from agent import DQNAgent
import os

def main():
    # Create environment
    try:
        env = gym.make('CartPole-v1')
    except Exception as e:
        print(f"Error creating environment: {e}")
        print("Please ensure gymnasium[classic_control] is installed.")
        return

    # Dimensions
    # Cast to int to ensure compatibility
    state_dim = int(np.prod(env.observation_space.shape))
    action_dim = int(env.action_space.n)
    
    print(f"State Dim: {state_dim}, Action Dim: {action_dim}")

    # Initialize Agent
    agent = DQNAgent(state_dim, action_dim)
    
    # Training Parameters
    episodes = 600
    target_update_freq = 10
    scores = []
    
    # Model save path
    model_path = "cartpole_dqn.pth"

    print("Starting training...")
    
    for e in range(episodes):
        state, _ = env.reset()
        done = False
        score = 0
        
        while not done:
            action = agent.act(state)
            next_state, reward, terminated, truncated, _ = env.step(action)
            done = terminated or truncated
            
            # Penalize if the episode ends early (pole fell)
            # CartPole-v1 gives +1 for every step. 
            # We can use default reward or shape it. Let's stick to default for now.
            
            agent.step(state, action, reward, next_state, done)
            
            state = next_state
            score += 1
            
        agent.update_epsilon()
        scores.append(score)
        
        # Update Target Network
        if e % target_update_freq == 0:
            agent.update_target_network()
            
        # Logging
        avg_score = np.mean(scores[-100:])
        if e % 10 == 0:
            print(f"Episode {e} | Score: {score} | Avg Score (100): {avg_score:.1f} | Epsilon: {agent.epsilon:.2f}")
            
        # Solved Condition
        if avg_score >= 475.0:
            print(f"Solved in {e} episodes! Average Score: {avg_score}")
            torch.save(agent.q_net.state_dict(), model_path)
            print(f"Model saved to {model_path}")
            break

    # Save model at the end if not already saved
    if not os.path.exists(model_path):
        torch.save(agent.q_net.state_dict(), model_path)
        print(f"Training finished. Model saved to {model_path}")

    env.close()

if __name__ == "__main__":
    main()
