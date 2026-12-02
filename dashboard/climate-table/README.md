# Climate table

<img width="800" alt="The climate table with a row for each room, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/climate-table.webp">

Every room's temperature, humidity, windows and heating in one table. Arrows mark the warmest and the coldest room, and the most humid and the driest.

## Requirements

- [Get started](../../README.md#get-started), with the modules Base and Table

## Setup

1. In [`card.yaml`](card.yaml), change each row to one of the home's rooms. Give each a short name like **Living** or **Bed**, so the table fits on a phone and its columns line up. To add a room, copy a row. A room gets cells only for its sensors. Delete the window or the thermostat where a room has none.
2. The arrows compare the sensors listed in the columns `temperature` and `humidity`. List the sensors of all rows in each of their three templates.
3. Add [`card.yaml`](card.yaml) to the dashboard, as described under [Get started](../../README.md#get-started), right below the rooms header if there is one.

## Optional

- **Open and close it from the [rooms header](../rooms/README.md).** Under [Helpers](https://my.home-assistant.io/redirect/helpers/), create a **Toggle** helper named **Climate table**. Its entity ID is then `input_boolean.climate_table`. In the table's editor, open **Visibility** and select **Add condition**, then **Entity state**. Choose **Climate table** and the state **On**.

> [!TIP]
> The [climate pop-up](../climate/README.md) has this table with more columns, like the dew point and the batteries. Above the table, it shows the last day inside and outside. The [room pop-up](../room/README.md#climate) can show a single room's last day, as in the bathroom.

## Entities

| Entity | Used for |
| --- | --- |
| `sensor.living_room_temperature`, `sensor.bedroom_temperature`, `sensor.office_temperature` | The temperature with its arrows, and the dot before the name, from blue for cold to red for hot |
| `sensor.living_room_humidity`, `sensor.bedroom_humidity`, `sensor.office_humidity` | The humidity with its arrows |
| `binary_sensor.living_room_window`, `binary_sensor.bedroom_window`, `binary_sensor.office_window` | The windows, highlighted when open |
| `climate.living_room`, `climate.bedroom`, `climate.office` | The target temperature, highlighted when the thermostat heats. A tap opens the thermostat. |
| `input_boolean.climate_table` | Optional: opens and closes the table |
