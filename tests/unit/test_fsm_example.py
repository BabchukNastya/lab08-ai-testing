# tests/unit/test_fsm_example.py
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src"))

from bot.player_bot import GuardFSM, State


def test_initial_state():
    g = GuardFSM()
    assert g.state == State.PATROL


def test_patrol_to_alert():
    g = GuardFSM()
    assert g.fire("see_player")
    assert g.state == State.ALERT


def test_alert_to_chase():
    g = GuardFSM()
    g.fire("see_player")
    assert g.fire("confirm")
    assert g.state == State.CHASE


def test_chase_stays_in_range():
    g = GuardFSM()
    g.fire("see_player"); g.fire("confirm")
    assert g.fire("in_range")
    assert g.state == State.CHASE


def test_chase_to_return():
    g = GuardFSM()
    g.fire("see_player"); g.fire("confirm")
    assert g.fire("out_of_range")
    assert g.state == State.RETURN


def test_return_to_patrol():
    g = GuardFSM()
    g.fire("see_player"); g.fire("confirm"); g.fire("out_of_range")
    assert g.fire("lost")
    assert g.state == State.PATROL


def test_alert_lost_returns_to_patrol():
    g = GuardFSM()
    g.fire("see_player")
    assert g.fire("lost")
    assert g.state == State.PATROL


def test_invalid_transition_returns_false():
    g = GuardFSM()
    assert not g.fire("confirm")


def test_history_length():
    g = GuardFSM()
    for t in ["see_player", "confirm", "in_range", "out_of_range", "lost"]:
        assert g.fire(t)
    assert len(g.history) == 5


def test_full_cycle_ends_patrol():
    g = GuardFSM()
    for t in ["see_player", "confirm", "in_range", "out_of_range", "lost"]:
        g.fire(t)
    assert g.state == State.PATROL


def test_unknown_trigger():
    g = GuardFSM()
    assert not g.fire("unknown")


def test_double_lost():
    g = GuardFSM()
    g.fire("see_player")
    g.fire("lost")
    assert not g.fire("lost")