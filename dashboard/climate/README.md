# Climate pop-up

<img width="800" alt="The climate pop-up at midday with a window open for too long, and late in the evening with a humid bedroom, each with the windows, the heating, the last day inside and outside and a table of the rooms, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/climate-pop-up.webp">

Every room's climate in one place. The top line names the room that needs attention most, e.g. one that's too humid. The line below it names a window that's open when its room heats or too long for the time of year, or says when the last one closed. The table has a row for each room and scrolls sideways.

## Requirements

- [Get started](../../README.md#get-started), with the modules Base, Popup, Header, Graph and Table
- A temperature and a humidity sensor in each room

## Setup

1. Open [Helpers](https://my.home-assistant.io/redirect/helpers/) and select **Create helper**, then **Combine the state of several sensors**. Name it **Average temperature** and add each room's temperature sensor under **Input entities**. Choose **Arithmetic mean** and select **Submit**. Do the same with the humidity sensors and the name **Average humidity**.
2. In [`pop-up.yaml`](pop-up.yaml), change the rooms' entities to the home's, and `weather.home` to the home's weather entity. Each list of rooms in the templates and each row of the table has them.
3. Add [`pop-up.yaml`](pop-up.yaml) to the dashboard, as described under [Get started](../../README.md#get-started).
4. Open the pop-up from a button whose tap action is **Navigate** to `#popup_climate`.

## Optional

- **Windows.** For window contacts, the line under the top line and the table's window column, with how long ago each window opened or closed. Without them, delete `state_content` and the window cells.
- **Heating.** For thermostats, the key that turns all of them off or on, the heating behind the graph and the table's thermostat column. Without them, delete the first card's `bottom` sub-buttons, the heating in the graph's `entities` and the thermostat cells.
- **Air purifier.** For an air purifier on a plug, as in the bedroom, a cell that a tap turns on or off. Without one, delete the purifier cell.
- **Batteries.** For the thermostats' battery sensors, a column that highlights a battery at 20 % or less in red. Without them, delete the battery cells.

> [!TIP]
> The dew point comes from each room's temperature sensor and the humidity sensor whose ID ends in `_humidity` instead of `_temperature`. With other IDs, change the dew point's `replace` in the table.

> [!TIP]
> The good ranges are 19 to 25 ° and 35 to 60 %, in the first card's name and in the graph's `band`. In Fahrenheit, change 19 and 25 to 66 and 77. The [room pop-up](../room/README.md#climate) can show a single room's last day, as in the bathroom.

## Entities

| Entity | Used for |
| --- | --- |
| `sensor.average_temperature`, `sensor.average_humidity` | The helpers: inside, in the graph |
| `weather.home` | Outside, in the graph |
| `sensor.living_room_temperature`, `sensor.bedroom_temperature`, `sensor.office_temperature` | The top line, the range at its end and the table's dot, temperature and dew point |
| `sensor.living_room_humidity`, `sensor.bedroom_humidity`, `sensor.office_humidity` | The top line, the range at its end and the table's humidity and dew point |
| `binary_sensor.living_room_window`, `binary_sensor.bedroom_window`, `binary_sensor.office_window` | The line under the top line and the window column |
| `climate.living_room`, `climate.bedroom`, `climate.office` | The heating key, the heating behind the graph and the thermostat column |
| `switch.bedroom_air_purifier` | The bedroom's air purifier |
| `sensor.living_room_thermostat_battery`, `sensor.bedroom_thermostat_battery`, `sensor.office_thermostat_battery` | The thermostats' batteries |
