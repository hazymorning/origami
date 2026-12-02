# Favorites

<img width="800" alt="Favorites as tiles in one row that scrolls sideways, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/favorites.webp">

<img width="800" alt="Favorites as a grid of tiles, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/favorites-grid.webp">

Favorites like a kitchen timer or the vacuum while it cleans. Most of them only show up when they're needed. On a phone, one row that scrolls sideways saves room. A grid shows every tile and suits a bigger screen, like a tablet on the wall.

## Requirements

- [Get started](../../README.md#get-started), with the modules Base, Header and Tiles

## Setup

1. In [`tiles.yaml`](tiles.yaml), delete the favorites that don't fit and change the entities of the others. A comment above each favorite says when it shows. To add one, copy a favorite and change its entity and visibility conditions.
2. For the grid, delete `origami_tiles:` and `scroll: true` below it.
3. Add [`header.yaml`](header.yaml) and then `tiles.yaml` to the dashboard, as described under [Get started](../../README.md#get-started).

## Optional

- **Other pop-ups.** **All** in the header opens the [favorites list](../favorites-list/README.md). The music, fan, TV and vacuum tiles open their pop-ups. Without one of them, change that tap action.

## Entities

All favorites are examples from one home.

| Favorite | Entities | Shows |
| --- | --- | --- |
| Timer | `timer.kitchen` | When it runs or is paused, always first, with the minutes left |
| Vacuum | `vacuum.robot`, `sensor.robot_cleaning_progress` | Always. When cleaning, it moves to the front and shows its progress. For a vacuum with no progress sensor, delete its `name` under `origami_tiles`. |
| Fan | `fan.bedroom`, `sensor.living_room_temperature`, `sensor.bedroom_temperature` | If the fan runs or a room is above 24°. In Fahrenheit, change both `24` to `75`. |
| Shopping | `todo.shopping_list` | If the list has items. A tap opens it. |
| TV | `media_player.living_room_tv` | When the TV is on |
| Music | `media_player.bedroom` | When the speaker is playing, with the cover as its picture |
