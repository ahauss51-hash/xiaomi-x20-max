"""X20 Max action buttons."""

from __future__ import annotations

from homeassistant.components.button import ButtonEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity import EntityCategory
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .const import (
    BUTTON_ACTIONS,
    DOMAIN,
    REMOTE_CONTROL,
    REMOTE_DIRECTIONS,
    REMOTE_ENTER,
    REMOTE_EXIT,
    ButtonAction,
)
from .controller import X20MaxController
from .entity import X20MaxEntity


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    controller: X20MaxController = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        X20MaxButton(controller, description)
        for description in BUTTON_ACTIONS
        if controller.action_is_exposed(description.ref)
    )
    if all(
        controller.action_is_exposed(ref)
        for ref in (REMOTE_CONTROL, REMOTE_ENTER, REMOTE_EXIT)
    ):
        async_add_entities(
            [
                *(X20MaxRemoteMoveButton(controller, d) for d in REMOTE_DIRECTIONS),
                X20MaxRemoteTurnAroundButton(controller),
                X20MaxRemoteModeButton(controller, enter=True),
                X20MaxRemoteModeButton(controller, enter=False),
            ]
        )


class X20MaxButton(X20MaxEntity, ButtonEntity):
    """Execute a parameterless X20 Max MIoT action."""

    def __init__(
        self, controller: X20MaxController, description: ButtonAction
    ) -> None:
        super().__init__(controller, f"button_{description.key}")
        self.description = description
        self._attr_translation_key = description.key
        self._attr_icon = description.icon
        if description.advanced:
            self._attr_entity_category = EntityCategory.CONFIG
        # Map-destroying actions (clear map, re-partition, new mapping) change
        # room IDs used by automations; they must be enabled deliberately.
        self._attr_entity_registry_enabled_default = description.enabled_default

    async def async_press(self) -> None:
        await self.controller.async_action(self.description.ref)


_REMOTE_ICONS = {
    "forward": "mdi:arrow-up-bold",
    "left": "mdi:rotate-left",
    "right": "mdi:rotate-right",
}


class X20MaxRemoteMoveButton(X20MaxEntity, ButtonEntity):
    """Drive the robot one short step with the remote control."""

    def __init__(self, controller: X20MaxController, direction: str) -> None:
        super().__init__(controller, f"button_remote_{direction}")
        self.direction = direction
        self._attr_translation_key = f"remote_{direction}"
        self._attr_icon = _REMOTE_ICONS[direction]

    async def async_press(self) -> None:
        await self.controller.async_remote_move(self.direction)


class X20MaxRemoteTurnAroundButton(X20MaxEntity, ButtonEntity):
    """Turn the robot around (about 180°) with the remote control."""

    _attr_translation_key = "remote_turn_around"
    _attr_icon = "mdi:arrow-u-right-top"

    def __init__(self, controller: X20MaxController) -> None:
        super().__init__(controller, "button_remote_turn_around")

    async def async_press(self) -> None:
        await self.controller.async_remote_turn_around()


class X20MaxRemoteModeButton(X20MaxEntity, ButtonEntity):
    """Enter or leave the robot's remote-control mode."""

    def __init__(self, controller: X20MaxController, *, enter: bool) -> None:
        key = "remote_enter" if enter else "remote_exit"
        super().__init__(controller, f"button_{key}")
        self.enter = enter
        self._attr_translation_key = key
        self._attr_icon = "mdi:remote" if enter else "mdi:remote-off"

    async def async_press(self) -> None:
        if self.enter:
            await self.controller.async_remote_enter()
        else:
            await self.controller.async_remote_exit()
