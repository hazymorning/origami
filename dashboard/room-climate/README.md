# Room climate

<img width="800" alt="The living room's temperature over the last day in the colors of the room cards, with the heating as soft blocks behind it, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/next/images/v3/room-climate.webp">

A room's temperature over the last day, in the colors of the room cards, with its humidity beside the name. It fits on the page or in a [room pop-up](../room/README.md).

## Requirements

- [Get started](../../README.md#get-started), with the modules Base and Graph

## Setup

1. In [`card.yaml`](card.yaml), change the entities to the room's own, as listed under [Entities](#entities), and the name and icon to the room's.
2. Add [`card.yaml`](card.yaml) to the dashboard, as described under [Get started](../../README.md#get-started). For each further room, add a copy with its own entities.

## Optional

- **Heating.** For a room with a thermostat, its heating shows as soft blocks behind the line. Without one, delete `climate.living_room` under `entities`.

## Entities

| Entity | Used for |
| --- | --- |
| `sensor.living_room_temperature` | The temperature now and over the last day |
| `sensor.living_room_humidity` | The humidity beside the name |
| `climate.living_room` | Optional: the heating behind the line |
