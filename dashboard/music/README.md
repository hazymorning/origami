# Music pop-up

<img width="800" alt="The music pop-up with the cover, the play row and the volume, and with its group open, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/music-pop-up.webp">

<img width="800" alt="The music pop-up's speaker dropdown open, and the volume of each speaker in a group, in light and dark mode" src="https://raw.githubusercontent.com/hazymorning/origami/main/images/v3/music-speakers.webp">

Music on any speaker at home, picked in the title. The cover, keys and volume change with the speaker. Speakers that can play together get a group. To open fast, the pop-up has one music card, with the rest in small pop-ups on top.

## Requirements

- [Get started](../../README.md#get-started), with the modules Base, Popup, Media, Slider, Button, Header and Tiles

## Setup

<details>
<summary><b>Create the speaker helper</b></summary>

<br>

The pop-up shows the speaker that this helper picks.

1. Open [Helpers](https://my.home-assistant.io/redirect/helpers/) and select **Create helper**, then **Dropdown**.
2. Name it **Selected speaker** to get the entity ID `input_select.selected_speaker`.
3. Add each speaker's entity ID as an option, like `media_player.living_room`, and select **Create**.

</details>

<details>
<summary><b>Add the scripts</b></summary>

<br>

**Playback** runs the keys of the play row. **Set group volume** sets the volume of a speaker and the speakers in its group.

1. Open [Scripts](https://my.home-assistant.io/redirect/scripts/) and select **Create script**, then **Create new script**.
2. In the three-dot menu, select **Edit in YAML**, paste [`playback.yaml`](playback.yaml) and save it as **Playback**.
3. Add [`set-group-volume.yaml`](set-group-volume.yaml) the same way, as **Set group volume**.

</details>

<details>
<summary><b>Create the volume helper</b></summary>

<br>

The volume slider shows this helper: the speaker's volume, or the average of its group.

1. Open [Helpers](https://my.home-assistant.io/redirect/helpers/) and select **Create helper**, then **Template** and **Number**.
2. Name it **Group volume** to get the entity ID `number.group_volume`. Set **Unit of measurement** to `%`.
3. Paste this as the **State**:

   ```jinja
   {% set s = states('input_select.selected_speaker') %}
   {% set v = (state_attr(s, 'group_members') or [s]) | map('state_attr', 'volume_level') | select('number') | list %}
   {{ (v | sum / v | count * 100) | round if v else 0 }}
   ```

4. Under **Actions on set value**, select **Add action** and choose the script **Set group volume**. In the action's three-dot menu, select **Edit in YAML**, replace the text with these lines and select **Submit**.

   ```yaml
   action: script.set_group_volume
   data:
     speaker: input_select.selected_speaker
     volume: "{{ value }}"
   ```

</details>

<details>
<summary><b>Change the speakers</b></summary>

<br>

Each speaker appears in three parts of [`pop-up.yaml`](pop-up.yaml): a chip beside the title under `sub_button`, a row in the group under `group` and a slider in the volume under `volume`. Each time, its entity ID is on several lines.

1. In those three parts, replace every example entity ID with one of the home's speakers.
2. For more speakers, copy all three parts of a speaker. For fewer, delete them.

</details>

<details>
<summary><b>Add the pop-up</b></summary>

<br>

1. Add [`pop-up.yaml`](pop-up.yaml) to the dashboard, as described under [Get started](../../README.md#get-started).
2. Open it from a button whose tap action is **Navigate** to `#popup_music`.

</details>

## Optional

- **Speaker groups.** For speakers that Home Assistant can group, like [Sonos](https://www.home-assistant.io/integrations/sonos/), [LinkPlay](https://www.home-assistant.io/integrations/linkplay/) or [Music Assistant](https://www.home-assistant.io/integrations/music_assistant/) players. The link key opens the group. When speakers play together, the key after the volume slider opens the volume of each one. Add [`group-speakers.yaml`](group-speakers.yaml) as a script named **Group speakers**, the same way as the other scripts. Without groups, delete `group` under `mini_popups` and the link key.
- **Shortcuts.** The dots open a short list with room for more, like playlists or radio stations. Under `more:`, delete what doesn't fit, or delete `more:` and the dots key. The examples switch the living room speaker to Bluetooth or the TV when it's the selected speaker. For the TV, change `Optical In` to the name of the speaker's TV input, also under `words`.
- **Open with a speaker.** For a home with several speakers. Another card, like a room's speaker, opens the pop-up with its speaker selected. A tap action can't both open the pop-up and select a speaker, so a script does it. Create a **Toggle** helper named **Music pop-up** to get the entity ID `input_boolean.music_pop_up`. Add [`open-music.yaml`](open-music.yaml) as a script named **Open music**, the same way as the other scripts. Then add these lines to `pop-up.yaml` to open the pop-up when the helper turns on. It opens on every screen that shows the dashboard at that moment.

  ```yaml
  trigger:
    - condition: state
      entity: input_boolean.music_pop_up
      state: 'on'
  trigger_close: false
  open_action:
    action: perform-action
    perform_action: input_boolean.turn_off
    target:
      entity_id: input_boolean.music_pop_up
  ```

  The other card's tap action then runs the script with its speaker. On a Bubble card, the `tap_action` under `button_action` gets the same lines. Without `speaker`, the pop-up shows the speaker that plays, if only one does.

  ```yaml
  tap_action:
    action: perform-action
    perform_action: script.open_music
    data:
      speaker: media_player.living_room
      dropdown: input_select.selected_speaker
      pop_up: input_boolean.music_pop_up
  ```

## Entities

| Entity | Used for |
| --- | --- |
| `input_select.selected_speaker` | The speaker the pop-up shows, picked in the title |
| `media_player.living_room`, `media_player.bedroom`, `media_player.office` | The speakers. When one plays separately, its chip shows beside the title. A tap switches to it. |
| `number.group_volume` | The volume slider and the levels **Quiet**, **Medium** and **Loud** |
| `script.playback` | The play row. The heart saves the song in Music Assistant and is grayed out on other speakers. |
| `script.set_group_volume` | Sets the volume of the speaker and its group without changing the balance between the speakers |
| `script.group_speakers` | Speaker groups: adds or removes a speaker, groups all free speakers or ends the group. A free speaker plays nothing and uses no input. |
| `input_boolean.music_pop_up` | Open with a speaker: opens the pop-up when it turns on |
| `script.open_music` | Open with a speaker: selects the speaker and opens the pop-up |
