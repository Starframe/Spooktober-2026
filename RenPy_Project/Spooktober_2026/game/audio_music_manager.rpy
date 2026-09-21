init python:
    def check_studio_music():
        current_trust = store.twins_trust
        thresh_max = store.carriage_3_music_trust_threshold_max
        thresh_med = store.carriage_3_music_trust_threshold_med

        if current_trust >= thresh_max:
            target_track = "audio/studio_full_mix.ogg"
        elif current_trust >= thresh_med:
            target_track = "audio/studio_with_drums.ogg"
        else:
            target_track = "audio/studio_bed_loop.ogg"

        current_track = renpy.music.get_playing(channel="music")

        if current_track != target_track:
            renpy.music.play(target_track, channel="music", loop=True, fadein=1.5, tight=True)
