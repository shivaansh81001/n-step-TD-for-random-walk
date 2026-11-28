import numpy as np
import matplotlib.pyplot as plt


class create_env:
    def __init__(self, num_states):
        self.num_states = num_states
        self.vals = np.array([0.0] * num_states, dtype= np.float16)
        self.vals[1:num_states-1] = 0.5

        self.start_state = num_states//2
        self.left_terminal = 0
        self.right_terminal = num_states-1
    
    def print_vals(self):
        states = [str(i) for i in range(1,self.num_states+1)]
        states[0] = 'T'
        states[-1] = 'T'
        states[self.num_states // 2] = 'S'
        width = 8
        print("States: " + "".join(f"{s:^{width}}" for s in states))
        print("Values: " + "".join(f"{v:^{width}.2f}" for v in self.vals))


def main():

    STATES = 19

    env = create_env(STATES)
    env.print_vals()

if __name__ == '__main__':
    main()