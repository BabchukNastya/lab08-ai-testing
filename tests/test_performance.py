# tests/test_performance.py
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bot.player_bot import generate_level, PlayerBot, GuardFSM


def test_level_generation_speed():
    t = time.perf_counter()
    generate_level(1, size=10)
    dt = time.perf_counter() - t
    assert dt < 0.05, f"генерация {dt*1000:.1f} мс > 50 мс"


def test_bot_tick_speed():
    grid = generate_level(1, size=10)
    bot = PlayerBot(grid)
    t = time.perf_counter()
    bot.solve()
    dt = time.perf_counter() - t
    assert dt < 0.05, f"тик бота {dt*1000:.1f} мс > 50 мс"


def test_fsm_tick_speed():
    g = GuardFSM()
    t = time.perf_counter()
    for _ in range(1000):
        g.fire("see_player")
    dt = time.perf_counter() - t
    assert dt < 0.01, f"1000 тиков FSM {dt*1000:.1f} мс > 10 мс"