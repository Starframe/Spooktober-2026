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

    def time_until_next_beat(carriage):
        beat_length = 60/carriage.bpm
        
        music_pos = renpy.music.get_pos(channel='music')
        if music_pos == None:
            return 0
        else:
            time_into_beat = music_pos % beat_length 
            return beat_length - time_into_beat
                

    def transition_to_next_carriage(carriage):
        renpy.music.play(carriage.music_transition, channel='music', fadeout=carriage.transition_fade_out_duration, fadein=carriage.transition_fade_in_duration)
        renpy.music.queue(carriage.music_loop, channel='music', loop=True)
        