print("RUNNING NEW VERSION")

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
        self.agent_pos = [0, 0]
        self.goal_pos = [self.size - 1, self.size - 1]

        self.obstacles = []
        while len(self.obstacles) < self.num_obstacles:
            x = random.randint(0, self.size - 1)
            y = random.randint(0, self.size - 1)

            if [x, y] != self.agent_pos and [x, y] != self.goal_pos:
                if [x, y] not in self.obstacles:
                    self.obstacles.append([x, y])

        return self.agent_pos

    def step(self, action):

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
            done = True

        return self.agent_pos, reward, done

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


# -----------------------------
# SAFE EXECUTION BLOCK
# -----------------------------

if __name__ == "__main__":

    env = GridWorld()

    for episode in range(3):
        print("Episode:", episode + 1)
        state = env.reset()

        step_count = 0
        max_steps = 40

        while step_count < max_steps:
            env.render()

            action = random.randint(0, 3)
            state, reward, done = env.step(action)

            print("Position:", state, "Reward:", reward)

            step_count += 1

            if done:
                print("Goal reached!\n")
                break

        print("Episode finished.\n")
