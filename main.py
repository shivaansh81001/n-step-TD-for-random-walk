import numpy as np
import matplotlib.pyplot as plt

np.random.seed(655)

class env:
    def __init__(self, num_states):
        self.num_states = num_states
        self.vals = np.array([0.0] * num_states, dtype= np.float16)
        self.vals[1:num_states-1] = 0.5

        self.start_state = num_states//2
        self.left_terminal = 0
        self.right_terminal = num_states-1
        self.curr_state = self.start_state

        self.reward = 0 
    
    def get_curr(self):
        return self.curr_state
        

    def reset(self):
        self.curr_state = self.start_state
        return self.curr_state


    def get_reward(self):
        if self.curr_state == 0 :
            return -1

        elif self.curr_state == self.num_states-1:
            return 1

        else:
            return self.reward
    

    def print_vals(self):
        states = [str(i) for i in range(1,self.num_states+1)]
        states[0] = 'T'
        states[-1] = 'T'
        states[self.num_states // 2] = 'S'
        width = 8
        print("States: " + "".join(f"{s:^{width}}" for s in states))
        print("Values: " + "".join(f"{v:^{width}.2f}" for v in self.vals))


class Agent:
    def __init__(self, env):
        self.action = None 
        self.env = env
    

    def step(self):
        self.action = np.random.choice(-1, 1):   #correspond to left n right 
        return self.action
        

def agent_control(env, agent):

    for run in range(100):
        
        for episode in range(10):
            env.reset()


def main():

    STATES = 19

    env = env(STATES)
    env.print_vals()


    agent = Agent(env)

if __name__ == '__main__':
    main()