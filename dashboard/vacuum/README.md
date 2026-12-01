# Vacuum pop-up

<img width="800" alt="The vacuum pop-up while it cleans, and docked with a full bin, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/vacuum-pop-up.webp">

Starts the vacuum for the whole home or single rooms, sets its suction and, with a little extra work, passes and no-go zones, and shows its battery, its bin, its map and the parts that need care.

## Requirements

- [Get started](../../README.md#get-started), with the modules Base, Popup, Header, Button and Tiles

## Setup

1. In [`pop-up.yaml`](pop-up.yaml), change `vacuum.robot` and `sensor.robot_battery` to the vacuum's own. Change `quiet`, `balanced`, `turbo` and `max` in the suction row to the vacuum's levels, as [States](https://my.home-assistant.io/redirect/tools_states/) lists them in `fan_speed_list`, and delete the levels it doesn't have.
2. Add [`pop-up.yaml`](pop-up.yaml) to the dashboard, as described under [Get started](../../README.md#get-started).
3. Open the pop-up from a button whose tap action is **Navigate** to `#popup_vacuum`, such as the vacuum in the [favorites](../favorites/README.md).

## Optional

- **Rooms.** For a vacuum that supports area cleaning, such as one from [Roborock](https://www.home-assistant.io/integrations/roborock/), with Home Assistant 2026.3 or later. Open [Entities](https://my.home-assistant.io/redirect/entities/) and select the vacuum, then the gear icon. Select **Map vacuum segments to areas**, choose the area of each room and select **Save**. Then change the room buttons to the home's rooms: each button's `cleaning_area_id` is the **Area ID** from the area's settings under [Areas](https://my.home-assistant.io/redirect/areas/). Without area cleaning, a room button can use the integration's own action for a room, if it has one, such as `xiaomi_miio.vacuum_clean_segment`, or the room buttons go.
- **The room it cleans.** For a vacuum with a sensor for the room it's in, such as Roborock's current room: that room's button lights up while it cleans. Change `sensor.robot_current_room` under `active` to the vacuum's sensor. The button's name or `css_class` has to be the room's name in the vacuum's app.
- **Bin.** For a vacuum that doesn't empty its bin in the dock. The bin takes the place of Stop: its key fills a little with each run and turns red when the bin is full, and a tap sends the vacuum to the spot where the bin gets emptied and sets it back to empty.
  1. Create a **Counter** helper named **Vacuum bin** under [Helpers](https://my.home-assistant.io/redirect/helpers/), so its entity ID is `counter.vacuum_bin`, and set **Maximum value** to the number of runs that fill the bin, such as 3.
  2. Open [Automations](https://my.home-assistant.io/redirect/automations/), select **Create automation**, then **Create new automation**, and in the three-dot menu **Edit in YAML**. Paste [`bin.yaml`](bin.yaml), change `vacuum.robot` to the vacuum and save it. It counts the runs.
  3. Open [Scripts](https://my.home-assistant.io/redirect/scripts/), select **Create script**, then **Create new script**, and in the three-dot menu **Edit in YAML**. Paste [`empty-bin.yaml`](empty-bin.yaml) and save it with the name **Vacuum empty bin**, so its entity ID is `script.vacuum_empty_bin`. A tap does two things, so it needs a script.
  4. Set the key's `spot` to where the vacuum should go, as x and y on its map. Roborock counts in millimeters, with the dock usually at about 25500, 25500, so a spot 2 m from the dock is 2000 away in one of them. Try a spot and adjust it. For another vacuum, delete `spot`, and a tap only sets the bin back.

  Without the counter, Stop shows instead.
- **Map.** For a vacuum with a map, such as Roborock's, which Home Assistant shows as an image entity. The map above the rooms opens it, with how long ago it changed. Change `image.robot_map` under `mini_popups` and in the map key's `hidden` to the vacuum's own. Without a map, the key stays hidden.
- **Maintenance.** For a vacuum with sensors for the hours its parts have left, such as Roborock's. The wrench above the rooms lists them, and a part says **Due** in red once its time is up. A tap shows a part's history, and holding it resets the part with the vacuum's own reset button. Change the sensors and the buttons under `maintenance` in `mini_popups`, and the sensors in the wrench's color, to the vacuum's own, or delete `maintenance` and the wrench.
- **Passes and no-go zones.** For a vacuum that can clean a room more than once or leave out its no-go zones, such as Roborock through its own commands. The two rows only keep the choice, so they need two helpers and a way to use them. Create a **Dropdown** helper named **Vacuum passes** with the options 1, 2 and 3, and a **Toggle** helper named **Vacuum no-go zones** under [Helpers](https://my.home-assistant.io/redirect/helpers/), so their entity IDs are `input_select.vacuum_passes` and `input_boolean.vacuum_no_go_zones`. Then let the room buttons pass them on, such as with a script that sends the vacuum's own command for a room. How that works depends on the vacuum's integration. Without the helpers, the two rows stay hidden.

> [!TIP]
> Few vacuums can tell how full their bin is, so the bin here is a stand-in: a counter that goes up after every run. It's a guess, but once the maximum matches how many runs fill the bin, it says when to empty it about as well as a sensor would.

## Entities

The sensors are examples from Roborock. A vacuum's device page lists its own sensors.

| Entity | Used for |
| --- | --- |
| `vacuum.robot` | The state as the name, the buttons, the rooms and the suction |
| `sensor.robot_battery` | The battery, which says **Charging** while the vacuum charges in its dock |
| `sensor.robot_current_room` | The room it cleans |
| `counter.vacuum_bin` | The bin, which fills with each run and turns red when full |
| `image.robot_map` | The map |
| `sensor.robot_main_brush_time_left`, `sensor.robot_side_brush_time_left`, `sensor.robot_filter_time_left`, `sensor.robot_sensor_time_left` | Maintenance: the hours left for each part |
| `button.robot_reset_main_brush_consumable`, `button.robot_reset_side_brush_consumable`, `button.robot_reset_air_filter_consumable`, `button.robot_reset_sensor_consumable` | Maintenance: the buttons that reset each part |
| `input_select.vacuum_passes`, `input_boolean.vacuum_no_go_zones` | Optional: the passes and the no-go zones |
