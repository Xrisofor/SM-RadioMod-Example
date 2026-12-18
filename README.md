# SM-RadioMod-Example

![Example Preview](https://github.com/Xrisofor/SM-RadioMod-Example/blob/main/preview.jpg?raw=true)

This is a ready-made **template** for creating your own music addon for [Custom Radio](https://github.com/Xrisofor/SM-RadioMod) - a Scrap Mechanic mod that adds radios capable of playing both built-in and user-added music.

A ready-to-play Workshop version is also available on Steam: **[Custom Radio Example](https://steamcommunity.com/sharedfiles/filedetails/?id=3858285372)** (if you subscribe to it, you can test the demo playlist in-game or copy the template files directly from `Steam/steamapps/workshop/content/387990/3858285372`).

You don't need this repo to use Custom Radio itself - it's only useful if you want to **add your own tracks** as a separate, standalone addon mod (the recommended way to publish a music pack, since it survives Custom Radio updates and can be uploaded to the Workshop on its own).

## How to use this template

Full step-by-step instructions - including the quick path (just swap files in this template) and the from-scratch explanation of every file - are on the Custom Radio wiki:

👉 **[Creating an Addon Mod](https://github.com/Xrisofor/SM-RadioMod/wiki/Creating-an-Addon-Mod)**

In short, you'll:
1. Copy this template (from this repository or from `Steam/steamapps/workshop/content/387990/3858285372` if subscribed via [Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3858285372)) into your own mod folder (created with the Scrap Mechanic Mod Tool).
2. Convert your tracks to `.ogg` if needed (using `Data/Audio/convert_to_ogg.py`), add them to your **FMOD Studio 2.02.05** project, and build your `.bank` and `.strings.bank` files into `Data/Audio/Banks/` (see `FMOD/README.md` for details).
3. Update `Effects/Database/EffectSets/example.effectset` with your FMOD event paths (`event:/...`), and update `Scripts/CustomAudio.lua` with your track metadata and playlists.
4. Generate a fresh, unique Tool UUID in `Tools/Database/ToolSets/tools.toolset`.
5. Before publishing, remove the `FMOD` project folder (or at least `.cache`, `.user`, and `Build`) so it isn't uploaded to the Workshop, then publish with Custom Radio added as a required dependency.

## Requirements

- [Custom Radio](https://steamcommunity.com/sharedfiles/filedetails/?id=3144586294) must be installed for your addon's tracks to actually show up in-game (no DLL injector or external audio extensions required).
- The Scrap Mechanic Mod Tool, to edit and publish your addon.
- **FMOD Studio 2.02.05** to build your audio banks (other versions may fail to load in-game).
- Python 3 and FFmpeg (`ffmpeg` / `ffprobe`) if you use the helper scripts in `Data/Audio/`.

## Helper scripts (`Data/Audio/`)

This template includes three Python utilities inside `Data/Audio/`:
- `convert_to_ogg.py` - batch-converts `.mp3`, `.wav`, `.flac`, `.m4a`, and `.wma` files to `.ogg` using `ffmpeg`.
- `get_duration.py` - reads your audio files via `ffprobe` and prints the exact `Duration` value (in milliseconds) needed by `Scripts/CustomAudio.lua`. See the [Calculating track duration](https://github.com/Xrisofor/SM-RadioMod/wiki/Creating-an-Addon-Mod#calculating-track-duration) section of the wiki for usage instructions.
- `convert_srt_to_json.py` - converts `.srt` subtitle files into optimized JSON for Custom Radio.

## Questions / issues

If something in the template doesn't work as expected, open an issue here or check the [Custom Radio wiki](https://github.com/Xrisofor/SM-RadioMod/wiki) for more detail.