# Origami modules for Bubble Card

This folder holds eleven modules for [Bubble Card](https://github.com/Clooos/Bubble-Card). They give Bubble cards the frame, text styles, colors and controls of the rest of the Origami dashboard. The modules need the [Origami theme](../README.md#get-started) for its colors and sizes.

> [!NOTE]
> Long-time Bubble Card users may wonder why many cards don't use the card types made for them, like the media player card. Everything here is built to be easy to use. People at home who aren't very technical didn't get ideas like a card that doubles as a slider when it's held. They're good ideas, but they didn't work out in daily use. A card that explains itself is almost always the choice here.

<img width="800" alt="A pop-up built from the modules, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/module-popup.webp">

## Installation

[Get started](../README.md#get-started) shows how to set up Bubble Card and the modules.

## How the modules work together

Base is a global module. Bubble Card runs it first on every card, and no card has to list it. It acts only on cards that list an Origami module. A card that uses Base's options but no other Origami module has to list `origami_base`.

Base draws the frame of button and media player cards and has the helpers that the other modules need. Other modules draw separator, sub-buttons and pop-up cards, and Base adds only `animate` and `words` to them. Without Base, the other modules show an error in the card editor.

| Module | Key | Card type | Purpose |
| --- | --- | --- | --- |
| [Base](#base) | `origami_base` | button, media player, cover, climate, select, calendar, separator, sub-buttons, pop-up | The frame, text and color, plus the shared options and helpers. On cover, climate, select and calendar cards, it styles only the sub-buttons. |
| [Fan](#fan) | `origami_fan` | button | Spins the icon at the fan's speed. |
| [Climate](#climate) | `origami_climate` | button | Shows what a thermostat does. |
| [Media](#media) | `origami_media` | media player | Cards for speakers and TVs. |
| [Slider](#slider) | `origami_slider` | button with a slider, sub-buttons | Turns a card into a standalone slider, or sub-buttons into rows with names, tracks and values. |
| [Button](#button) | `origami_button` | sub-buttons, button | Rows and grids of buttons, segmented bars, tiles with labels and rows that scroll sideways. |
| [Header](#header) | `origami_header` | separator | A section header with values or a small switch. |
| [Tiles](#tiles) | `origami_tiles` | sub-buttons | Grids and lists of tiles. |
| [Table](#table) | `origami_table` | sub-buttons | Rows of cells that share their columns, like the climate table. |
| [Graph](#graph) | `origami_graph` | button | Draws the history of entities as lines, bars or states, below the content or behind it. |
| [Popup](#popup) | `origami_popup` | pop-up | Styles a pop-up's header, backdrop and close button, and opens mini pop-ups. |

> [!TIP]
> In a sections view, give button cards `rows: 1.375`, compact cards `rows: 1` and media cards with a slider at the bottom `rows: '2.2'`, also in pop-ups. Cards with Base's `vertical` option need no `rows`, and a card with `bottom_layout: rows` and `rows: auto` grows with its rows.

<details>
<summary>Color</summary>

<br>

Color mostly shows that a device is on. The icon has Home Assistant's state color, amber for a light or green for a switch. The area behind it has a tint of that color.

Base and the Tiles module use Home Assistant's rules for when an entity is on and which color it gets, with two exceptions. A paused or idle media player counts as off. A thermostat that reports its action counts as on only when it heats, cools, dries or runs its fan.

Controls are neutral. An active control is filled with `fill-active`, the text color, like a Home Assistant switch that is on. An open dropdown shows its menu without Bubble Card's ring in the accent color.

- A sub-button is filled when its entity, or the card's entity, is on and has a state color, unless it has `show_background: false`.
- A sub-button whose tap sets a value, like a speed, preset, mode, source, app, brightness or target temperature, is filled only when its entity has that value, even without `show_background`. All values that a tap sets have to match, but colors aren't compared. For a tap that targets an area or a device, the first rule applies.
- Sub-buttons that navigate, open a URL, fire a browser event or open the more-info dialog are neutral unless they have `css_class: accent`. Opening the more-info dialog is the default tap action.
- A sub-button that shows a graph's tab with `graph_tab` is filled when a graph shows that tab. See [Graph](#graph).
- On a Climate card, the plus and minus buttons are neutral. Buttons that set a mode or a preset are filled when that mode or preset is set.
- A dropdown whose options are entity IDs, like an `input_select` that picks a speaker, is a chip in the active color. It shows the chosen entity's name and the helper's icon, which `show_icon: false` hides. Its menu lists each entity's name and icon. Base's `words` option renames them, with the entity ID or the name as the key.

</details>

<details>
<summary>Depth</summary>

<br>

<img width="800" alt="A card with a tray, a tile and a switch with their shadows, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/module-depth.webp">

The card background casts a shadow, and a gray fill never does. So a control always contrasts with what's under it:

- On a card and on the page, it's a flat gray fill.
- On a tile, a tray, a switch's track or another gray fill, it has the card background and the chip shadow. In the tray on a tile, the keys are flat again.
- When it turns on, only its color changes.
- In dark mode, a control on a gray fill is one step lighter than the fill.

> [!TIP]
> For flat controls, set `tile-chip-shadow: none` in a copy of the theme, and `tile-chip-background: var(--fill-subtle)` in both of its modes. `shadow_opacity: 0` turns off one pop-up's shadow.

</details>

<a name="language"></a>
<details>
<summary>Language</summary>

<br>

The modules show Home Assistant's words for states and attributes, in the language and number format of the user's profile. When a word is too long for a card, Base uses a shorter one, e.g. Heizt for a German thermostat that heats.

Base's `words` option changes words on one card. It applies to the state line, a tile's state, a slider and `format()` in templates. A key can be the word that Home Assistant shows (`Ein`), a state (`idle`) or a value, like a source, an app or a speaker's name. Home Assistant's word is the best key, because it changes only what reads that way. `Ein: An` leaves an open door's `Offen` alone, but `on: An` would change it too. The state line that Bubble Card writes from `state_content` also uses the words, unless it's a template.

```yaml
origami_base:
  words:
    Ein: An
    idle: Auto
    optical in: TV input
    Prime Video: Prime
```

For a light, `state_content: brightness` shows the brightness instead of the state, and the word for off when the light is off.

</details>

<details>
<summary>Templates in values</summary>

<br>

The `origami_base`, `origami_header`, `origami_tiles`, `origami_table`, `origami_button` and `origami_popup` keys of a sub-button accept a value, a map from the entity's state to a value, or JavaScript in `${ }`. So do Media's `leader`, `art` and `state`, Popup's `art`, Header's `icon_color` and Button's `active` and `color`. A Media card's `name` can be Jinja or JavaScript in `${ }`, but not a map.

- `state`, `attr` and `entity` refer to the sub-button's entity, or to the card's entity if the sub-button has none.
- `states(id)` returns another entity's state. `hass` is also available.
- `name(id)` returns an entity's name, which the card's `words` option can shorten, as in a dropdown. `${name(states('input_select.speaker'))}` names the speaker that a helper selects.
- `minutesUntil(id)` returns the minutes until a time. It accepts a timer, an `input_datetime`, a sensor whose state is a time, or a time itself. A paused timer gives the minutes it has left. A time of day that has passed counts for tomorrow. Times without a time zone use Home Assistant's time zone.
- `num(value)` writes a number in the format of the user's profile, like 21,5 in German. `num(value, 1)` always shows one decimal. `num(value, 0, '%')` adds a unit in the user's language, e.g. `%`, `minute` or `hour`.
- `word(value)` returns Home Assistant's word for a state of the template's entity, as in `${word('off')}`.
- `ago(id)` returns how long ago an entity changed, like 3 days ago. `ago(id, 'last_triggered')` reads that attribute instead.
- `format(id)` returns an entity's state in Home Assistant's words, with its unit. `format(id, attribute)` does the same for an attribute.
- JavaScript runs in the browser and shows the value without delay. Jinja also works, but the server has to render it first.
- If an expression in `${ }` returns an empty value, `unavailable` or `unknown`, the whole value counts as unset and the default shows. States missing from a map also show the default.

```yaml
sub_button:
  bottom:
    - name: Timer
      entity: timer.kitchen
      origami_tiles:
        # While the timer runs, the tile counts the minutes until it ends. Otherwise, it shows Home Assistant's word for the state.
        state:
          active: ${num(minutesUntil('timer.kitchen'), 0, 'minute')}
```

</details>

## Modules

### Base

The Base module is the frame for button and media player cards. It sets the height and the styles of the icon and the text, and it makes the sub-buttons neutral.

<img width="800" alt="A regular card, a tile and two compact rows with the pill switch, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/module-base.webp">

<details>
<summary>Options and example</summary>

<br>

| Option | Default | Description |
| --- | --- | --- |
| `compact` | `false` | A slim row with no state line and no background behind the icon. |
| `toggle` | `false` | Turns each sub-button into a pill switch for its entity, or the card's entity. Give each one a tap action with `action: toggle`. |
| `group` | `false` | Shows the sub-buttons as small keys in a tray. No effect with `toggle`. |
| `tile` | `false` | A light gray card without a shadow. The icon and the sub-buttons get the card background and a shadow. |
| `frameless` | `false` | A card with no background, shadow or padding, e.g. for a large cover in a pop-up. Its content reaches the card's edges, with the same gap between all rows. The icon, the keys and the sliders have the subtle fill of a Button row's tiles. |
| `vertical` | `false` | Puts the name under the icon, on button cards. See [Name under the icon](#name-under-the-icon). |
| `large` | `false` | A larger name, as on the card at the top of a pop-up. |
| `art` | | A picture in the icon of a button card and blurred behind the card. The [kitchen](../dashboard/room/kitchen.yaml) uses it for tonight's dinner. It accepts a picture's address, a template that returns one, or a media player's entity ID, like Popup's `art`. `cover_mix` and `cover_blur` work as in Media, but here they default to `25` and `true`. When it's empty, the card shows its usual icon. |
| `animate` | `false` | The card fades in and glides to a new height. See [Fade in and glide](#fade-in-and-glide). |
| `join` | | `first`, `middle` or `last`. Cards in a vertical stack share one background and form a list. The list has the card's padding at its top and bottom, and the rows' controls are 8 px apart. A compact row's slider, its switch and the tracks of Slider's rows are all 28 px tall. This puts two rows' sliders 12 px apart. Only the outer corners are round. Each card after the first meets the card above it. |
| `hidden` | | If true, the card is hidden and leaves no gap, as with a conditional card. For example, a list of lamps can be hidden when its header is closed. It accepts a template that can read any entity. The card changes at the same moment as the cards around it. |
| `words` | | Maps a word, a state or a value to the word that the card shows. See Language above. |
| `padding` | `16px` | The space between the card's edge and its content, e.g. `20px` or `var(--ha-space-5)`. It also sets the row's height, except on a compact card. |
| `sub_button_height` | | The height of sub-buttons, sliders, the Button module's buttons and the rows of a Tiles list, e.g. `40px`. Without it, keys are as tall as the icon, sliders are 32 px (28 px in a row with a name before them) and dropdowns are 40 px (or as tall as the name and the state line in the card's main row). Bubble Card's `custom_height` on a sub-button overrides it. |
| `sub_button_text_size` | `var(--ha-font-size-s)` | The text size on sub-buttons, sliders and the labels in a Button row, e.g. `var(--ha-font-size-m)`. |

`css_class: plain` makes a sub-button neutral in every state. `css_class: accent` fills it when its entity is on, even if it navigates. Dropdowns, sliders and readouts are always neutral.

Sliders are never colored, not even for lights. Only the icon shows the state color. A slider sub-button shows Home Assistant's word for off instead of 0 % when its entity is off, and a dash when it's unavailable. A slider that only shows a value, like a sensor or a `read_only_slider`, has no mark at the end of its fill. Color sliders, e.g. `light_slider_type: hue` or `white_temp`, still have Bubble Card's colored track.

Each sub-button can have an `origami_base` key with these entries. They accept maps and templates. Base ignores the key on separator, sub-buttons and pop-up cards.

| Key | Description |
| --- | --- |
| `name` | Text in place of the sub-button's name or state. The icon still shows unless `show_icon` is `false`. |
| `icon` | The sub-button's icon. |
| `color` | The icon's color. |
| `name_color` | The text's color. |
| `on` | Fills the sub-button when true and leaves it neutral otherwise, instead of Base's rule. No effect on pill switches, on plain, dropdown, slider and readout sub-buttons, or under `vertical` without `css_class: accent`. |
| `disabled` | If true, the sub-button gets the disabled color, ignores taps and is never filled. |
| `dot` | If true, the sub-button gets the text color and a dot under its icon. This marks a control like shuffle as on, without a fill. |
| `hidden` | If true, the sub-button is hidden and leaves no gap, as with Bubble Card's `visibility`. But the template can read any entity immediately, even the group of the speaker that a helper selects. |
| `label` | A line under the sub-button's text, e.g. CPU under 12 %. The text then has the size of the card's name, and the label the size of its state line. Both end at the same edge. The sub-button has no fill, like the values on the server card. |

All keys except `on` and `label` work the same in Header, Button and Popup. On a slider with `always_visible: true`, `name` comes before the value. With `Group ·`, the slider reads Group · 20 %.

A fixed name or icon, or one in Jinja, goes in the sub-button's `name` and `icon`, which Bubble Card renders itself. These keys are for `${ }` templates, which read the states immediately, and for maps.

Bubble Card writes the state line from `state_content`. Without it, a card has no state line unless it has `button_type: state`. Climate and Media write the state line themselves, and Media also writes the name. `state_content` has no effect there, except that an empty list, `state_content: []`, hides Media's line. Bubble Card's editor writes the older `show_state` and `show_attribute` keys as `state_content`. Base and Media read both.

```yaml
# Regular card
type: custom:bubble-card
card_type: button
button_type: switch
entity: switch.coffee_machine
name: Coffee machine
icon: mdi:coffee-maker-outline
modules:
  - origami_base
sub_button:
  main:
    - icon: mdi:power
      show_background: true
      tap_action:
        action: toggle
state_content: state
rows: 1.375
```

```yaml
# Compact row with the pill switch
type: custom:bubble-card
card_type: button
button_type: switch
entity: switch.desk_power
name: Desk power
icon: mdi:desk
modules:
  - origami_base
origami_base:
  compact: true
  toggle: true
  tile: true
sub_button:
  main:
    - icon: mdi:circle
      show_background: true
      tap_action:
        action: toggle
rows: 1
```

Compact rows in a vertical stack can share one background, like the lamps in a pop-up. Give the first card `join: first`, the last one `join: last` and the ones between `join: middle`.

On a compact card, a slider sub-button with `always_visible: true` can replace the pill switch. It's as tall as the switch and as wide as a tray with three keys, and it shows no value. Bubble Card's `width` option on the sub-button sets a different width.

```yaml
# Compact row with a slider
type: custom:bubble-card
card_type: button
button_type: switch
entity: light.living_room_floor_lamp
name: Floor lamp
icon: mdi:floor-lamp
modules:
  - origami_base
origami_base:
  compact: true
  tile: true
sub_button:
  main:
    - entity: light.living_room_floor_lamp
      sub_button_type: slider
      always_visible: true
rows: 1
```

</details>

#### Controls at the end of a row

The controls at the end of a row line up from card to card. Each one ends at the card's padding. A tray with three keys is as wide as the slider of a compact card. A value between the keys, e.g. a thermostat's target, doesn't resize the tray when it changes. Only a range or another longer value makes the tray wider.

On a key with an icon and a name, like Pause, the icon is 20 px, so it never outweighs the text. The gap to the name is 8 px. An icon alone is full size.

#### Name under the icon

With `vertical: true`, the icon is at the top left with the name below it. The main sub-buttons are at the top right, at the icon's size. A single one is a square as large as the icon's tile. The bottom sub-buttons form a line of small icons and values under the name. The state line is hidden. Only sub-buttons with `css_class: accent` are filled, and `toggle` and `group` are off. The room cards use this layout with `tile: true`.

<img width="800" alt="The rooms header and four room cards, and with all rooms shown, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/rooms.webp">

A tap anywhere on the card runs the button action, and a hold runs the hold action. With `button_type: name` and no `tap_action`, this includes the icon. A sub-button with no tap, hold or double tap action passes the tap to the card. Dropdowns and sliders still work.

```yaml
type: custom:bubble-card
card_type: button
button_type: name
entity: light.living_room
name: Living
icon: mdi:sofa
modules:
  - origami_base
origami_base:
  tile: true
  vertical: true
button_action:
  tap_action:
    action: navigate
    navigation_path: '#popup_living_room'
  hold_action:
    action: more-info
sub_button:
  main:
    - icon: mdi:chevron-right
  bottom:
    - entity: sensor.climate_living_room
      icon: mdi:circle
      origami_base:
        color: ${attr.color_code ?? "transparent"}
    - entity: binary_sensor.living_room_balcony_door
      icon: mdi:window-closed-variant
      origami_base:
        icon:
          'on': mdi:window-open-variant
    - entity: sensor.climate_living_room
      show_icon: false
      origami_base:
        name: ${attr.temperature}° |
    - entity: sensor.climate_living_room
      show_icon: false
      origami_base:
        name: ${attr.humidity}%
```

A sub-button that shows only text needs `show_icon: false`. The temperature and the humidity are separate sub-buttons, so each can wrap to a new line on a narrow phone.

#### Fade in and glide

With `animate: true`, a card fades in from below when it appears, for example when a conditional card shows it. Button cards, media player cards and pop-ups also glide to their new height when their content changes. In a pop-up, each card glides when its rows change, and the pop-up glides when cards appear or disappear. Set `animate` on the pop-up and on each card. The glide uses the theme's `duration-slow`. Nothing glides when the device is set to reduce motion.

```yaml
type: custom:bubble-card
card_type: pop-up
hash: '#popup_music'
modules:
  - origami_base
  - origami_popup
origami_base:
  animate: true
```

### Fan

The Fan module spins a fan card's icon at the fan's speed, backwards when the fan runs in reverse. The icon doesn't move when the device is set to reduce motion. Base fills the power button when the fan runs. It also fills the button for the current speed. With `state_content: percentage`, the state line shows the speed, or Home Assistant's word for off when the fan is off and reports a speed of 0.

<img width="800" alt="Two fan cards, one at speed two and one that is off, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/module-fan.webp">

<details>
<summary>Example</summary>

<br>

Each speed button sets a percentage. Base fills it when the fan's percentage is within half a step of that percentage. This way the buttons work for any number of speeds, in any order.

```yaml
type: custom:bubble-card
card_type: button
button_type: switch
entity: fan.bedroom
name: Bedroom
icon: mdi:fan
modules:
  - origami_base
  - origami_fan
origami_base:
  group: true
  tile: true
sub_button:
  main:
    - icon: mdi:power
      show_background: true
      tap_action:
        action: perform-action
        perform_action: fan.toggle
        target:
          entity_id: fan.bedroom
    - name: '1'
      show_icon: false
      show_name: true
      show_background: false
      tap_action:
        action: perform-action
        perform_action: fan.set_percentage
        target:
          entity_id: fan.bedroom
        data:
          percentage: 33
    # '2' and '3' work the same way, with 66 and 100
state_content: percentage
rows: 1.375
```

</details>

### Climate

The Climate module shows what a thermostat is doing. When it heats, cools, dries or runs its fan, the state line names that action. The card then gets the color of the matching mode. Otherwise, the state line shows the action, like Idle, or the mode. The icon is muted when the thermostat is off. Thermostats without `hvac_action` count as on in every mode except off.

<img width="800" alt="Three thermostats that are heating, idle and off, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/module-climate.webp">

<details>
<summary>Example</summary>

<br>

A sub-button with `css_class: readout` shows its thermostat's target temperature, e.g. 21.5°. It shows both targets for a thermostat with a range, and a dash for one without a target.

The `icons` option maps an action or a state to an icon. A card without an `icon` shows Home Assistant's icon for each action, e.g. a flame when heating. A card with an `icon` shows that icon, and only `icons` can replace it.

```yaml
type: custom:bubble-card
card_type: button
button_type: switch
entity: climate.living_room
name: Living room
icon: mdi:thermostat
modules:
  - origami_base
  - origami_climate
origami_base:
  group: true
  tile: true
origami_climate:
  icons:
    heating: mdi:radiator
    preheating: mdi:radiator
    'off': mdi:radiator-off
sub_button:
  main:
    - icon: mdi:minus
      show_background: true
    - entity: climate.living_room
      css_class: readout
      show_icon: false
      show_name: false
      show_background: false
      state_content: temperature
    - icon: mdi:plus
      show_background: true
rows: 1.375
```

The plus and minus buttons still need actions, like a script that moves the target by half a degree.

</details>

### Media

The Media module styles media player cards. With the speaker layout, the card shows the title and artist when music plays, the source when the speaker uses an input, and the cover in the icon. With the TV layout, the state line shows what's playing, the running app or the TV's state.

<img width="800" alt="A speaker with a volume slider, a TV in TV mode and a compact speaker, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/module-media.webp">

<details>
<summary>Options and example</summary>

<br>

The Media options go under `origami_media:`.

| Option | Default | Description |
| --- | --- | --- |
| `layout` | `speaker` | `speaker`, or `tv` for a TV. With `tv`, Media doesn't change the card's icon, and the card's entity decides whether the TV is on. If that entity is unavailable or unknown, the players decide. |
| `players` | | Other media players for the same device, like a Cast or Music Assistant player. They come before the card's entity, because they report a new song immediately and a polled speaker seconds later. The title, artist and picture come from the first player that plays, then the first that is paused, then the card's entity. With the speaker on an input, or with the TV off, the card shows only its entity. Stream addresses and file paths don't count as titles. The app's name comes from the card's entity, or else from the first player that reports one. Accepts a template, also in each entry of a list. |
| `collapse` | `false` | Hides the bottom sub-buttons when the speaker plays nothing and uses no input, or when the TV is off. |
| `solid_controls` | `false` | Fills Bubble Card's play and pause button when media plays, and its power button when the device is on. No effect on sub-buttons. |
| `leader` | | The group leader's entity ID, for integrations without `group_members`. Accepts a template. A card for a stand-in entity, like a universal media player, can name the real speaker here to show its music, source and group. |
| `art` | | The cover's address, for integrations that report no picture. Accepts a template. In it, `entity` is the speaker whose music the card shows, the leader for a group member. |
| `ignore_art` | | Pictures whose address contains one of these entries are never shown. A list, or one line with commas. |
| `inputs` | | More source names that count as inputs. Bluetooth, optical, HDMI, line in, AUX and similar names already count, also with a number, as in HDMI 1. Short names like TV, CD and FM count only as the whole name, so a station called FM4 isn't an input. |
| `icons` | | Maps a state or an input to an icon. The keys can be `playing`, `paused`, `idle`, `on`, `off`, `unavailable`, `bluetooth`, `tv` or `line`. A player that is on but reports nothing else uses `on`. Without an entry, Media doesn't change the card's icon. |
| `keep_name` | `false` | With the speaker layout, the name line always shows the card's name, and the state line shows the title and artist when music plays. |
| `state` | | Replaces the module's state line when it has a value. Accepts a template. A value that repeats the name hides the state line, so a template can leave a single line like Nothing playing. |
| `badge` | `false` | Marks the group leader with a crown and its members with a link on the icon. |
| `icon_color` | | Maps the same keys as `icons` to an icon color, which shows when there's no cover. A key with a color also makes the icon's background neutral. |
| `cover` | `icon` | Where the cover shows: `icon` in the icon, `above` as a large square above the name, `only` as that square with nothing else on the card, or `background` filling the card. `background` combines with `icon` or `above` in a list, as in `[background, icon]`. Also accepts a map from the state or a template, as shown below. |
| `cover_mix` | `25` | How strongly the cover shows when it fills the card, in percent. The card's color makes up the rest. |
| `cover_blur` | `false` | Blurs the cover when it fills the card, leaving only its colors. |

Groups come from Home Assistant's `group_members` attribute, which lists the leader first. A group member shows its leader's music. A cover from `art` shows even without a title. Base's `words` option can rename an input. For a slim row, use Base's `compact` option.

```yaml
type: custom:bubble-card
card_type: media-player
button_type: state
entity: media_player.living_room
name: Living room
icon: mdi:speaker
modules:
  - origami_base
  - origami_media
origami_base:
  group: true
hide:
  power_button: true
  previous_button: true
  next_button: true
  volume_button: true
  play_pause_button: true
sub_button:
  main:
    - icon: mdi:pause
      show_background: true
      tap_action:
        action: perform-action
        perform_action: media_player.media_play_pause
        target:
          entity_id: media_player.living_room
    - icon: mdi:skip-next
      show_background: false
      tap_action:
        action: perform-action
        perform_action: media_player.media_next_track
        target:
          entity_id: media_player.living_room
  bottom:
    - entity: media_player.living_room
      sub_button_type: slider
      always_visible: true
rows: '2.2'
```

```yaml
# Icons for what the speaker does
origami_media:
  icons:
    'off': mdi:speaker-off
    bluetooth: mdi:speaker-bluetooth
    tv: mdi:television-speaker
```

```yaml
# TV layout, with a Cast player for the title and the picture
origami_media:
  layout: tv
  players:
    - media_player.living_room_tv_cast
```

```yaml
# Compact row, like the kitchen speaker in the picture
origami_base:
  tile: true
  compact: true
rows: 1
```

Some integrations report groups or covers in separate sensors. The `leader` and `art` options can read them with a template.

```yaml
origami_media:
  leader: "${states('sensor.living_room_grouped') === 'on' ? states('sensor.living_room_group_leader') : ''}"
  art: "${hass.states['sensor.living_room_now_playing']?.attributes?.entity_picture}"
```

A `leader` template returns nothing outside a group, because a speaker named as its own leader counts as a group leader.

#### Cover above the name

With `cover: above`, the cover is a square above the name, as wide as the card's content. It's the card's icon, enlarged. A tap on it does the same as a tap on the icon, and it shows even with `show_icon: false`. Without a cover, the square shows the card's icon. With Base's `frameless` option, the card has no background or padding, and the cover is as wide as the card.

`cover` also accepts a map from the card's state or a template. In this example, the cover is large when music plays or is paused, and in the icon otherwise. With Base's `animate` option, the card glides between the two heights.

```yaml
origami_base:
  animate: true
origami_media:
  cover:
    playing: above
    paused: above
```

With `cover: only`, the card shows only the square inside its padding, without the name, keys or rows below. A template can switch between `above` and `only`. This way, a pop-up shows the cover in every view, and another view can replace the controls below it:

```yaml
origami_media:
  cover: "${states('input_select.music_view') === 'Music' ? 'above' : 'only'}"
```

#### Cover as background

With `cover: background`, the cover fills the card, mixed with the card's color by `cover_mix`. At the default of 25 %, the text is readable on a busy cover. Slider tracks and keys with a background are mostly in the card's color. The cover shows in the icon only if the list also names `icon`. A template returns the places as words, like `background icon`. In this example, a dropdown at the top right picks the speaker:

```yaml
show_icon: false
origami_base:
  words:
    media_player.living_room: Living
origami_media:
  cover: background
sub_button:
  main:
    - entity: input_select.speaker
      sub_button_type: select
      icon: mdi:speaker
```

Because the dropdown's options are the speakers' entity IDs, it shows as a chip with a small speaker and the chosen speaker's name, as described under Color in [How the modules work together](#how-the-modules-work-together).

#### Play row

A bottom sub-button with `css_class: play` is a large play key, and its group becomes a play row. With a large cover above the name, the play key's fill is 64 px, one step up from the 40 px keys beside it, and its ring is 80 px. With a smaller cover, the play key is one step smaller, with a 52 px fill and a 64 px ring. Its size changes along with `cover`. The other keys are small and in the secondary text color, and each one reacts to taps on at least a 40 px square. A ring around the play key shows how far the track has played. It uses a player in `players` that plays or pauses along with the card's music and reports a length. Otherwise, it uses the player whose music the card shows, or the speaker. A player that has lost track of the music is skipped. Its position doesn't move during playback or runs past the end of the track, or it plays another title. Radio and inputs have no length and show no ring. When the play key's `visibility` hides it, the whole row is hidden. With a play key, the card also shows the title and artist when the music is paused.

Base never fills the keys of a play row. Its `dot` key marks a key that is on, like shuffle, and its `disabled` key a key that can't work. A disabled play key is grayed out, so the play row can show even when nothing plays, and the card's height doesn't change. A main sub-button with `css_class: members` shows how many speakers play in the group, including the leader. With `bottom_layout: rows` under `sub_button` and `rows: auto`, each bottom group is a separate row. A tap sends fixed data, so shuffle and repeat need scripts that switch them. The scripts are below the card.

```yaml
# The music card of a pop-up, with a play row and a volume row
type: custom:bubble-card
card_type: media-player
button_type: state
entity: media_player.living_room
name: Living room
modules:
  - origami_base
  - origami_media
hide:
  power_button: true
  previous_button: true
  next_button: true
  volume_button: true
  play_pause_button: true
rows: auto
sub_button:
  bottom_layout: rows
  main:
    - icon: mdi:speaker-multiple
      css_class: members
      show_name: true
      show_background: true
  bottom:
    - name: Playback
      group:
        - icon: mdi:shuffle-variant
          entity: media_player.living_room
          origami_base:
            dot: "${attr.shuffle === true}"
          tap_action:
            action: perform-action
            perform_action: script.living_room_shuffle
        - icon: mdi:skip-previous
          tap_action:
            action: perform-action
            perform_action: media_player.media_previous_track
            target:
              entity_id: media_player.living_room
        - icon: mdi:play
          css_class: play
          entity: media_player.living_room
          origami_base:
            icon: "${state === 'playing' ? 'mdi:pause' : ''}"
          tap_action:
            action: perform-action
            perform_action: media_player.media_play_pause
            target:
              entity_id: media_player.living_room
          visibility:
            - condition: state
              entity: media_player.living_room
              state:
                - playing
                - paused
        - icon: mdi:skip-next
          tap_action:
            action: perform-action
            perform_action: media_player.media_next_track
            target:
              entity_id: media_player.living_room
        - icon: mdi:repeat
          entity: media_player.living_room
          origami_base:
            dot: "${['all', 'one'].includes(attr.repeat)}"
          tap_action:
            action: perform-action
            perform_action: script.living_room_repeat
    - name: Volume
      group:
        - entity: media_player.living_room
          sub_button_type: slider
          always_visible: true
```

```yaml
# Scripts for the shuffle and repeat keys, in scripts.yaml
living_room_shuffle:
  sequence:
    - action: media_player.shuffle_set
      target:
        entity_id: media_player.living_room
      data:
        shuffle: "{{ not state_attr('media_player.living_room', 'shuffle') }}"
living_room_repeat:
  sequence:
    - action: media_player.repeat_set
      target:
        entity_id: media_player.living_room
      data:
        repeat: "{{ {'off': 'all', 'all': 'one'}.get(state_attr('media_player.living_room', 'repeat'), 'off') }}"
```

</details>

### Slider

The Slider module turns a slider button card into a standalone slider without icon or state, and it works with Base. On a sub-buttons card, slider sub-buttons become rows with a name, a track and a value. The name fills the first half of a row and the track the second. A row's track is 28 px tall, lower than a key, and rows are 12 px apart. A row's name has the size and weight of a name in a list. Row tracks have no grip that could run into the value. Every track has the subtle fill of a Button row's tiles. Values are inside their tracks, in medium weight.

<img width="800" alt="A subwoofer level slider and a fan speed slider, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/module-slider.webp">

<details>
<summary>Example</summary>

<br>

```yaml
type: custom:bubble-card
card_type: button
button_type: slider
entity: number.subwoofer_level
show_name: false
show_state: false
show_icon: false
slider_value_position: right
tap_action:
  action: none
modules:
  - origami_base
  - origami_slider
rows: 1
```

Use `slider_value_position: hidden` to hide the number. When the entity is off, the value is Home Assistant's word for off, and a dash when it's unavailable.

With `show_name: true`, the card's name comes before the value, as in Group · 30 %. The name can be a template. If it returns nothing, only the value shows. The main sub-buttons are keys after the track, as tall as the track and with its background. A tap on a key never moves the slider. This volume slider for a group of speakers has a key that switches to a view with each speaker's volume. The key shows only when the speaker plays in a group:

```yaml
type: custom:bubble-card
card_type: button
button_type: slider
entity: number.group_volume
name: "${(hass.states['media_player.living_room']?.attributes?.group_members?.length ?? 0) > 1 ? 'Group ·' : ''}"
show_name: true
show_state: false
show_icon: false
slider_value_position: right
tap_action:
  action: none
modules:
  - origami_base
  - origami_slider
sub_button:
  main:
    - icon: mdi:chevron-down
      show_background: true
      origami_base:
        hidden: "${(hass.states['media_player.living_room']?.attributes?.group_members?.length ?? 0) <= 1}"
      tap_action:
        action: perform-action
        perform_action: input_select.select_option
        target:
          entity_id: input_select.music_view
        data:
          option: Volume
```

`master: true` under `origami_slider` is for a slider that sets a whole group, like one for all lamps above a row for each lamp. It's one step taller, with the name at the start of the track and the value at the end. It has no grip that could run into either of them:

```yaml
type: custom:bubble-card
card_type: button
button_type: slider
entity: light.living_room
name: All lamps
show_name: true
show_state: false
show_icon: false
tap_action:
  action: none
modules:
  - origami_base
  - origami_slider
origami_slider:
  master: true
```

On a sub-buttons card, a slider sub-button needs `always_visible: true` to become a row. A name wider than its half scrolls. For a sensor without a percentage, Bubble Card's `min_value` and `max_value` set the ends of the track.

```yaml
type: custom:bubble-card
card_type: sub-buttons
modules:
  - origami_slider
sub_button:
  main: []
  bottom:
    - entity: media_player.living_room
      name: Living
      sub_button_type: slider
      always_visible: true
    - entity: media_player.office
      name: Office
      sub_button_type: slider
      always_visible: true
```

A regular sub-button with an entity is a row whose track is filled when the entity is on. Give it `tap_action` with `action: toggle` to switch it with a tap. A slider with `light_slider_type: white_temp` or `hue` shows no value.

The tracks of cards with the same width line up, as in a pop-up with one card per room. This card lists the lamps of a living room, like the mini pop-up of a room pop-up:

```yaml
type: custom:bubble-card
card_type: sub-buttons
modules:
  - origami_slider
sub_button:
  main: []
  bottom:
    - entity: light.living_room_floor_lamp
      name: Floor lamp
      sub_button_type: slider
      always_visible: true
    - entity: light.living_room_tv
      name: TV light
      sub_button_type: slider
      always_visible: true
    - entity: switch.living_room_candles
      name: Candles
      show_icon: false
      show_state: true
      tap_action:
        action: toggle
```

</details>

### Button

The Button module creates rows and grids of buttons on a sub-buttons card and styles the bottom sub-buttons of a button card the same way. Put every button under `sub_button: bottom`, with `show_name: true` where the name should show. Buttons can also form segmented bars or a row that scrolls sideways, as in the [TV pop-up](../dashboard/tv/README.md).

<img width="800" alt="Scenes with the active scene highlighted, two toggles and a plain text button, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/module-button.webp">

<details>
<summary>Options and example</summary>

<br>

| Option | Default | Description |
| --- | --- | --- |
| `background` | `true` | The buttons have a fill. With `false`, they are plain text. |
| `columns` | `0` | `0` sizes the buttons to their text, and `1` to `6` make an even grid. |
| `align` | `start` | Places the buttons at the `start`, `center` or `end` of the row. |
| `active` | | Highlights the buttons whose name, `css_class` or tap target matches. Accepts text, a map from the card entity's state, Jinja or JavaScript in `${ }`. Commas separate several values. |
| `active_style` | `lamp` | `lamp` tints the active button in the lamp color, and `toggle` fills it. |
| `color` | `var(--lamp-color)` | The lamp color. A button whose `entity` is on uses that entity's state color. |
| `muted` | `false` | Dims the text and icons. |
| `icon_size` | `var(--icon-size-2xs)` | The icon size. |
| `padding` | `0` | The space around the buttons. |
| `segmented` | `false` | `true` joins the buttons of each group into a bar and fills the active segment. All segments share one row, with equal widths. They're taller, with bold labels, and ignore `background`, `align`, `columns`, `active_style` and `scroll`. Group names instead of `true` turn only those groups into small switches. These work in any row and fill their active segment the same way. |
| `chips` | `false` | The buttons are chips, as tall as the chips in a header. The label is in the text color and the icon in the secondary color. A larger icon makes them taller without changing the space around it. `sub_button_height` can make them taller but never lower. Active chips have a bold label. |
| `pending` | `false` | After a tap, a button shows the look it's about to get, faded and ignoring taps, until its state changes or 10 seconds pass. Only buttons whose look can change do this, never segments or buttons that only open something. A `pending` key on a button decides for that button. |
| `label_size` | `large` | The size of segment labels. `large` is for short figures, `normal` for words. |
| `scroll` | `false` | The buttons form one row that scrolls sideways, and `columns` has no effect. The row reaches past the card to the screen's edge. The card is as tall as its buttons, and the row extends past it only at the sides, so a scrolling pop-up ends right below it. |
| `labels` | `inside` | `below` makes each button a large icon field with its name under it, as for scenes. Icons are larger unless `icon_size` is set. A field without a name is a square. |
| `field_size` | `var(--tile-size-lg)` | The size of the icon fields with `labels: below`, e.g. `76px`. It also sets the field of a stacked button, which is 64 px by default. |
| `outline` | | Accepts the same values as `active`. Matching buttons that aren't active get a ring, like a suggested scene. |
| `start` | | Same values as `active`. The row starts with the matching button, and the buttons before it move to the end. |

```yaml
type: custom:bubble-card
card_type: sub-buttons
modules:
  - origami_base
  - origami_button
origami_button:
  columns: 2
  active: "{{ states('sensor.living_room_scene') }}"
sub_button:
  main: []
  bottom:
    - name: Evening
      icon: mdi:weather-sunset-down
      show_name: true
      tap_action:
        action: perform-action
        perform_action: scene.turn_on
        target:
          entity_id: scene.living_room_evening
    - name: Late
      icon: mdi:weather-night-partly-cloudy
      show_name: true
      tap_action:
        action: perform-action
        perform_action: scene.turn_on
        target:
          entity_id: scene.living_room_late
    # Night and Dinner work the same way
```

`sensor.living_room_scene` holds the active scene's name. Matching ignores case and also accepts Bubble Card's class names, so `good-night` matches a button named Good night. An entity ID matches the button whose tap targets it. A name that is a template never matches.

On a button card, Button styles only the bottom sub-buttons. Give the card `rows: auto` and `bottom_layout: rows` under `sub_button` to make it grow with its buttons. This room card starts its scenes with the one for the time of day, which gets a ring when another scene is active:

```yaml
type: custom:bubble-card
card_type: button
button_type: state
entity: light.living_room
name: Living room
show_icon: false
state_content: brightness
modules:
  - origami_button
origami_base:
  large: true
origami_button:
  labels: below
  scroll: true
  active: "{{ states('sensor.living_room_scene') }}"
  outline: "${new Date().getHours() < 17 ? 'Morning' : 'Evening'}"
  start: "${new Date().getHours() < 17 ? 'Morning' : 'Evening'}"
rows: auto
sub_button:
  bottom_layout: rows
  main:
    - icon: mdi:power
      show_background: true
      tap_action:
        action: toggle
  bottom:
    - name: Scenes
      group:
        - name: Morning
          icon: mdi:weather-sunset-up
          show_name: true
          tap_action:
            action: perform-action
            perform_action: scene.turn_on
            target:
              entity_id: scene.living_room_morning
        - name: Evening
          icon: mdi:weather-sunset-down
          show_name: true
          tap_action:
            action: perform-action
            perform_action: scene.turn_on
            target:
              entity_id: scene.living_room_evening
        # Night and Dinner work the same way
```

A button is also highlighted when its entity has the value its tap sets, as the TV pop-up's **TV** button does. A button whose `entity` is on and has a state color is highlighted, unless it has `show_background: false` or `css_class: plain`, or opens something without `css_class: accent`.

Each button can have an `origami_button` key with `name`, `icon`, `color`, `name_color` and `background`, as in Header, and Base's `on`, `disabled` and `dot`. `on` decides whether the button is highlighted, e.g. for a button that opens a pop-up, which is otherwise never highlighted. It has no effect with `css_class: plain` or `disabled`. `color` is the icon's color, and the lamp color when the button is highlighted. `background` applies when the button isn't highlighted. It can give each playlist in a row a different tint:

```yaml
- name: Chill
  icon: mdi:waves
  show_name: true
  origami_button:
    color: var(--media-color)
    background: var(--tint)
```

With `content_layout: icon-top` or `icon-bottom`, a button is a box like a tile, with its icon in a field above or below its name, as for the scenes in the [lights pop-up](../dashboard/lights/README.md) and the [favorites](../dashboard/favorites/README.md). The field has 12 px of the box around it. The name is 14 px below the field, and the last line ends 18 px above the box's edge. The boxes in a row share one width. A box's name is bold, as on a tile. When a box is highlighted, its fill doesn't change. Its field is tinted in the button's lamp color instead, as a lit tile's icon is. A field with a picture or colors doesn't change either. In that case, a small dot in the lamp color before the line under the name marks the box, as on a room card. With `background: false`, the box and the field have no fill.

A button's `order` key moves it in the row, and `-1` moves it to the front. A map from its state moves it only in those states. Two more keys work in a box or with `labels: below`. `field` shows a picture or colors in the field instead of the icon, e.g. a recipe photo. `label` adds a second line under the name. A gradient needs quotes, because YAML reads `#` as the start of a comment:

```yaml
- name: Night
  icon: mdi:weather-night
  show_name: true
  content_layout: icon-top
  origami_button:
    field: 'linear-gradient(135deg, #353a4e, #606883 55%, #8f6a55)'
    label: 10 %
```

A button with only an icon is a square, except in a grid or a bar. Base's `sub_button_height` and `sub_button_text_size` set the buttons' height and label size, as for these chips under a music card:

```yaml
origami_base:
  sub_button_height: var(--control-height-list)
  sub_button_text_size: var(--ha-font-size-m)
origami_button:
  chips: true
  scroll: true
  icon_size: var(--icon-size-s)
```

With `segmented: true`, each group under `sub_button: bottom` is one bar. Buttons outside a group form one bar each when the card also has groups, and a shared bar when it has none.

A button with `css_class: divider` is a short line that shows when its group shows. This row of chips has a divider and a small switch for two speakers. A segment is highlighted when the speaker helper has its option:

```yaml
type: custom:bubble-card
card_type: sub-buttons
modules:
  - origami_button
origami_button:
  scroll: true
  chips: true
  segmented: Speaker
  active_style: toggle
  icon_size: var(--icon-size-xs)
sub_button:
  main: []
  bottom:
    - name: Source
      group:
        - name: Bluetooth
          icon: mdi:bluetooth
          show_name: true
          tap_action:
            action: perform-action
            perform_action: media_player.select_source
            target:
              entity_id: media_player.living_room
            data:
              source: Bluetooth
        - css_class: divider
    - name: Speaker
      group:
        - name: Living
          show_name: true
          tap_action:
            action: perform-action
            perform_action: input_select.select_option
            target:
              entity_id: input_select.selected_speaker
            data:
              option: media_player.living_room
        - name: Office
          show_name: true
          tap_action:
            action: perform-action
            perform_action: input_select.select_option
            target:
              entity_id: input_select.selected_speaker
            data:
              option: media_player.office
```

</details>

### Header

The Header module turns a separator card into a section header. The card's name is the title, and its sub-buttons are values beside or above it. It's not related to the Origami Header card from the dashboard setup.

<img width="800" alt="Headers with text, a colored dot and chips, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/module-header.webp">

<details>
<summary>Options and example</summary>

<br>

| Option | Default | Description |
| --- | --- | --- |
| `value_style` | `text` | `text`, `chip`, `switch` or `tabs`. `switch` joins the values into one small switch. `tabs` shows plain words, as `text` does, with the chosen one bold and in the title's color. With `chip`, a sub-button with `show_background: false` is a plain value. |
| `weight` | `bold` | The values' font weight: `bold`, `medium` or `regular`. With the Origami theme, `medium` looks like `regular`. |
| `icon_color` | | The icon color of plain values: a color, Jinja or JavaScript in `${ }`. |
| `icon_size` | `var(--icon-size-xs)` | The icon size of plain values. Chips use `--icon-size-2xs`. For a small dot, use `var(--dot-size)`. |
| `size` | `normal` | `large` makes the title as large as a pop-up's, with less space above and none below. |
| `title_action` | `false` | A tap anywhere on the header runs the first value's tap action. |
| `value_size` | `var(--ha-font-size-m)` | The text size of the values. |
| `value_max_width` | | The values' maximum width, e.g. `50%`. Longer values end with an ellipsis. Set `scrolling_effect: false` on these sub-buttons, or Bubble Card scrolls them. |
| `scroll` | `false` | The values scroll sideways, up to the edge of a pop-up. |
| `value_position` | `beside` | `above` puts the values in a small line above the title. |

Each sub-button can have an `origami_header` key with `name`, `icon`, `color` for the icon, `name_color` for the text and `background` for the chip. Without `color` or `icon_color`, the icon has the text's color. `background: var(--tint)` tints a chip in the value's color.

```yaml
type: custom:bubble-card
card_type: separator
name: Rooms
modules:
  - origami_base
  - origami_header
origami_header:
  value_style: chip
  icon_size: var(--icon-size-l)
sub_button:
  main:
    - name: Temperature
      entity: sensor.climate_home
      icon: mdi:thermometer
      origami_header:
        name: ${attr.temperature_average}°
    - name: Windows
      entity: sensor.climate_home
      icon: mdi:window-closed-variant
      state_content: windows_open
      origami_header:
        icon: "${attr.windows_open > 0 ? 'mdi:window-open-variant' : ''}"
        color: "${attr.windows_open > 0 ? 'var(--state-binary_sensor-window-on-color)' : 'var(--secondary-text-color)'}"
        name_color: "${attr.windows_open > 0 ? 'var(--state-binary_sensor-window-on-color)' : 'var(--secondary-text-color)'}"
        background: "${attr.windows_open > 0 ? 'var(--tint)' : ''}"
    - name: Table
      entity: input_boolean.room_climate_card
      icon: mdi:chevron-down
      show_background: false
      origami_header:
        icon:
          'on': mdi:chevron-up
      tap_action:
        action: toggle
```

On a switch and on chips, a value is filled with `fill-active` when its entity has the value its tap sets. If the value has an `on` key, that key decides. In tabs, the value is bold instead. A value that shows a graph's tab is chosen when the graph shows that tab. In a switch, the chosen value also has the chip shadow, as described under Depth in [How the modules work together](#how-the-modules-work-together). In a scrolling row, the chosen chip scrolls into view. This switch chooses what the lamp list shows:

```yaml
type: custom:bubble-card
card_type: separator
name: Lamps
modules:
  - origami_header
origami_header:
  value_style: switch
sub_button:
  main:
    - icon: mdi:brightness-5
      tap_action:
        action: perform-action
        perform_action: input_select.select_option
        target:
          entity_id: input_select.lamp_view
        data:
          option: Brightness
    - icon: mdi:palette-outline
      tap_action:
        action: perform-action
        perform_action: input_select.select_option
        target:
          entity_id: input_select.lamp_view
        data:
          option: Color
```

With `value_position: above`, the header fills the height of its place, like a grid cell, and centers its two lines. If a value's `name` template is empty, e.g. for a calendar without upcoming events, it leaves no line.

The card's `name` can be a template. JavaScript in `${ }` shows immediately. Jinja in `{{ }}` leaves the title empty until Home Assistant answers. This example writes the greeting with a capital first letter:

```yaml
type: custom:bubble-card
card_type: separator
name: "${(s => s.charAt(0).toUpperCase() + s.slice(1))(states('sensor.greetings'))}"
modules:
  - origami_base
  - origami_header
origami_header:
  value_position: above
  value_size: var(--ha-font-size-s)
  value_max_width: 100px
sub_button:
  main:
    - entity: calendar.household
      show_icon: false
      origami_header:
        name: ${attr.message}
      tap_action:
        action: none
```

The header sets its height itself and needs no `grid_options`. In a pop-up, Popup's `gap` option sets its spacing. Only its sub-buttons have tap actions.

</details>

### Tiles

The Tiles module turns a sub-buttons card into a grid of tiles, a row of tiles that scrolls sideways, or a list. Each tile has an icon, a name and a state line. Bubble Card's visibility conditions decide when a tile shows.

<img width="800" alt="A grid of tiles with the timer and the vacuum sorted to the front, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/module-tiles.webp">

<details>
<summary>Options and example</summary>

<br>

On the card, `origami_tiles: layout` is `grid` (the default) or `list`. A grid has 1 to 6 `columns`, 2 by default. With `scroll: true`, it's one row that scrolls sideways to the screen's edge, and each tile is twice as wide as it is tall. A list has the card options `slim`, `dividers`, `sign`, `pending` and `background`. All other keys go under each tile's `origami_tiles` key.

| Key | Default | Description |
| --- | --- | --- |
| `name` | The sub-button's name, or the entity's name | The tile's name. |
| `state` | The state in Home Assistant's words | The state line. Without it, the tile shows the sub-button's `state_content`, or else the entity's state. Write an attribute as `state_content: brightness`, because Bubble Card's editor removes an `attribute` key. Times show as relative times. As in Bubble Card, a speed, brightness or position of 0 is left out, and so is the speed or brightness of an off fan or light. |
| `color` | The state color while the entity is on | The icon's color. A map, like `'on': var(--blue-color)`, applies only in the states it lists. |
| `order` | | The tile's position. `-1` puts it at the front. |
| `image` | | A picture instead of the icon. |
| `image_size` | `cover` | The picture's size. `230%` shows only its middle. |
| `name_color` | | The name's color. |
| `state_color` | | The state's color. |
| `sign` | Set by the tap action | In a list, the sign at the row's end: `open`, `run`, `switch`, `check` or `none`. `add` goes in the icon's place. It wins over the card's `sign`. |
| `on` | The entity's state | In a list, whether the row's switch is on or its check shows, e.g. a template that reads whether a speaker is in a group. |
| `pending` | The card's `pending` | In a list, whether the row shows its next sign after a tap. |

```yaml
type: custom:bubble-card
card_type: sub-buttons
modules:
  - origami_base
  - origami_tiles
grid_options:
  columns: full
  rows: auto
sub_button:
  bottom:
    - name: Vacuum
      entity: vacuum.robot
      icon: mdi:robot-vacuum
      force_icon: true
      origami_tiles:
        # While the vacuum is cleaning, the progress replaces the name
        name: >-
          ${(p => ['docked', 'returning'].includes(state) || p >= 99 ? 'Vacuum'
          : Number.isNaN(p) ? '' : p < 0 ? 'Error'
          : num(p, 0, '%'))(Math.round(states('number.robot_cleaning_progress')))}
        state:
          docked: ${word('off')}
          cleaning: Vacuum
        order:
          cleaning: -1
    - name: Music
      entity: media_player.bedroom
      icon: mdi:speaker
      origami_tiles:
        # The cover in place of the icon, while the speaker plays
        image: ${attr.entity_picture}
      visibility:
        - condition: state
          entity: media_player.bedroom
          state: playing
```

A tile whose entity is unavailable is dimmed. More tile examples are in the [favorites](../dashboard/favorites/tiles.yaml).

#### List

With `layout: list`, each sub-button is a row in one list, as in a settings app. The whole row is the tap target. A sign at its end shows what a tap does:

- A row that opens something, like a pop-up or the more-info dialog, shows a chevron.
- A row that toggles its entity, e.g. with `action: toggle` or `input_boolean.toggle`, shows a switch. It's filled when the entity is on.
- A row that runs a script, a scene or another action shows a play sign. With `script.toggle`, it shows a stop sign while the script runs. So does a row with `action: toggle` and `sign: run` when its entity is on.

A row's `sign` key sets a different sign, e.g. `open` for a script that opens a pop-up. Two rows with opposite visibility conditions can share one place, as the two TV rows below do. One turns the TV on, and the other opens the TV pop-up.

With `pending: true`, a tapped row with a switch, a check or a plus shows the sign it's about to get. It's faded and can't be tapped until its state changes or 10 seconds pass. A row's `pending` key decides for that row.

```yaml
type: custom:bubble-card
card_type: sub-buttons
modules:
  - origami_base
  - origami_tiles
origami_tiles:
  layout: list
sub_button:
  bottom:
    - entity: script.movie_night
      name: Movie night
      icon: mdi:movie-open-outline
      origami_tiles:
        state:
          'on': Running
          'off': Last run ${ago('script.movie_night', 'last_triggered')}
      tap_action:
        action: perform-action
        perform_action: script.toggle
        target:
          entity_id: script.movie_night
    - entity: timer.kitchen
      name: Timer
      icon: mdi:timer-outline
      origami_tiles:
        color:
          active: var(--amber-color)
        state:
          active: ${num(minutesUntil('timer.kitchen'), 0, 'minute')} left
      tap_action:
        action: more-info
    # While the TV is off, the row turns it on. Once it is on, the row opens the TV pop-up.
    - entity: media_player.living_room_tv
      name: TV
      icon: mdi:television
      tap_action:
        action: perform-action
        perform_action: media_player.turn_on
        target:
          entity_id: media_player.living_room_tv
      visibility:
        - condition: state
          entity: media_player.living_room_tv
          state: ['off', standby, unavailable, unknown]
    - entity: media_player.living_room_tv
      name: TV
      icon: mdi:television
      state_content: app_name
      tap_action:
        action: navigate
        navigation_path: '#popup_tv'
      visibility:
        - condition: state
          entity: media_player.living_room_tv
          state_not: ['off', standby, unavailable, unknown]
```

A row without an entity can get a state line from its `state` key.

#### Slim list

With `slim: true`, a list has one-line rows for facts and settings, with a small icon and the state at the row's end. The rows are as tall as the one-line rows in Home Assistant's lists. Base's `sub_button_height` sets a different height, e.g. `44px` for a list in a mini pop-up. The name gets at least 40 % of the row, or less if it's shorter. Long text ends with an ellipsis.

`dividers: true` draws a straight line between the rows of a list, across the rows' content. The rows are then in YAML order, and `order` has no effect.

The card's `sign` option sets the sign of every row that has no `sign` key, e.g. `none` for facts whose tap only opens their details.

```yaml
type: custom:bubble-card
card_type: sub-buttons
modules:
  - origami_base
  - origami_tiles
origami_tiles:
  layout: list
  slim: true
  dividers: true
  sign: none
sub_button:
  bottom:
    - entity: sensor.system_monitor_last_boot
      name: Last restart
      icon: mdi:timer-outline
    - entity: sensor.system_monitor_processor_use
      name: Processor
      icon: mdi:cpu-64-bit
    - entity: sensor.system_monitor_memory_usage
      name: Memory
      icon: mdi:memory
    - entity: sensor.system_monitor_disk_usage
      name: Disk
      icon: mdi:harddisk
```

#### Checklist

With `sign: check`, each row of a list has a circle at its end. It shows a check when the row is chosen, as in a list of rooms to clean or speakers to group. A row is chosen when its entity is on, or when its `on` key is true. A row with a check never shows its entity's state. Its `state` key can show a hint instead.

With `sign: add`, each row shows a plus in the icon's place, and a check once it's chosen, as for the speakers that can join a group. The sign is as big as an icon, so the rows need no icon. Like a row with a check, a row with a plus shows only its `state` key.

With `background: false`, a list has no panel, and the card or the mini pop-up around it shows behind the rows. In a slim list, the first and last names are then as far from the edge as the text around the list. Only a pressed row's fill reaches into that space.

```yaml
type: custom:bubble-card
card_type: sub-buttons
modules:
  - origami_tiles
origami_tiles:
  layout: list
  slim: true
  dividers: true
  sign: check
  pending: true
sub_button:
  main: []
  bottom:
    - entity: input_boolean.clean_kitchen
      name: Kitchen
      icon: mdi:silverware-fork-knife
      tap_action:
        action: toggle
    - entity: input_boolean.clean_living_room
      name: Living room
      icon: mdi:sofa
      tap_action:
        action: toggle
```

</details>

### Table

The Table module turns a sub-buttons card into a table. Each group of sub-buttons is a row, and each sub-button is a cell. The cells fill the columns in order, and all rows share the columns. A cell hidden by its visibility conditions leaves its column empty. A row whose cells are all hidden is hidden too.

<img width="800" alt="The rooms header with the climate table open, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/climate-table.webp">

<details>
<summary>Options and example</summary>

<br>

| Option | Default | Description |
| --- | --- | --- |
| `columns` | | The columns, first to last. Without it, the table has as many columns as its longest row has cells, each as wide as its widest cell. |
| `stripes` | `true` | Every second visible row has a gray fill. |
| `anchor` | `false` | The first column is a card that doesn't scroll with the table. It's a card even when the table fits, so the table looks the same either way. |

`icon`, `text`, `color` and `on` are values for the cells. The card editor shows them under Cells.

| Column option | Default | Description |
| --- | --- | --- |
| `name` | | A cell whose `css_class` has this name goes in this column, wherever it is in its row. |
| `width` | `auto` | `auto` fits the widest cell, and `1fr` fills the free space. |
| `align` | `start` in the first column, `center` in the others | Places the cells at the `start`, `center` or `end` of the column. |
| `icon` | The cell's own icon | The icon of every cell in the column. |
| `text` | The cell's own name or state | The text of every cell in the column. |
| `color` | | The color of the cells' icons. |
| `on` | | If true, the cell gets a gray fill, e.g. for the warmest room. If false, it's neutral. |

A value can be fixed, a map from the entity's state, or a template. A map goes under the option's name plus `_states`, and a template under its name plus `_template`, e.g. `icon_states` or `text_template`. A template wins over a map, and a map wins over a fixed value. A cell's `origami_table` key accepts the same values and wins over its column. It can also set `name_color` and `background`, as in Header.

To leave a column empty, give the cells after the gap the `css_class` of their columns. An empty sub-button in the gap works too, and is easier in the card editor.

A cell whose entity is on shows its icon in the state color on a tint. An icon next to a value is muted, unless its cell has a gray fill, a tint or a `color`. A cell whose entity is unavailable is dimmed. A cell without a tap action opens its entity's more-info dialog. With `action: more-info` and an `entity`, it opens that entity's dialog instead.

A table wider than its card scrolls sideways with all its columns. Until the last column is in view, the table fades out at its end. With `anchor`, the first column has the card background and shadow, and the other columns pass under it.

```yaml
type: custom:bubble-card
card_type: sub-buttons
modules:
  - origami_base
  - origami_table
origami_table:
  columns:
    - name: room
      icon: mdi:circle
      color_template: ${attr.color_code ?? "transparent"}
    - name: thermostat
      width: 1fr
      align: start
      text_template: ${num(attr.temperature)}°
    - name: temperature
      icon: mdi:thermometer
      text_template: ${num(attr.temperature)}°
sub_button:
  bottom_layout: rows
  main: []
  bottom:
    - name: Living
      group:
        - entity: sensor.climate_living_room
          name: Living
          show_name: true
        - entity: climate.living_room
        - entity: sensor.climate_living_room
    - name: Office
      group:
        - entity: sensor.climate_office
          name: Office
          show_name: true
        # The office has no thermostat, so this cell names its column
        - entity: sensor.climate_office
          css_class: temperature
```

The office has no thermostat, so its temperature cell names its column. The [climate table](../dashboard/climate-table/card.yaml) has five columns and uses the other keys too, e.g. for arrows on the warmest and the coldest room.

</details>

### Graph

The Graph module draws the history of one or more entities on a button card. Numbers show as a line or as bars, and states as faint blocks. The graph goes in a strip below the card's content, which makes the card taller. It can also go behind the content, as a faint area. Without settings, it's gray like the rest of Origami. A color, colors by value or state, a fixed scale or guide lines each need one option. The history comes from Home Assistant and updates with each new value. The line goes through every value and never past it, so a peak is drawn at its true height. A graph only appears once its data and its place haven't changed for a moment, so it doesn't move while the page builds. Then it fades in. If the history takes longer to load, a small ring spins in its place.

<img width="800" alt="A living room's last day in the temperature colors of the room cards, with the heating as blocks behind it and guide lines, and the energy of the last week as a bar for each day, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/module-graph.webp">

<details>
<summary>Options and examples</summary>

<br>

| Option | Default | Description |
| --- | --- | --- |
| `entities` | The card's entity | The entities to draw. Each one is an entity ID, or a map with `entity` and any of `type`, `attribute`, `state`, `name` and `color`. Numbers draw a line and anything else its states, unless `type` is `line`, `bars` or `states`. A thermostat shows what it did, as in Home Assistant's history. As a line, it shows its temperature. |
| `hours_to_show` | `24` | How many hours the graph shows, up to 168. |
| `position` | `bottom` | `bottom` puts the graph in a strip below the content. `background` puts it behind the content, as a faint area in the card's fill. |
| `color` | Gray | The graph's color: a theme color by name, like `orange`, `blue` or `primary`, or any CSS color. `temperature` uses the room cards' temperature colors by value. The fill under the line gets the color too. |
| `colors` | | Custom colors, each a `color` with `from` or `state`. `from` colors everything from that value up, e.g. `red` from `3000` W. Below the lowest `from`, the graph looks as it would without `colors`. `state: heating` colors the blocks of that state. |
| `min`, `max` | | Fixed ends of the scale for the first line's unit. `max` is also the top for bars without a line. Without them, the scale fits the values. |
| `grid` | `false` | Guide lines at round values, each with its value, and one at each midnight unless each bar is a day. Below the content, the values are in a column at the end of the graph, so they never cover a line or a bar. `grid: [40, 60]` draws them at these values. |
| `extrema` | `false` | Marks the highest and the lowest value of the first line, with their values. |
| `band` | | A faint area behind the lines, from one value to another, e.g. a good range with `from: 40` and `to: 60`. An optional `name` shows in small text at its start. The scale always shows the whole area. |
| `values` | `false` | Shows each line's newest value in a column at the end of the graph, in the line's color. The graph narrows by that column. Values that would touch move apart. |
| `height` | One tile and 16 px below, `50%` behind | The height of the graph. |
| `fill` | `fade` | `fade`, `solid` or `none`, for the area under the first line. |
| `line` | `true` | The line on top of the area. |
| `points` | `none` | `last` marks the newest value and `all` every value. |
| `smooth` | `true` | With `false`, the line runs straight from value to value. |
| `animate` | `false` | Draws the graph in from the left when it appears. |
| `legend` | `false` | Each main sub-button that shows a drawn entity gets a short sample of its line, and the entity's value in bold after the sub-button's name. Behind the content, these values are stacked at the end, in the order of their lines. They have the card background and the chip shadow. |
| `tabs` | | Tabs in a bar below the graph. Each tab has a `name`, an `icon` and any of the options above, e.g. other `entities` or another `band`. While a tab shows, its options replace the card's. Only works below the content. |
| `tab_bar` | `true` | With `false`, the graph has no tab bar, and keys elsewhere switch its tabs. |

`entity` can also list several entities, which add up. Numbers add, and a state counts as one while it's on. Bars of thermostats then show how many of them heated. `state` sets the states that count as on, in place of on, heating, open and the like. A thermostat that reports no action, like heating, uses its mode instead, as in Home Assistant's history. An entry's `name` shows in a legend below the graph, at the end of the drawing, after a sample of its line, bars or blocks.

A key anywhere on the page with `tap_action: {action: fire-dom-event, graph_tab: <name>}` shows the tab of that name, e.g. a header with `value_style: tabs` over a graph with `tab_bar: false`. The tab switches in the browser, so no helper is needed. Each graph starts on its first tab.

Each bar shows the share of its time step that the entity was on, or its mean value. Bar heights are relative to the highest bar. Behind a line, bars are faint. Without a line, they're as strong as a line. Bars of a meter that counts up, like energy in kWh, show how much it counted. Over three days or more, each bar is a day, from midnight to midnight. Lines with the same unit share a scale. A second line is dashed and a third is dotted. A card without an icon, a name or sub-buttons is only as tall as its graph, e.g. a graph under a heading.

> **Colors.** The color names are the theme's shades, so `orange` or `blue` is as muted as the rest of Origami. A CSS color like `#C0935F` works too.

A room's temperature in the colors of the room cards, with the heating behind it, as in the light image:

```yaml
origami_graph:
  entities:
    - sensor.living_room_temperature
    - climate.living_room
  color: temperature
  grid: true
  points: last
```

The energy of the last week, a bar for each day, as in the dark image:

```yaml
origami_graph:
  entities:
    - entity: sensor.energy_today
      type: bars
  hours_to_show: 168
  grid: true
```

Inside and outside in one card, with a tab for the temperature and one for the humidity. Each tab has its good range behind the lines:

```yaml
origami_graph:
  fill: none
  values: true
  tabs:
    - name: Temperature
      icon: mdi:thermometer
      entities:
        - sensor.living_room_temperature
        - sensor.outdoor_temperature
      band:
        from: 19
        to: 25
    - name: Humidity
      icon: mdi:water-percent
      entities:
        - sensor.living_room_humidity
        - sensor.outdoor_humidity
      band:
        from: 40
        to: 60
```

A heading that switches the graph below it, with a legend, and bars of how many thermostats heated:

```yaml
type: vertical-stack
cards:
  - type: custom:bubble-card
    card_type: separator
    name: History
    modules:
      - origami_header
    origami_header:
      value_style: tabs
    sub_button:
      main:
        - name: Temperature
          show_name: true
          show_icon: false
          tap_action:
            action: fire-dom-event
            graph_tab: Temperature
        - name: Humidity
          show_name: true
          show_icon: false
          tap_action:
            action: fire-dom-event
            graph_tab: Humidity
  - type: custom:bubble-card
    card_type: button
    button_type: name
    show_icon: false
    show_name: false
    modules:
      - origami_base
      - origami_graph
    origami_base:
      frameless: true
    origami_graph:
      fill: none
      values: true
      tab_bar: false
      tabs:
        - name: Temperature
          entities:
            - entity: sensor.living_room_temperature
              name: Inside
            - entity: sensor.outdoor_temperature
              name: Outside
            - entity:
                - climate.living_room
                - climate.bedroom
              name: Heating
              state: heating
              type: bars
        - name: Humidity
          entities:
            - entity: sensor.living_room_humidity
              name: Inside
            - entity: sensor.outdoor_humidity
              name: Outside
```

A server's load over the last day, behind a card's content, with processor and memory as its legend:

```yaml
type: custom:bubble-card
card_type: button
button_type: name
entity: sensor.system_monitor_processor_use
show_icon: false
show_name: false
modules:
  - origami_base
  - origami_graph
origami_base:
  frameless: true
  padding: var(--ha-space-6)
  sub_button_height: var(--control-height-mini)
  sub_button_text_size: var(--ha-font-size-s)
origami_graph:
  entities:
    - sensor.system_monitor_processor_use
    - sensor.system_monitor_memory_usage
  position: background
  height: 100%
  min: 0
  legend: true
button_action:
  tap_action:
    action: more-info
sub_button:
  main:
    - entity: sensor.system_monitor_processor_use
      name: CPU
      show_name: true
      show_icon: false
      show_background: true
    - entity: sensor.system_monitor_memory_usage
      name: RAM
      show_name: true
      show_icon: false
      show_background: true
```

</details>

> [!TIP]
> The [room pop-up](../dashboard/room/README.md) shows the bathroom's last day under its climate, and the office desk's energy over the last week. The [climate pop-up](../dashboard/climate/README.md) shows the whole home's last day, with tabs in its heading.

### Popup

The Popup module styles a pop-up's header, backdrop and close button, and works with Base. On a header that shows only a name, the sub-buttons are values below or beside the title, as text or chips. With `scrolling_effect: false` on the pop-up, a long title ends with an ellipsis instead of scrolling. A header with a button, a switch or a slider uses Bubble Card's layout. A key in the pop-up can open a mini pop-up, a small pop-up with its own cards.

<details>
<summary>Options and example</summary>

<br>

`value_style` is `text` (the default, as in the image at the top) or `chip`. Each sub-button can have an `origami_popup` key with `name`, `icon`, `color`, `name_color` and `background`, as in Header. A value with a `name` in that key and no visibility conditions always shows. The row under the title only shows when a value does.

`value_position` is `below` (the default) or `beside`, which puts the values as small text between the title and the close button.

`art` shows a blurred cover behind the content. Its value is a picture's address or a template that returns one. With a media player's entity ID, it shows the same cover as a Media card for that player, so a music card and its pop-up change pictures together. When it's empty, the last cover fades out. `cover_mix` and `cover_blur` work as in Media, but here they default to `16` and `true`.

The pop-up's `name` can be a template. JavaScript in `${ }` shows immediately. Jinja in `{{ }}` leaves the title empty until Home Assistant answers. With `name: ${states('input_select.music_view')}`, the title is the view that a helper picks.

A dropdown among the values, like a helper that picks a speaker, becomes a title itself. It shows the chosen entity's name as large as the title, with an arrow after it. The arrow's chevron is about as wide as the name's lowercase letters. The menu lists the entities' names and icons, as on a card. When the title is empty, the dropdown shows in its place, and the other values are at the end, before the close button. This music pop-up shows the speaker in the music view, and the view's name in its other views:

```yaml
name: "${states('input_select.music_view') === 'Music' ? '' : states('input_select.music_view')}"
origami_popup:
  value_position: beside
sub_button:
  main:
    - entity: input_select.selected_speaker
      sub_button_type: select
      show_icon: false
      origami_popup:
        hidden: ${states('input_select.music_view') !== 'Music'}
```

`gap` sets the space between the cards of a vertical stack, e.g. `var(--ha-space-4)`. A Header in that stack has the same space above and below its title as with Bubble Card's default gap. Without `gap`, Bubble Card's default gap applies.

`mini_popups` adds mini pop-ups to the pop-up, each with a name and a list of cards. A key anywhere in the pop-up opens one with `tap_action: {action: fire-dom-event, mini_popup: <name>}`. It opens next to the key, above it if it fits there. It's as wide as the pop-up's cards, unless it sets a `width`. Like a menu, it has the card background and grows out of its key over the dimmed pop-up. A tap beside it or Esc closes it. Inside it, a card hidden by Base's `hidden` leaves no gap, and a Header at the top has no space above its title. A mini pop-up can replace a view that a helper switches, e.g. a speaker's volume:

```yaml
origami_popup:
  mini_popups:
    volume:
      - type: custom:bubble-card
        card_type: separator
        name: Volume
        modules:
          - origami_header
      - type: custom:bubble-card
        card_type: sub-buttons
        modules:
          - origami_slider
        sub_button:
          bottom:
            - entity: media_player.living_room
              name: Living room
              sub_button_type: slider
              always_visible: true
cards:
  - type: custom:bubble-card
    card_type: button
    button_type: slider
    entity: media_player.living_room
    modules:
      - origami_base
      - origami_slider
    sub_button:
      main:
        - icon: mdi:chevron-down
          show_background: true
          tap_action:
            action: fire-dom-event
            mini_popup: volume
```

Instead of a list, a mini pop-up can be a map with its cards under `cards`, its `width` and its `max_height`, e.g. `240px`. With `width: fit-content`, it's as wide as its widest card, so a list of buttons is as wide as its longest button in any language. A narrower mini pop-up lines up with an edge of its key. That's the key's end edge if the key is in the end half of the pop-up's cards, and its start edge otherwise. Cards taller than `max_height` or the screen scroll inside it. As in Bubble Card's pop-ups, they fade out at its edges while they scroll. With `frameless: true`, it has no panel. Its cards are then directly on the dim, 8 px apart, like the buttons of a sheet. Their subtle fills turn into the card background, so the cards are solid. As on a gray fill, they have the chip shadow. The dim has the color and the blur of Bubble Card's backdrop. This one lists a speaker's inputs, and Button fills the input that the speaker plays:

```yaml
origami_popup:
  mini_popups:
    inputs:
      width: fit-content
      max_height: 320px
      cards:
        - type: custom:bubble-card
          card_type: sub-buttons
          modules:
            - origami_button
          origami_button:
            columns: 1
            active_style: toggle
          sub_button:
            main: []
            bottom:
              - name: Bluetooth
                icon: mdi:bluetooth
                show_name: true
                tap_action:
                  action: perform-action
                  perform_action: media_player.select_source
                  target:
                    entity_id: media_player.living_room
                  data:
                    source: Bluetooth
              # Network, Line In and the other inputs work the same way
```

The backdrop is blurred as with Bubble Card's `backdrop_blur: 10`, so every pop-up blurs the page the same way. This doesn't apply to a pop-up that sets `backdrop_blur`, hides its backdrop or uses Bubble Card's performance mode. An empty `backdrop_blur`, as Bubble Card's editor leaves it, counts as not set. As with `backdrop_blur`, the pop-up's surface then has no blur of its own. A hidden backdrop has no blur. Bubble Card puts it on the page at the start and leaves it there until the first pop-up closes, and browsers would still work out the blur. It's blurred until it has faded out.

```yaml
type: custom:bubble-card
card_type: pop-up
hash: '#living-room'
name: Living room
show_header: true
show_icon: false
button_type: name
modules:
  - origami_base
  - origami_popup
origami_popup:
  value_style: text
sub_button:
  main:
    - entity: sensor.living_room_temperature
      icon: mdi:thermometer
      show_state: true
      show_background: false
    - entity: sensor.living_room_humidity
      icon: mdi:water-percent
      show_state: true
      show_background: false
cards: []  # Add the pop-up's cards here
```

The theme sets the pop-up background, so Bubble Card's `bg_color`, `bg_opacity` and `bg_blur` aren't needed. A pop-up at the bottom of the screen casts the theme's `shadow-sheet`, which rises from its top edge. A pop-up in the middle casts `shadow-elevated`, as with `popup_mode: centered`, or `adaptive-dialog` on a wider screen. Only `shadow_opacity: 0` turns the shadow off. The shadow slides in and out with the pop-up. The main README explains the dashboard's pop-ups under [Pop-ups](../README.md#pop-ups).

</details>

## Writing a module

A module adds only what Bubble Card lacks. Bubble Card handles the layout, the actions and the editor. [Bubble Card's module documentation](https://github.com/Clooos/Bubble-Card#modules) explains how modules work. Climate, Media and Tiles are good examples. Climate writes the state line, Media also writes the name line, and Tiles turns a sub-buttons card into a grid.

Base puts its helpers on `card._org` for the modules that run after it. A module checks `card._org?.hass === hass && card._org.version >= 12` to know that Base 12 or later ran first in the same render. Newer parts need a higher version:

- 12.5 for `shows()` and `unframe()`
- 12.6 for `backdrop()`
- 12.8 for the card padding in `--org-pad`
- 12.9 for the width of a three-key tray in `--org-end-col` and the color of an unlit icon in `--org-chip-rest`
- 13 for `env`, `ctx`, `classed()`, `each()`, `fade()` and `pen()`
- 13.1 for `layout()` and `later()`
- 13.2 for `dropdown()`, `menu()` and `picker()`
- 13.4 for `pending()`
- 13.5 for the fill and the shadow of a key in `--org-key-bg` and `--org-key-shadow`
- 13.6 for `scroller()`
- 13.7 for `chip()`

| Helper | Description |
| --- | --- |
| `look(hass, id)` | Whether the entity is on, available, has a state color and is lit (on with a state color), and the color. Home Assistant's rules decide, with Origami's two exceptions. A thermostat also gives its action and mode. |
| `power(stateObj)` and `input(source, extra)` | `power()` tells whether a device is on, or `null` if the device doesn't answer. `input()` tells whether a source is a `bluetooth`, `tv` or `line` input, or `null`. |
| `word(hass, stateObj, attribute, value)` | A state or attribute in Home Assistant's words, with Base's shorter words and the card's `words`. |
| `state(hass, id, parts)` | A state line from parts like `["state", "brightness"]`, joined the way Bubble Card joins `state_content`. Parts can also be `name`, `last_changed`, `last_updated` and `last_triggered`. The last three show as relative times. A speed, brightness or position of 0 is left out, and so is the speed or brightness of an off fan or light. |
| `name(hass, id, own, env)` | The card's own name, which can be a template, or else the entity's name. |
| `num(hass, value, digits, unit)` and `ago(hass, time)` | `num()` writes a number in the user's format, with an optional unit. `ago()` writes a time relative to now, e.g. 3 days ago, in the user's language. A percent sign always has a space before it, as on Bubble Card's sliders. |
| `value(env, option, ctx)` and `run(env, value, ctx)` | Read an option that can be a map, Jinja or JavaScript in `${ }`. `env` holds `hass` and `renderTemplate`, and `ctx` holds `entity`, `state` and `attr`. Base stores both for the card in `card._org.env` and `card._org.ctx`, and a module reads them from there. |
| `items(config)`, `subs(env, config, key)`, `layout(config)` and `classed(config, class)` | `items()` lists the sub-buttons in Bubble Card's numbering. `subs()` adds the values under each one's `key`. `layout()` gives the number of main sub-buttons as `mains`, and the bottom row's entries in YAML order as `bottom`. Each entry has `group`, its `name` and the numbers of its sub-buttons in `n`. `classed()` returns the selectors of the sub-buttons with this `css_class`, e.g. `.bubble-sub-button-3` for the play key. |
| `act(item)`, `service(item)`, `targets(item)` and `links` | `act()` gives a sub-button's tap action, with Bubble Card's default. `service()` gives the action it performs, e.g. `script.toggle`, and `targets()` its target entities. `links` lists the tap actions that open something and never fill a sub-button. |
| `matches(hass, item, id)` | Whether the entity has the value that a sub-button's tap sets, or `null` if there is nothing to compare. |
| `why(hass, item, id, keys)` and `filled(hass, item, id, keys)` | `why()` gives the reason Base fills a sub-button (`set`, `accent` or `on`), or `null`. `filled()` tells whether Base fills it. The optional `keys` from `subs()` add the sub-button's `on` and `disabled`. The rule ignores layout options and `show_background`. Base never fills readouts, dropdowns and sliders. |
| `has(value)`, `yes(value)`, `pick(map, key, off)` and `slug(value)` | `has()` tells whether a value is set. `yes()` tells whether it means true: `true`, `1`, `yes` or `on`. `pick()` reads a map's entry for a key, ignoring upper and lower case, and the keys `true` and `false` count as `on` and `off`. With `off` set to `true`, `unavailable` and `unknown` fall back to the `off` entry. `slug()` writes a value the way Bubble Card writes a class name, so `Accent` becomes `accent`. |
| `media(hass, id, options)` and `picture(address, ignore)` | `media()` reads a media player the way Media shows it. Its options are `env`, `tv` for the TV layout, and `cfg` for the module's `players`, `leader`, `art`, `ignore_art` and `inputs`. It returns the group, music, input, cover and app. It also returns the players as `twins`, whether the player is active and the device is on, the media color, and an `icon()` function for an `icons` map. `picture()` returns a picture's address, or `null` if it's empty, not a web address or server path, or contains an entry of `ignore`. |
| `text(selector, item, text, size)`, `values(env, config, key, scope, size, list)` and `icon(element, icon)` | `text()` and `values()` return the CSS rules that show a text, or a value's keys, in a sub-button. `values()` can take the list from `subs()`. `icon()` sets an element's icon. Without an icon, it returns the element's current one. |
| `badge(role)` and `part(host, class, build)` | `badge()` marks the card's icon with a crown for a `leader` or a link for a `member`. Without a role, it removes the mark. `part()` returns the child of `host` with this class, built once with `build`, e.g. Media's progress ring. |
| `cover(address, opacity, host)`, `chips(scope)`, `plain(scope, weight)` and `fill(selectors)` | Each returns CSS rules. `cover()` shows a cover in a media card's icon. When `host` is the icon's box, the last cover shows until the next one has loaded. `chips()` and `plain()` show the values in a container as chips or plain text, as in Header and Popup. `fill()` fills active controls, as on Base's sub-buttons and Media's play and power buttons. A filled control has the shadow of its place, from `--org-key-shadow`. |
| `chip(icon)` | The height of a chip with an icon of this size. It's 32 px with the 14 px icon of a header chip. A larger icon makes the chip taller by the same amount, so every chip has the same room above and below its icon. Header, Popup and Button use it. |
| `dropdown(sub)`, `menu(scope)` and `picker(hass, sub, selector, size)` | `dropdown()` tells whether a sub-button from `subs()` is a dropdown. `menu()` returns the rules that show the menus of the dropdowns in `scope` as list rows. `picker()` is for a dropdown whose options are entity IDs. It shows the chosen entity's name in `size`, writes each menu item's name and icon, and returns the rules for the name. For a dropdown with other options, it returns `null`. |
| `fresh(element, text)`, `write(element, text)` and `readouts(hass, config, id, text, class)` | `fresh()` tells whether an element that Bubble Card doesn't hand over needs a new text, and `write()` writes it. `readouts()` writes a text into every sub-button with `css_class: readout`, or the class in `class`. `text` makes that text from the sub-button's entity. |
| `rename(text)` | The word that the card's `words` option sets for a name or a value, or `null`. |
| `str(value)` and `each(selectors, ...ends)` | `str()` returns a CSS string that Bubble Card's cleaner leaves as it is. `each()` adds each ending to every selector and joins the results into one list. For an empty list, it returns `.org-none`, which matches nothing. |
| `pending(on, wait)` | Shows a tapped bottom sub-button with the look it's about to get, until its look changes or 10 seconds pass. Button's and Tiles' `pending` options use it. `on` lists the numbers of the sub-buttons that look on now, and `wait` those that are pending after a tap. The module styles the classes `org-pending-on` and `org-pending-off`. |
| `later(key, work)` | Runs `work` in the next frame, once per card and `key`, however many style passes ask for it. It runs the `work` of the last pass. Bubble Card runs several passes for one change, about seven while a pop-up opens. Work that reads the layout, like measuring a name, then runs only once. |
| `fade(selector, start)` and `pen(element, pseudo)` | `fade()` returns the rules that fade a scrolling row out at both ends, in both writing directions, from `start` to 48 px before the end. `pen()` measures texts in the font of an element's `::before`, or of `pseudo`. It returns the computed style as `cs` and a `width(text)` function. |
| `scroller()` | The rules that turn the bottom sub-buttons of a sub-buttons card into one row that scrolls sideways to the screen's edge, as Button's and Tiles' `scroll` options do. Above and below, the row reaches past the card only by `--org-key-room`. |
| `shows(item)` and `unframe(pad)` | `shows()` tells whether a sub-button shows its name or a state. `unframe()` returns the rules that remove a sub-buttons card's frame. The bottom sub-buttons then fill the card with `pad` around them, as in Button, Slider, Table and Tiles. |
| `backdrop(selector, address, mix, blur, round, host)` | The rules that show a cover behind a card's content. `mix` is its share from 0 to 100, `blur` blurs it, and `round` rounds the corners. Media's cover background and Popup's art use it. With the element that holds the layer as `host`, the last cover shows until the next one has loaded. |

Bubble Card hands the state line to a module whose code contains `card.querySelector('.bubble-state').textContent =` word for word. It hands the name line to one whose code contains `card.querySelector('.bubble-name').textContent =`. The same assignment with `innerText` or `innerHTML` also counts. Bubble Card then stops writing that line, but still scrolls long text. Use this exact assignment, with a text from `word()`, `state()` or `name()`. Bubble Card skips a write that repeats the text, so a module can write the line on every render.

Base stores the card's options in `card._org.opts` and the look of its entity in `card._org.me`. With `data-org-fill="own"` on the card, Base fills only sub-buttons that set a value or have `css_class: accent`. This is for a module that fills its sub-buttons itself or leaves them neutral. With `data-org-bg="own"`, Base leaves the filter and opacity of a media card's background to the module.

Anyone can share a module in the Module Store by posting it in the [Share your Modules](https://github.com/Clooos/Bubble-Card/discussions/categories/share-your-modules) category of Bubble Card's discussions.
