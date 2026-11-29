import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import make_interp_spline

np.random.seed(655)

class environment:
    def __init__(self, num_states):
        self.num_states = num_states
        self.vals = np.array([0.0] * num_states, dtype= np.float64)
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
        self.vals[1:self.num_states-1] = 0.0
        self.vals[0] = 0
        self.vals[-1] = 0 

    def reset(self):
        '''resets agent pos for episode'''
        self.curr_state = self.start_state
        return self.curr_state

    def is_terminal(self, state):
        '''returns true if next state is terminal'''
        if state == self.left_terminal or state == self.right_terminal:
            return True

    def get_reward(self):
        '''gives r based on state'''
        if self.curr_state == 0 :
            return -1

        elif self.curr_state == self.num_states-1:
            return 1

        else:
            return self.reward

    def get_total_states(self):
        return self.num_states
    
    def transition(self, action):
        '''responsible for taking action and moving along state space'''
        self.curr_state +=action
        r = self.get_reward()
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
        self.action = np.random.choice([-1, 1])   #correspond to left n right 
        return self.action
        

def agent_control(env, agent, n , alpha):
    episodes_for_rmse = 10

    true_vals = np.linspace(-1,1,env.get_total_states())
    errors = np.zeros((100, 10))
    for run in range(100):
        env.run_reset()
        for episode in range(10):
            env.reset()
            states = [env.get_curr()]
            rewards = [0]

            T, t = float('inf'), 0 
            while True:
                if t<T:
                    action = agent.step()
                    s_p, r = env.transition(action)
                    states.append(s_p), rewards.append(r)
                    if env.is_terminal(s_p):
                        T= t+1
                tau = t-n+1
                if tau>=0:
                    G = 0 
                    for i in range(tau+1, min(tau+n,T)+1):
                        G+=rewards[i]
                    if tau+n<T:
                        G+=env.vals[states[tau+n]]
                    s = states[tau]
                    env.vals[s]+=alpha * (G-env.vals[s])
                if tau == T-1:
                    break
                t+=1

            
            errors[run, episode] = np.sqrt(np.mean((env.vals[1:-1] - true_vals[1:-1]) ** 2) )
    avg_err= np.mean(errors,axis=0)    

    return avg_err

def main():

    STATES = 21
    N = [2**i for i in range(10)]
    print(N)
    alphas = [i for i in np.arange(0,1.1,0.1)]
    rmse_results = {}
    env = environment(STATES)
    #env.print_vals()
    agent = Agent(env)
    '''
    for s in range(5):
        np.random.seed(s)
        e = agent_control(env, agent, 32, 0.4)
        print(s, round(np.mean(e), 3))
    return'''
    for n in N:
        print(f'for n= {n}')
        avg_rmse =[]
        for alpha in alphas:
            np.random.seed(655)
            errors = agent_control(env,agent,n,alpha)
            avg_rmse.append(np.mean(errors))
            print(f"Alpha: {alpha:.1f}, Average RMSE: {avg_rmse[-1]:.4f}")

        rmse_results[n] = avg_rmse
    plt.figure(figsize=(6, 5))

    #print(rmse_results[1])
    Y_MAX = np.round(rmse_results[1][0], 4)  
    Y_MIN = min(np.min(rmse_results[n]) for n in N) - 0.02 

    plt.figure(figsize=(6, 5))

    for n in N:
        x_smooth = np.linspace(0, 1, 300)
        spline = make_interp_spline(alphas, rmse_results[n], k=3)
        y_smooth = spline(x_smooth)
        y_plot = np.ma.masked_where(y_smooth > Y_MAX, y_smooth)

        plt.plot(x_smooth, y_plot, linewidth=2, label=f'n = {n}')

      
        i_min = np.argmin(y_smooth)
        plt.text(x_smooth[i_min], y_smooth[i_min] - 0.01, f'n = {n}', fontsize=9)

    plt.xlim(0, 1)
    plt.ylim(Y_MIN, Y_MAX+0.02)
    plt.xlabel(r"$\alpha$")
    plt.ylabel("Average RMSE")
    plt.title("RMSE vs Alpha for Different n-step TD Values")
    plt.xticks(np.arange(0, 1.01, 0.2))
    plt.grid(True)
    plt.tight_layout()
    plt.show()

if __name__ == '__main__':
    main()