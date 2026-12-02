"""Remote control: one press/release step per button, remote mode first."""

from __future__ import annotations

import asyncio

import pytest

from custom_components.xiaomi_x20_max import controller as controller_module

from .conftest import DID, controller_of

FORWARD = "button.stefan_x20_max_remote_forward"
LEFT = "button.stefan_x20_max_remote_turn_left"
RIGHT = "button.stefan_x20_max_remote_turn_right"
ENTER = "button.stefan_x20_max_start_remote_control"
EXIT = "button.stefan_x20_max_stop_remote_control"


@pytest.fixture(autouse=True)
def no_pulse(monkeypatch):
    monkeypatch.setattr(controller_module, "REMOTE_PULSE_SECONDS", 0)


async def press(hass, entity_id: str) -> None:
    await hass.services.async_call(
        "button", "press", {"entity_id": entity_id}, blocking=True
    )


async def test_remote_buttons_exist(hass, loaded) -> None:
    for entity_id in (FORWARD, LEFT, RIGHT, ENTER, EXIT):
        assert hass.states.get(entity_id) is not None, entity_id


async def test_first_move_enters_remote_mode(hass, cloud, loaded) -> None:
    await press(hass, FORWARD)
    assert cloud.actions == [
        (DID, 2, 28, []),
        (DID, 2, 26, [1]),
        (DID, 2, 26, [2]),
    ]


async def test_next_moves_reuse_remote_mode(hass, cloud, loaded) -> None:
    await press(hass, LEFT)
    cloud.actions.clear()
    await press(hass, RIGHT)
    await press(hass, FORWARD)
    assert cloud.actions == [
        (DID, 2, 26, [5]),
        (DID, 2, 26, [6]),
        (DID, 2, 26, [1]),
        (DID, 2, 26, [2]),
    ]


async def test_remote_mode_is_entered_again_after_a_pause(
    hass, cloud, loaded, monkeypatch
) -> None:
    await press(hass, FORWARD)
    controller = controller_of(hass, loaded)
    controller._remote_last -= controller_module.REMOTE_SESSION_SECONDS + 1
    cloud.actions.clear()
    await press(hass, FORWARD)
    assert cloud.actions[0] == (DID, 2, 28, [])


async def test_exit_and_enter_buttons(hass, cloud, loaded) -> None:
    await press(hass, ENTER)
    await press(hass, EXIT)
    assert cloud.actions == [(DID, 2, 28, []), (DID, 2, 29, [])]
    cloud.actions.clear()
    await press(hass, FORWARD)
    assert cloud.actions[0] == (DID, 2, 28, [])


async def test_release_is_sent_when_the_step_is_cancelled(
    hass, cloud, loaded, monkeypatch
) -> None:
    monkeypatch.setattr(controller_module, "REMOTE_PULSE_SECONDS", 10)
    controller = controller_of(hass, loaded)
    task = hass.async_create_task(controller.async_remote_move("forward"))
    for _ in range(10):
        await asyncio.sleep(0)
    assert (DID, 2, 26, [1]) in cloud.actions
    task.cancel()
    with pytest.raises(asyncio.CancelledError):
        await task
    await hass.async_block_till_done()
    assert cloud.actions[-1] == (DID, 2, 26, [2])


TURN_AROUND = "button.stefan_x20_max_remote_turn_around"
TURN_TIME = "number.stefan_x20_max_turn_around_time"


async def test_turn_around_holds_right(hass, cloud, loaded, monkeypatch) -> None:
    held: list[float] = []

    async def fake_sleep(seconds: float) -> None:
        held.append(seconds)

    monkeypatch.setattr(controller_module.asyncio, "sleep", fake_sleep)
    await press(hass, TURN_AROUND)
    assert cloud.actions == [
        (DID, 2, 28, []),
        (DID, 2, 26, [5]),
        (DID, 2, 26, [6]),
    ]
    assert held == [controller_module.REMOTE_TURN_AROUND_SECONDS]


async def test_turn_around_time_is_adjustable(
    hass, cloud, loaded, monkeypatch
) -> None:
    assert float(hass.states.get(TURN_TIME).state) == 2.5
    await hass.services.async_call(
        "number", "set_value", {"entity_id": TURN_TIME, "value": 3.2}, blocking=True
    )
    assert float(hass.states.get(TURN_TIME).state) == 3.2
    held: list[float] = []

    async def fake_sleep(seconds: float) -> None:
        held.append(seconds)

    monkeypatch.setattr(controller_module.asyncio, "sleep", fake_sleep)
    await press(hass, TURN_AROUND)
    assert held == [3.2]
