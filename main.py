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
        '''returns curr state'''
        return self.curr_state
        
    def run_reset(self):
        '''resets vals for a new run'''
        self.vals[1:num_states-1] = 0.5
        self.vals[0] = 0, self.vals[-1] = 0 

    def reset(self):
        '''resets agent pos for episode'''
        self.curr_state = self.start_state
        return self.curr_state

    def is_terminal(self, state):
        '''returns true if next state is terminal'''
        if state == self.left_terminal or state = self.right_terminal:
            return True

    def get_reward(self):
        '''gives r based on state'''
        if self.curr_state == 0 :
            return -1

        elif self.curr_state == self.num_states-1:
            return 1

        else:
            return self.reward
    
    def transition(self, action):
        '''responsible for taking action and moving along state space'''
        self.curr_state +=action
        r = get_reward()
        return self.curr_state, r

    def print_vals(self):
        '''prints curr vals for states'''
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
        
        env.run_reset()
        for episode in range(10):
            env.reset()
            states = [env.get_curr()]
            rewards = [0]

            T, t = float(inf), 0 
            while True:
                if t<T:
                    action = agent.step()
                    s_p, r = env.transition(action)
                    states.append(s_p), rewards.appen(r)
                    if env.is_terminal(s_p):
                        T= t+1
                tau = t-   


def main():

    STATES = 19

    env = env(STATES)
    env.print_vals()


    agent = Agent(env)

if __name__ == '__main__':
    main()