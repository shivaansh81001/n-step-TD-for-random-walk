import numpy as np


class State:
    def __init__(self, terminal = False, start = False):
        self.value = 0
        self.visits = 0 
        self.reward = 0
        self.left = None
        self.right = None
        self.terminal = terminal
        self.start = start
        if self.terminal == True:
            self.start = False

        if self.terminal and self.left == None:
            self.reward = -1

        elif self.terminal and self.right == None:
            self.reward = 1

    def update_val(self, update):
        self.value = update

    def set_left(self, left):
        self.left = left

    def set_right(self, right):
        self.right = right 

    def vistited(self):
        self.visits+=1

    

class create_env:
    def __init__(self, STATES):
        self.env = np.array([0])


def main():

    STATES = 19

    env = create_env(STATES)