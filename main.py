import numpy as np
import matplotlib.pyplot as plt


class create_env:
    def __init__(self, num_states):
        self.vals = np.array([0.0] * num_states, dtype= np.float16)
        print(self.vals)
        self.start_state = num_states//2
        self.left_terminal = 0
        self.right_terminal = num_states-1


def main():

    STATES = 19

    env = create_env(STATES)


if __name__ == '__main__':
    main()