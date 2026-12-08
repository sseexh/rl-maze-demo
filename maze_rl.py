"""A small grid-world comparison of on-policy SARSA and off-policy Q-learning."""

import argparse
import random


GRID = ("S...G", "#.##.", "#....")
START = (0, 0)
GOAL = (0, 4)
MOVES = {"right": (0, 1), "down": (1, 0), "left": (0, -1), "up": (-1, 0)}
ALPHA = 0.5
GAMMA = 0.9


def available_moves(state):
    row, col = state
    neighbors = {}
    for action, (dr, dc) in MOVES.items():
        nr, nc = row + dr, col + dc
        if 0 <= nr < len(GRID) and 0 <= nc < len(GRID[nr]) and GRID[nr][nc] != "#":
            neighbors[action] = (nr, nc)
    return neighbors


def estimate(q, state, action):
    return q.get((state, action), 0.0)


def choose_action(q, state, epsilon, rng):
    actions = available_moves(state)
    if rng.random() < epsilon:
        return rng.choice(tuple(actions))
    highest = max(estimate(q, state, action) for action in actions)
    return rng.choice([action for action in actions if estimate(q, state, action) == highest])


def train(algorithm, episodes, seed):
    q = {}
    rng = random.Random(seed)
    for episode in range(episodes):
        epsilon = max(0.05, 0.25 * (1 - episode / episodes))
        state = START
        action = choose_action(q, state, epsilon, rng)
        for _ in range(80):
            next_state = available_moves(state)[action]
            finished = next_state == GOAL
            target = 10.0 if finished else 0.0
            next_action = None
            if not finished:
                if algorithm == "sarsa":
                    next_action = choose_action(q, next_state, epsilon, rng)
                    future_value = estimate(q, next_state, next_action)
                else:
                    future_value = max(
                        estimate(q, next_state, option) for option in available_moves(next_state)
                    )
                target += GAMMA * future_value
            old = estimate(q, state, action)
            q[state, action] = old + ALPHA * (target - old)
            if finished:
                break
            state = next_state
            # SARSA executes the same next action it used in the target.
            action = next_action if next_action is not None else choose_action(q, state, epsilon, rng)
    return q


def greedy_route(q):
    state = START
    visited = {state}
    route = []
    while state != GOAL:
        moves = available_moves(state)
        action = max(moves, key=lambda option: estimate(q, state, option))
        state = moves[action]
        route.append(action)
        if state in visited:
            return route, visited, False
        visited.add(state)
    return route, visited, True


def show_maze(visited):
    for row, line in enumerate(GRID):
        print("  " + " ".join(
            "*" if char == "." and (row, col) in visited else char
            for col, char in enumerate(line)
        ))


def show_worked_example():
    print("One update: old Q=3, reward=0, gamma=0.9, alpha=0.5")
    print("At the junction: straight=6, detour=2. The agent actually chooses detour.")
    for name, future in (("SARSA", 2), ("Q-learning", 6)):
        target = 0.0 + GAMMA * future
        updated = 3.0 + ALPHA * (target - 3.0)
        print(f"  {name:<10} target={target:.1f}  updated Q={updated:.1f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--algorithm", choices=("both", "sarsa", "q-learning"), default="both")
    parser.add_argument("--episodes", type=int, default=1500)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    if args.episodes < 1:
        parser.error("--episodes must be at least 1")

    show_worked_example()
    methods = ("sarsa", "q-learning") if args.algorithm == "both" else (args.algorithm,)
    for method in methods:
        q = train(method, args.episodes, args.seed)
        route, visited, reached_goal = greedy_route(q)
        result = f"reached G in {len(route)} moves" if reached_goal else "greedy route revisited a cell"
        print(f"\n{method.upper()} after {args.episodes} episodes (seed {args.seed}): {result}")
        print("  " + " -> ".join(route))
        show_maze(visited)


if __name__ == "__main__":
    main()
