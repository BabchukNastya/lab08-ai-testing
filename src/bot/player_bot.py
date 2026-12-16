# src/bot/player_bot.py
"""Бот-плеер, генератор уровней и FSM для ЛР №8."""
import random
from collections import deque


# ---------- Генератор уровней (PCG) ----------
def generate_level(seed: int, size: int = 10, wall_prob: float = 0.2):
    """Детерминированный лабиринт по seed. 0 — проходимо, 1 — стена."""
    rng = random.Random(seed)
    grid = [[1 if rng.random() < wall_prob else 0 for _ in range(size)]
            for _ in range(size)]
    grid[0][0] = 0
    grid[size - 1][size - 1] = 0
    return grid


def is_solvable(grid, start=(0, 0), goal=None):
    if goal is None:
        goal = (len(grid[0]) - 1, len(grid) - 1)
    return find_path(grid, start, goal) is not None


# ---------- BFS ----------
def find_path(grid, start, goal):
    h, w = len(grid), len(grid[0])
    q = deque([start])
    prev = {start: None}
    while q:
        x, y = q.popleft()
        if (x, y) == goal:
            break
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < w and 0 <= ny < h and grid[ny][nx] == 0 and (nx, ny) not in prev:
                prev[(nx, ny)] = (x, y)
                q.append((nx, ny))
    if goal not in prev:
        return None
    path, cur = [], goal
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    return path[::-1]


# ---------- Бот ----------
class PlayerBot:
    def __init__(self, grid):
        self.grid = grid
        self.start = (0, 0)
        self.goal = (len(grid[0]) - 1, len(grid) - 1)
        self.pos = self.start
        self.steps = 0
        self.stuck = False

    def solve(self):
        path = find_path(self.grid, self.start, self.goal)
        if path is None:
            self.stuck = True
            return False
        self.steps = len(path) - 1
        self.pos = path[-1]
        return True


# ---------- FSM (для unit-тестов) ----------
class State:
    PATROL = "patrol"
    ALERT = "alert"
    CHASE = "chase"
    RETURN = "return"


class GuardFSM:
    TRANSITIONS = {
        (State.PATROL, "see_player"): State.ALERT,
        (State.ALERT, "confirm"): State.CHASE,
        (State.CHASE, "in_range"): State.CHASE,
        (State.CHASE, "out_of_range"): State.RETURN,
        (State.RETURN, "lost"): State.PATROL,
        (State.ALERT, "lost"): State.PATROL,
    }

    def __init__(self):
        self.state = State.PATROL
        self.history = []

    def fire(self, trigger: str) -> bool:
        key = (self.state, trigger)
        if key in self.TRANSITIONS:
            self.state = self.TRANSITIONS[key]
            self.history.append(trigger)
            return True
        return False