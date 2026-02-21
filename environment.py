import random
import json

class GridWorld:
    def __init__(self, config_file="config.json"):
        with open(config_file, "r") as f:
            config = json.load(f)

        self.size = config["grid_size"]
        self.num_obstacles = config["num_obstacles"]
        self.goal_reward = config["goal_reward"]
        self.step_penalty = config["step_penalty"]
        self.obstacle_penalty = config["obstacle_penalty"]

        self.reset()


    def reset(self):
        for _ in range(self.num_obstacles):
            self.agent_pos = [0, 0]
            self.goal_pos = [self.size - 1, self.size - 1]

    # Add obstacles
        self.obstacles = []
        for _ in range(3):  # 3 obstacles
            x = random.randint(0, self.size - 1)
            y = random.randint(0, self.size - 1)
        if [x, y] != self.agent_pos and [x, y] != self.goal_pos:
            self.obstacles.append([x, y])

        return self.agent_pos
    
    def step(self, action):
    # Actions: 0=up, 1=down, 2=left, 3=right

        old_position = self.agent_pos.copy()

        if action == 0 and self.agent_pos[0] > 0:
            self.agent_pos[0] -= 1

        elif action == 1 and self.agent_pos[0] < self.size - 1:
            self.agent_pos[0] += 1

        elif action == 2 and self.agent_pos[1] > 0:
            self.agent_pos[1] -= 1

        elif action == 3 and self.agent_pos[1] < self.size - 1:
            self.agent_pos[1] += 1
        reward = self.step_penalty
        done = False

        if self.agent_pos in self.obstacles:
            reward = self.obstacle_penalty

        if self.agent_pos == self.goal_pos:
            reward = self.goal_reward
        return self.agent_pos, reward, done
        done = True 

        '''reward = -1
        done = False

    # Hit obstacle
        if self.agent_pos in self.obstacles:
            reward = -5
        # Optional: move back if obstacle blocks movement
        # self.agent_pos = old_position

    # Reached goal
        if self.agent_pos == self.goal_pos:
            reward = 10
        done = True

        return self.agent_pos, reward, done'''



    '''def step(self, action):
        # Actions: 0=up, 1=down, 2=left, 3=right

        if action == 0 and self.agent_pos[0] > 0:
            self.agent_pos[0] -= 1

        elif action == 1 and self.agent_pos[0] < self.size - 1:
            self.agent_pos[0] += 1

        elif action == 2 and self.agent_pos[1] > 0:
            self.agent_pos[1] -= 1

        elif action == 3 and self.agent_pos[1] < self.size - 1:
            self.agent_pos[1] += 1

        reward = -1

        if self.agent_pos == self.goal_pos:
            reward = 10

        return self.agent_pos, reward
    # Check if agent hit obstacle
        if self.agent_pos in self.obstacles:
            reward = -5'''


    def render(self):
        for i in range(self.size):
            row = ""
            for j in range(self.size):

                if [i, j] == self.agent_pos:
                    row += "A "

                elif [i, j] == self.goal_pos:
                    row += "G "
                    
                elif [i, j] in self.obstacles:
                    row += "X "

                else:
                    row += ". "

            print(row)
        print()

env = GridWorld()

for episode in range(3):
    print("Episode:", episode + 1)
    state = env.reset()

    done = False
    step_count = 0
    max_steps = 50   # safety limit

    while not done and step_count < max_steps:
        env.render()
        action = random.randint(0, 3)
        state, reward, done = env.step(action)
        print("Position:", state, "Reward:", reward)

        step_count += 1

    if done:
        print("Goal reached!\n")
    else:
        print("Max steps reached. Episode ended.\n")

'''env = GridWorld()

for episode in range(3):
    print("Episode:", episode + 1)
    state = env.reset()

    done = False

    while not done:
        env.render()
        action = random.randint(0, 3)
        state, reward, done = env.step(action)
        print("Position:", state, "Reward:", reward)

    print("Goal reached!\n")'''

'''env = GridWorld()

for _ in range(10):
    env.render()
    action = random.randint(0, 3)
    pos, reward = env.step(action)
    print("Position:", pos, "Reward:", reward)'''


