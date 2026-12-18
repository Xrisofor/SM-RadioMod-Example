CustomAudio = class()

local modUUID = sm.json.open("$CONTENT_DATA/description.json").localId

sm.radioMod = sm.radioMod or {}
sm.radioMod.tracks = sm.radioMod.tracks or {}
sm.radioMod.playlists = sm.radioMod.playlists or {}

local myTracks = {
    {
        Name = "Example_Playlist_Luke_Bergs_Tropical_Soul",
        ModUUID = modUUID,
        TrackInfo = {
            Name = "Tropical Soul",
            Author = "Luke Bergs",
            Image = "Gui/Icons/example_playlist.jpg",
            Duration = 188688,
            -- Subtitles = "Data/Audio/test.json"
        }
    }
}
for _, track in ipairs(myTracks) do
    table.insert(sm.radioMod.tracks, track)
end

sm.radioMod.playlists["Custom_Radio_Example"] = {
    Tracks = {
        "Example_Playlist_Luke_Bergs_Tropical_Soul",
    },
    Name = "Example Playlist",
    Author = "You",
    Image = "Gui/Icons/example_playlist.jpg",
    ModUUID = modUUID
}