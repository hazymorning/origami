# Vacuum pop-up

<img width="800" alt="The vacuum pop-up while it cleans, and docked with a full bin, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/vacuum-pop-up.webp">

Starts the vacuum for the whole home or single rooms and sets its suction. Passes and no-go zones can be set too, with some extra work. The pop-up also shows the battery, the bin, the map and the parts that need care.

## Requirements

- [Get started](../../README.md#get-started), with the modules Base, Popup, Header, Button and Tiles

## Setup

1. In [`pop-up.yaml`](pop-up.yaml), change `vacuum.robot` and `sensor.robot_battery` to the vacuum's entities. Then change `quiet`, `balanced`, `turbo` and `max` in the suction row to the vacuum's levels, as [States](https://my.home-assistant.io/redirect/tools_states/) lists them in `fan_speed_list`. Delete the levels it doesn't have.
2. Add [`pop-up.yaml`](pop-up.yaml) to the dashboard, as described under [Get started](../../README.md#get-started).
3. Open the pop-up from a button whose tap action is **Navigate** to `#popup_vacuum`, like the vacuum in the [favorites](../favorites/README.md).

## Optional

- **Rooms.** For a vacuum that supports area cleaning, like one from [Roborock](https://www.home-assistant.io/integrations/roborock/), with Home Assistant 2026.3 or later. Open [Entities](https://my.home-assistant.io/redirect/entities/) and select the vacuum, then the gear icon. Select **Map vacuum segments to areas**, choose the area of each room and select **Save**. Then change the room buttons to the home's rooms. Each button's `cleaning_area_id` is the **Area ID** from the area's settings under [Areas](https://my.home-assistant.io/redirect/areas/). Without area cleaning, a room button can use the integration's action for a room if it has one, e.g. `xiaomi_miio.vacuum_clean_segment`. Otherwise, delete the room buttons.
- **The room it cleans.** For a vacuum with a sensor for the room it's in, like Roborock's current room. When the vacuum cleans, that room's button lights up. Change `sensor.robot_current_room` under `active` to the vacuum's sensor. The button's name or `css_class` has to be the room's name in the vacuum's app.
- **Bin.** For a vacuum that doesn't empty its bin in the dock. The bin's key replaces Stop. It fills with each run and turns red when the bin is full. A tap sends the vacuum to the spot where the bin gets emptied and sets the bin back to empty.
  1. Under [Helpers](https://my.home-assistant.io/redirect/helpers/), create a **Counter** helper named **Vacuum bin** to get the entity ID `counter.vacuum_bin`. Set **Maximum value** to the number of runs that fill the bin, e.g. 3.
  2. Open [Automations](https://my.home-assistant.io/redirect/automations/) and select **Create automation**, then **Create new automation**. In the three-dot menu, select **Edit in YAML**. Paste [`bin.yaml`](bin.yaml), change `vacuum.robot` to the vacuum and save it. It counts the runs.
  3. Open [Scripts](https://my.home-assistant.io/redirect/scripts/) and select **Create script**, then **Create new script**. In the three-dot menu, select **Edit in YAML**. Paste [`empty-bin.yaml`](empty-bin.yaml) and save it with the name **Vacuum empty bin** to get the entity ID `script.vacuum_empty_bin`. It's a script because a tap does two things.
  4. Set the key's `spot` to where the vacuum should go, as x and y on its map. Roborock counts in millimeters, and the dock is usually at about 25500, 25500. A spot 2 m from the dock is 2000 away in x or y. Try a spot and adjust it. For another vacuum, delete `spot`. A tap then only sets the bin back.

  Without the counter, Stop shows instead.
- **Map.** For a vacuum with a map, like Roborock's, which Home Assistant shows as an image entity. The map above the rooms opens it, with how long ago it changed. Change `image.robot_map` under `mini_popups` and in the map key's `hidden` to the vacuum's map. Without a map, the key is hidden.
- **Maintenance.** For a vacuum with sensors for the hours its parts have left, like Roborock's. The wrench above the rooms lists them. A part says **Due** in red once its time is up. A tap shows a part's history, and holding it resets the part with the vacuum's reset button. Change the sensors and the buttons under `maintenance` in `mini_popups`, and the sensors in the wrench's color, to the vacuum's entities. Otherwise, delete `maintenance` and the wrench.
- **Passes and no-go zones.** For a vacuum that can clean a room more than once or leave out its no-go zones, like Roborock through its own commands. The two rows only store the choice. They need two helpers and a way to use them. Under [Helpers](https://my.home-assistant.io/redirect/helpers/), create a **Dropdown** helper named **Vacuum passes** with the options 1, 2 and 3, and a **Toggle** helper named **Vacuum no-go zones**. Their entity IDs are `input_select.vacuum_passes` and `input_boolean.vacuum_no_go_zones`. Then let the room buttons pass them on, e.g. with a script that sends the vacuum's command for a room. How that works depends on the vacuum's integration. Without the helpers, the two rows are hidden.

> [!TIP]
> Few vacuums can tell how full their bin is. Here the bin is a counter that goes up after every run instead. It's a guess, but once the maximum matches how many runs fill the bin, it says when to empty it about as well as a sensor would.

## Entities

The sensors are examples from Roborock. A vacuum's device page lists its sensors.

| Entity | Used for |
| --- | --- |
| `vacuum.robot` | The state as the name, the buttons, the rooms and the suction |
| `sensor.robot_battery` | The battery, which says **Charging** when the vacuum charges in its dock |
| `sensor.robot_current_room` | The room it cleans |
| `counter.vacuum_bin` | The bin, which fills with each run and turns red when full |
| `image.robot_map` | The map |
| `sensor.robot_main_brush_time_left`, `sensor.robot_side_brush_time_left`, `sensor.robot_filter_time_left`, `sensor.robot_sensor_time_left` | Maintenance: the hours left for each part |
| `button.robot_reset_main_brush_consumable`, `button.robot_reset_side_brush_consumable`, `button.robot_reset_air_filter_consumable`, `button.robot_reset_sensor_consumable` | Maintenance: the buttons that reset each part |
| `input_select.vacuum_passes`, `input_boolean.vacuum_no_go_zones` | Optional: the passes and the no-go zones |
