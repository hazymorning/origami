# Favorites list

<img width="800" alt="The favorites pop-up, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/favorites-pop-up.webp">

A list of favorites, like other pop-ups, devices or anything else worth a shortcut.

## Requirements

- [Get started](../../README.md#get-started), with the modules Base, Popup, Header and Tiles

## Setup

1. In [`pop-up.yaml`](pop-up.yaml), delete the rows that don't fit and change the entities of the others. To add a row, copy one and change its entity and tap action.
2. Add [`pop-up.yaml`](pop-up.yaml) to the dashboard, as described under [Get started](../../README.md#get-started).
3. Open the pop-up from a button whose tap action is **Navigate** to `#popup_favorites`, like **All** in the [favorites](../favorites/README.md) header.

## Optional

- **Other pop-ups.** The TV, fan, vacuum and server rows open the [TV](../tv/README.md), [fan](../fan/README.md), [vacuum](../vacuum/README.md) and [server](../server/README.md) pop-ups. Without one of them, change that row's tap action.
- **Calendar, shopping list and map.** For a home with a [calendar](https://www.home-assistant.io/integrations/calendar/), the [shopping list](https://www.home-assistant.io/integrations/shopping_list/) or people in Home Assistant. The rows under **More** open them and show the next event, the open items and how many people are home. Without one of them, delete its row.

## Entities

All rows are examples from one home.

| Entity | Used for |
| --- | --- |
| `timer.kitchen` | A timer, with the minutes left when it's running |
| `media_player.living_room_tv` | The TV. When it's off, a tap turns it on. Once it's on, the row opens the TV pop-up. |
| `fan.bedroom` | The fan and its speed |
| `vacuum.robot` | The vacuum and its state |
| `calendar.household` | The calendar and its next event |
| `todo.shopping_list` | The shopping list and its open items |
| `zone.home` | The map and how many people are home. It comes with Home Assistant. |
