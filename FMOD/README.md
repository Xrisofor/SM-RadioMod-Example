Hi Mechanics!

Here you will find a rundown of how to add FMOD banks to mods, how to override FMOD events as well as how to add new ones.

### FMOD version
Use **FMOD Studio 2.02.05**. This is the version Scrap Mechanic is built with. Banks built with a different version may fail to load in game.

### What's in original_stripped.zip?
This is the source FMOD project for Scrap Mechanic, but with all samples and assets stripped. You will need to build from this project when adding or overriding FMOD events. It's also useful if you simply want to browse how Scrap Mechanic has set up its event/mixer structure, what instruments are used where and what samples they play.

In the _Assets_ tab, you will notice a bunch of _missing asset_ references. They have been kept as they help show instruments and names of samples they play in FMOD events. So even though they no longer point to any real audio samples, they are useful as they keep FMOD event structure integrity when browsing.

### What's in the example folder?
This is a copy of the original_stripped project, where we've applied some overrides to FMOD events, and it's the project we build our example mod banks from. We've also removed all _missing asset_ entries as they will just add noise and redundant bookkeeping to whatever source control you're using, as well as increase project startup time. We also added an example of how to play new audio for an existing tool. You will find a hack in _Game.lua_ where we "hijack" the Cornade script, playing an effect when charging your throw. You can see how the FMOD event is mapped in _example.effectset_ and _CornadeMod.lua_. The new event can be found under the path `mod/cornade_countdown` when browsing the project.

One new master bank has been created, and the original banks removed. We assign our new/override events to this bank. When building, you'll want to copy the built banks (the .strings.bank too!) blobs into _path/to/my/mod/Data/Audio/Banks_. Built banks should end up in _path/to/example/Build/Banks/..._. Only events assigned to your mod bank get built. All the other events in the project are just there for reference, and won't do anything in game.

### Setting up your own project
Start from _original_stripped.zip_, not from our _example_ folder. Then:
1. Delete the original banks.
2. Create a new bank of your own, and mark it as the master bank.

It's important that every mod has its own master bank. If you reuse the banks from our _example_ project, or keep the original Scrap Mechanic banks, they will share GUIDs with banks that are already loaded. FMOD will refuse to load them, and since a mod fails to activate when its banks fail to load, the game won't start with your mod.

### How to override the Spudgun fire event
1. Browse to the event at `weapons/spudgun/sg_fire`.
2. Duplicate the event, remove the original, and make sure to remove the appended ' 2' postfix from the duplicate's name. We do this to make sure our override event gets a new GUID, while at the same time respecting the integrity of the original event, i.e. mixer bus routing, sheets, and parameters.
3. Assign this new event to your mod master bank.
4. Make any adjustments you like to the event. In our example, we have it play rifle fire samples taken from official FMOD example projects.

That should be the basic steps for overriding FMOD events in Scrap Mechanic. When a mod bank loads, it will replace any already loaded events (from the _core_ banks or from other mods) that have the same path as events in the mod bank. And when the mod unloads, we pop those overrides from a stack, and we're back to playing audio like normal again.

**Something to keep in mind when authoring your FMOD events:** whenever loading multiple mods that load FMOD banks that try to override the same FMOD event, the last one loaded will take precedence, as its override will be at the very top of the stack. To break that down, let's say you load a _Custom Game_ mod that overrides the spudgun's `sg_fire` event. You might also load that custom game with a _Blocks and Parts_ mod that _also_ overrides the `sg_fire` event. Since the _Blocks and Parts_ mod will activate its content _after_ the _Custom Game_ mod, the `sg_fire` event from the _Blocks and Parts_ mod will be what's actually in effect. If you add several _Blocks and Parts_ mods, they activate in the order they're listed, so the last one in the list wins.

### Adding new events
We recommend putting your new events on a "unique" path to avoid overriding (or getting overridden by) another mod. Make sure to route new events through an appropriate effect bus in the mixer, as they are routed through the master bus by default, which will ignore volume and effect settings controlled from the game's buses. There are also _Effect Chain_ presets you can attach to your new event. You can find _Effect Chain_ presets under _Window > Preset Browser_, then click the _Effects_ tab.

### Mod type support
At the moment we've chosen to only load FMOD banks for _Custom Game_- and _Blocks and Parts_ mods.

### What can't be overridden
- **Nested events and command instrument targets.** FMOD refers to these by GUID inside the parent event, not by path, so overriding them on their own does nothing. Override the parent event instead. For example, the underground music is nested inside _music/environment_, so that's the event you'd need to override (and then handle every value of the _music_ parameter).
- **Sounds that are already playing.** An override only applies the next time the event is played. The environment music is restarted when a custom game is activated or deactivated, so overriding _music/environment_ works from a _Custom Game_ mod, but not from a _Blocks and Parts_ mod.
- **The mixer.** Buses, VCAs and snapshots always come from the core banks, so any changes you make to them in your project are ignored. Routing your events to the existing buses works fine.

### Before uploading your mod
The game only needs the built banks in _Data/Audio/Banks_, and Steam Workshop uploads your whole mod folder, so preferably remove your FMOD project folder before uploading, as it will otherwise be downloaded by everyone subscribing to your mod. If you want to keep the project with the mod anyway, at least remove the _.cache_, _.unsaved_ and _.user_ folders, as well as the _Build_ folder, since the banks in there are just a copy of the ones in _Data/Audio/Banks_.
