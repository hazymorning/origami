# Room pop-up

One pop-up for each room, built from blocks for the room's devices: media, lights, climate and plugs. The four examples below cover the common rooms, and every block works in any of them.

[Living room](#living-room) · [Bathroom](#bathroom) · [Kitchen](#kitchen) · [Office](#office) · [Setup](#setup) · [All blocks](#optional) · [Entities](#entities)

### Living room

<img width="800" alt="The living room pop-up at midday with music on the speaker, the console, one lamp, the last day's temperature and the fan, and late in the evening at its end with four lamps on, the heating and Everything off, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/room-pop-up-living-room.webp">

A TV that plays through the speaker, a console, lamps with scenes, the last day's temperature, a fan and the heating. [`living-room.yaml`](living-room.yaml)

### Bathroom

<img width="800" alt="The bathroom pop-up at midday with a podcast on the speaker and the announcements, and late in the evening at its end with a bath, the last day's temperature and the heating on, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/room-pop-up-bathroom.webp">

Announcements on the speaker, such as that dinner's ready, and the heating for a bath. [`bathroom.yaml`](bathroom.yaml)

### Kitchen

<img width="800" alt="The kitchen pop-up at midday with tonight's dinner, music and the counter light, and late in the evening at its end with the light on by motion, the heating and the air purifier, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/room-pop-up-kitchen.webp">

Tonight's dinner on top, a light that turns on with motion, and an air purifier. [`kitchen.yaml`](kitchen.yaml)

### Office

<img width="800" alt="The office pop-up at midday with music, the computer and the monitor on and the desk's energy, and late in the evening at its end with everything off, so Done for the day rests, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/room-pop-up-office.webp">

A desk with three plugs and their energy, which **Done for the day** turns off with the lamp. [`office.yaml`](office.yaml)

## Requirements

- [Get started](../../README.md#get-started), with the modules Base, Popup, Header and Button. Media, Slider, Fan, Climate and Graph are only for the blocks that name them.

## Setup

1. Pick the example that's closest to the room.
2. Keep the blocks for the room's devices and delete the rest. The table under [All blocks](#optional) shows what each one needs.
3. Change the entities to the room's own.
4. Add the file to the dashboard, as described under [Get started](../../README.md#get-started).
5. Open the pop-up from a button whose tap action is **Navigate** to its hash, such as `#popup_living_room`, or from a [room card](../rooms/README.md).
6. For each further room, add a copy with its own `hash`, `name` and entities.

## Optional

Each block is a card or a stack of cards in the examples, and its link opens it in its file, ready to copy.

| Block | In the examples | Needs |
| --- | --- | --- |
| [Speaker](#speaker) | Every room | Media |
| [TV](#tv) | Living room | Media, and a speaker with a TV input |
| [Announcements](#announcements) | Bathroom | A text-to-speech engine |
| [Up next](#up-next) | Kitchen | An entity with a picture, such as a meal planner's dinner |
| [Lamps](#lamps) | Living room, bathroom | Slider, and a light group |
| [Lamp](#lamp) | Kitchen, office | Slider |
| [Motion](#motion) | Kitchen | An automation that turns the light on |
| [Temperature](#temperature) | Every room | A temperature sensor |
| [Graph](#graph) | Living room, bathroom | Graph |
| [Fan](#fan) | Living room | Fan, and the [fan pop-up](../fan/README.md) |
| [Thermostat](#thermostat) | Every room | Climate, and the script **Thermostat step** |
| [Plug](#plug) | Living room, kitchen, office | |
| [Energy](#energy) | Office | Graph, and plugs that measure energy |
| [Everything off](#everything-off) | Every room | |

### Media

<img width="800" alt="The living room's speaker playing at midday and its console off, and late in the evening the TV with what's cast to it and the console on, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/room-blocks-media.webp">

#### Speaker

The room's speaker, with its cover blurred behind the card. A tap opens the [music pop-up](../music/README.md). The dots open a short list with Bluetooth, which has room for more, like playlists, and they hide on a speaker without a Bluetooth source. With [Open with a speaker](../music/README.md#optional), change its `tap_action`, and the `tap_action` under `button_action`, to the lines there, so the music pop-up opens with this speaker. [Card](bathroom.yaml#L117-L180) · [Short list](bathroom.yaml#L17-L46)

#### TV

The TV card takes the speaker's place while the speaker plays the TV's sound, so change `Optical In` to the speaker's TV input. With [Google Cast](https://www.home-assistant.io/integrations/cast/), it shows what's cast to the TV. A tap opens the [TV pop-up](../tv/README.md). For a TV without a separate speaker, keep only the TV card and point its slider to the TV. [Cards](living-room.yaml#L125-L266)

#### Announcements

Chips that say a message on the speaker through `tts.speak`, such as that dinner's ready. Change the names and the messages, and `tts.google_translate_en_com` to the home's text-to-speech engine, such as [Google Translate text-to-speech](https://www.home-assistant.io/integrations/google_translate/). [Card](bathroom.yaml#L181-L237)

#### Up next

Something the room looks forward to, like tonight's dinner from a meal planner or the next episode of a series. The name shows its state and the line below the attribute under `state_content`, and its picture fills the icon and lies softly behind the card. Change `description` and `entity_picture` to the entity's own attributes. [Card](kitchen.yaml#L50-L66)

### Lights

<img width="800" alt="The living room's lamps at midday with one of five on, and late in the evening with four on after the Evening scene, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/room-blocks-lights.webp">

#### Lamps

**All** switches and dims the room's light group, its palette opens the scenes, and the arrow beside the slider a row for each lamp. The heading counts the lamps that are on. In the living room, a tap on the heading opens the [lights pop-up](../lights/README.md), and in other rooms the group's dialog, as in the bathroom. Unless the room has a light group already, open [Helpers](https://my.home-assistant.io/redirect/helpers/) and select **Create helper**, then **Group** and **Light group**, and add the room's lamps. Without scenes, delete `scenes` under `mini_popups` and the palette key. [Cards](living-room.yaml#L268-L330) · [Lamps](living-room.yaml#L47-L65) · [Scenes](living-room.yaml#L66-L121)

> [!TIP]
> The group's dialog lists each lamp with its own brightness and color, so one lamp can have its own color.

#### Lamp

One lamp as a row with a slider, and its brightness in the heading. [Cards](office.yaml#L223-L262)

#### Motion

A switch for the automation that turns the light on with motion, to turn it off while it's in the way. [Cards](kitchen.yaml#L132-L190)

### Climate

<img width="800" alt="The living room's climate at midday and late in the evening: the temperature and the humidity, the last day with the heating behind it, the fan and the thermostat, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/room-blocks-climate.webp">

#### Temperature

The heading shows the temperature and the humidity, with a dot from blue for cold to red for hot. Without a humidity sensor, delete the `name` under the temperature. Without a temperature sensor, delete the temperature under the heading's `sub_button`, and the heading stays for the cards below it. [Cards](living-room.yaml#L332-L496)

#### Graph

The last day's temperature in the colors of the dot, with the heating behind it. A tap opens the temperature's history. Without a thermostat, delete it from `entities`. [Card](living-room.yaml#L361-L384)

#### Fan

Three speeds, and a tap opens the [fan pop-up](../fan/README.md) for the same fan. The card hides while the fan is unavailable. [Card](living-room.yaml#L385-L455)

#### Thermostat

Minus and plus move the target by half a degree through a script, since Home Assistant has no action that moves a target by a step. Open [Scripts](https://my.home-assistant.io/redirect/scripts/) and select **Create script**, then **Create new script**. In the three-dot menu, select **Edit in YAML**, paste [`thermostat-step.yaml`](thermostat-step.yaml) and save it with the name **Thermostat step**. [Card](living-room.yaml#L456-L496)

### Devices

<img width="800" alt="The office desk's three plugs at midday with two on, and late in the evening with all off, each with the desk's energy as a bar for each day of the last week, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/room-blocks-devices.webp">

#### Plug

A device on a smart plug as a row with a switch, as the console, the air purifier and the desk. Several plugs share one background with Base's `join`, as on the desk, whose heading counts the ones that are on. [Card](living-room.yaml#L247-L266) · [Desk](office.yaml#L114-L221)

#### Energy

The plugs' energy as a bar for each day of the last week, added up. List each plug's energy sensor in kWh under `entity`, or just one for a single plug. [Card](office.yaml#L197-L221)

#### Everything off

Turns off everything in its list, such as the lamps and the TV, and rests while all of it is off already. The thermostat keeps its setting. Leave speakers out of the list, since some, like Sonos, can't be turned off and make it fail. In the office, it's called **Done for the day**. [Card](living-room.yaml#L498-L529)

> [!TIP]
> Base's [`words`](../../bubble_card/README.md#language) option renames a word on one card, such as `Ein: An` in German.

## Entities

<details>
<summary><b>Living room</b></summary>

<br>

| Entity | Used for |
| --- | --- |
| `media_player.living_room` | The speaker |
| `media_player.living_room_tv` | The TV |
| `media_player.living_room_tv_cast` | What's cast to the TV and its picture, from Google Cast |
| `switch.living_room_console` | The console's plug |
| `light.living_room` | The light group: **All** and the count of lamps that are on |
| `light.living_room_floor_lamp`, `light.living_room_string_lights` | The lamps under the arrow beside the slider of **All** |
| `scene.living_room_evening`, `scene.living_room_late`, `scene.living_room_night`, `scene.living_room_dinner` | The scenes under the palette on **All**. The one turned on last stays highlighted while the lamps are on. |
| `sensor.living_room_temperature`, `sensor.living_room_humidity` | The heading, and the temperature's graph |
| `fan.living_room` | The fan |
| `climate.living_room` | The thermostat, and the heating behind the graph |
| `script.thermostat_step` | The thermostat's minus and plus |

</details>

<details>
<summary><b>Bathroom</b></summary>

<br>

| Entity | Used for |
| --- | --- |
| `media_player.bathroom` | The speaker |
| `tts.google_translate_en_com` | The voice of the announcements |
| `light.bathroom` | The light group: **All** and the count of lamps that are on |
| `light.bathroom_mirror`, `light.bathroom_night_light` | The lamps under the arrow beside the slider of **All** |
| `scene.bathroom_bright`, `scene.bathroom_bath`, `scene.bathroom_night` | The scenes under the palette on **All** |
| `sensor.bathroom_temperature`, `sensor.bathroom_humidity` | The heading, and the temperature's graph |
| `climate.bathroom` | The thermostat, and the heating behind the graph |
| `script.thermostat_step` | The thermostat's minus and plus |

</details>

<details>
<summary><b>Kitchen</b></summary>

<br>

| Entity | Used for |
| --- | --- |
| `sensor.dinner_tonight` | Up next: the dish as the name, its `description` below it and its `entity_picture` |
| `media_player.kitchen` | The speaker |
| `light.kitchen` | The counter lamp |
| `automation.kitchen_motion_light` | The automation that turns the lamp on with motion |
| `sensor.kitchen_temperature`, `sensor.kitchen_humidity` | The heading |
| `climate.kitchen` | The thermostat |
| `script.thermostat_step` | The thermostat's minus and plus |
| `switch.kitchen_air_purifier` | The air purifier's plug |

</details>

<details>
<summary><b>Office</b></summary>

<br>

| Entity | Used for |
| --- | --- |
| `media_player.office` | The speaker |
| `switch.office_computer`, `switch.office_monitor`, `switch.office_printer` | The desk's plugs, which its heading counts |
| `sensor.office_computer_energy`, `sensor.office_monitor_energy`, `sensor.office_printer_energy` | The plugs' energy in kWh, which add up to the desk's bars |
| `light.office_desk_lamp` | The desk lamp |

</details>
