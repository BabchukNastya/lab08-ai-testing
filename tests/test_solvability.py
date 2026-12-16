# tests/test_solvability.py
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bot.player_bot import generate_level, PlayerBot, is_solvable


def test_100_seeds_solvable_or_detected():
    solvable_count = 0
    for seed in range(100):
        grid = generate_level(seed, size=10, wall_prob=0.2)
        bot = PlayerBot(grid)
        ok = bot.solve()
        if ok:
            solvable_count += 1
        # тест не падает: главное — детерминированно и без исключений
        assert isinstance(ok, bool)
    # статистика: большинство уровней при wall_prob=0.2 должны быть проходимы
    assert solvable_count >= 50


def test_generator_deterministic():
    a = generate_level(42)
    b = generate_level(42)
    assert a == b