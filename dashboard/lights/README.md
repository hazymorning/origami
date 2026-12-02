# Lights pop-up

<img width="800" alt="The lights pop-up with how many lamps are on, the slider for all lamps and the scenes with their colors and brightness, at midday and late in the evening, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/lights-pop-up.webp">

The home's main light control. With all lamps off, the power key turns on the scene for the time of day. Once a lamp is on, the key turns off every light in the home. Below it are a slider for all lamps, one for each lamp, and the scenes.

## Requirements

- [Get started](../../README.md#get-started), with the modules Base, Popup, Button and Slider

## Setup

1. If the room whose lamps the pop-up shows has no light group yet, open [Helpers](https://my.home-assistant.io/redirect/helpers/) and select **Create helper**, then **Group** and **Light group**. Name it **Living room** to get the entity ID `light.living_room`. Choose the room's lamps as **Members** and select **Submit**.
2. In [`pop-up.yaml`](pop-up.yaml), change the light group and the lamps under `mini_popups` to the room's. The key after the slider opens a row for each of these lamps.
3. Add [`pop-up.yaml`](pop-up.yaml) to the dashboard, as described under [Get started](../../README.md#get-started).
4. Open the pop-up from a button whose tap action is **Navigate** to `#popup_lights`.

## Optional

- **Scenes.** For a room with [scenes](https://www.home-assistant.io/docs/scene/). Each scene gets a box with its colors, name and brightness. The row starts with the scene for the time of day. When a lamp is on, a dot before the brightness marks the scene turned on last. Change the buttons in the group **Scenes** to the room's scenes. List the same scenes under `active` and in the power keys. Each power key's `hidden` has the hours of its scene, and `start` has the same hours. With fewer scenes, widen the hours of the remaining keys until every hour has one. Without scenes, delete the card with the scenes and every power key but the first. Give that one `tap_action: action: toggle` instead of its `hidden` and its tap action.

> [!TIP]
> A scene's `field` is a gradient of its colors, and its `label` is the brightness as the slider shows it, e.g. `45 %`. `start` names a `css_class` for each time of day. The row begins with the matching scene. A scene without a `field` shows its icon.

## Entities

| Entity | Used for |
| --- | --- |
| `light.living_room` | The light group: how many lamps are on and since when, the power key and the slider for all lamps |
| `light.living_room_floor_lamp`, `light.living_room_string_lights`, `light.living_room_tv`, `light.living_room_table_lamp`, `light.living_room_ceiling` | A row for each lamp |
| `scene.living_room_night`, `scene.living_room_morning`, `scene.living_room_dinner`, `scene.living_room_evening`, `scene.living_room_movie`, `scene.living_room_late` | The scene buttons, and the scene for the time of day that the power key turns on |
