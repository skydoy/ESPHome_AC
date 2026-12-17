"""Reserves one global OTA state listener slot for the screen's OTA progress lambda.

Since ESPHome 2026.12 the global OTA listener list is sized at compile time by the number of
ota.request_ota_state_listeners() calls. The screen packages register a listener from a lambda,
so they load this component to reserve its slot.

SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""

import esphome.config_validation as cv
from esphome.components import ota

DEPENDENCIES = ["ota"]
CODEOWNERS = ["@skydoy"]

CONFIG_SCHEMA = cv.Schema({})


async def to_code(config):
    ota.request_ota_state_listeners()
