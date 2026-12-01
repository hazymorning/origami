# Energy

<img width="800" alt="The energy of the last week as a bar for each day, green up to 10 kWh, then amber and red, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/next/images/v3/energy.webp">

How much energy the home used today so far, and on each day of the last week. A day turns amber from 10 kWh and red from 14 kWh.

## Requirements

- [Get started](../../README.md#get-started), with the modules Base and Graph
- A sensor for the home's energy in kWh that counts up, such as an energy meter's total or a daily [utility meter](https://www.home-assistant.io/integrations/utility_meter/)

## Setup

1. In [`card.yaml`](card.yaml), change `sensor.energy_today` to the home's energy sensor.
2. Under `colors`, change 10 and 14 to the amounts that make a day high for the home.
3. Add [`card.yaml`](card.yaml) to the dashboard, as described under [Get started](../../README.md#get-started).

## Entities

| Entity | Used for |
| --- | --- |
| `sensor.energy_today` | The energy in kWh: today's as the state, and a bar for each day of the last week |
