# SM-RadioMod-Example

![Example Preview](https://github.com/Xrisofor/SM-RadioMod-Example/blob/main/preview.jpg?raw=true)

This is a ready-made **template** for creating your own music addon for [Custom Radio](https://github.com/Xrisofor/SM-RadioMod) - a Scrap Mechanic mod that adds radios capable of playing both built-in and user-added music.

You don't need this repo to use Custom Radio itself - it's only useful if you want to **add your own tracks** as a separate, standalone addon mod (the recommended way to publish a music pack, since it survives Custom Radio updates and can be uploaded to the Workshop on its own).

## How to use this template

Full step-by-step instructions - including the quick path (just swap files in this template) and the from-scratch explanation of every file - are on the Custom Radio wiki:

👉 **[Creating an Addon Mod](https://github.com/Xrisofor/SM-RadioMod/wiki/Creating-an-Addon-Mod)**

In short, you'll:
1. Copy this template into your own mod folder (created with the Scrap Mechanic Mod Tool).
2. Drop your own `.ogg` files into `Audio`.
3. Update `sm_cae_config.json`, your `.effectset`, and `Scripts/CustomAudio.lua` to match your tracks.
4. Generate a fresh, unique Tool UUID in `Tools/Database/ToolSets/tools.toolset`.
5. Test locally, then publish with Custom Radio added as a required dependency.

## Requirements

- [Custom Radio](https://steamcommunity.com/sharedfiles/filedetails/?id=3144586294) must be installed for your addon's tracks to actually show up in-game.
- The Scrap Mechanic Mod Tool, to edit and publish your addon.

## Getting track duration

This template includes `get_duration.py` inside the `Audio` folder, which reads your audio files and prints the exact `Duration` value (in milliseconds) needed by `CustomAudio.lua`. It requires Python 3 and FFmpeg (`ffprobe`) - see the [Calculating track duration](https://github.com/Xrisofor/SM-RadioMod/wiki/Creating-an-Addon-Mod#calculating-track-duration) section of the wiki for usage instructions, or how to calculate it by hand.

## Questions / issues

If something in the template doesn't work as expected, open an issue here or check the [Custom Radio wiki](https://github.com/Xrisofor/SM-RadioMod/wiki) for more detail.