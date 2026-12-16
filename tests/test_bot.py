# tests/test_bot.py
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bot.player_bot import generate_level, PlayerBot


def test_bot_metrics_over_100_seeds():
    finished = 0
    total_steps = 0
    for seed in range(100):
        grid = generate_level(seed, size=10, wall_prob=0.2)
        bot = PlayerBot(grid)
        if bot.solve():
            finished += 1
            total_steps += bot.steps
    print(f"Finished: {finished}/100, avg steps: {total_steps / max(finished, 1):.1f}")
    assert finished >= 50