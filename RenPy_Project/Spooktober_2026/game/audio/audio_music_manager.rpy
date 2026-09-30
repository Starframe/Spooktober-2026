init python:
    def time_until_next_beat(carriage, beats=1):
        span = (60.0 / carriage.bpm) * beats
        music_pos = renpy.music.get_pos(channel='music')
        if music_pos is None:
            return 0
        return span - (music_pos % span)

    def transition_to_next_carriage(from_carriage, to_carriage):
        global current_carriage_num
        current_carriage_num = to_carriage.number
        renpy.music.play(
            "<volume %.2f>%s" % (from_carriage.transition_volume, from_carriage.music_transition),
            channel='music',
            fadeout=from_carriage.transition_fade_out_duration,
            fadein=from_carriage.transition_fade_in_duration)
        renpy.music.queue(
            "<volume %.2f>%s" % (to_carriage.loop_volume, to_carriage.music_loop),
            channel='music', loop=True, clear_queue=False)

    # Music in Carriage 3
    def switch_studio_track(target, volume=1.0):
        renpy.music.play("<volume %.2f>%s" % (volume, target), channel="music", loop=True, fadeout=0, fadein=0)

    def request_studio_layer(target, volume=1.0):
        current = renpy.music.get_playing(channel="music") or ""
        if target in current:
            renpy.hide_screen("studio_layer_timer")
            return
        wait = time_until_next_beat(carriage_3, carriage_3_switch_beats)
        wait = max(wait - carriage_3_switch_lead, 0.0)
        renpy.show_screen("studio_layer_timer", delay=wait, target=target, volume=volume)

    def check_studio_music():
        current = renpy.music.get_playing(channel="music") or ""
        current_tier_tracks = [track for _, track, _ in carriage_3_music_tiers]
        if not any(track in current for track in current_tier_tracks):
            return
        target = carriage_3_music_tiers[0][1]
        target_volume = carriage_3_music_tiers[0][2]
        for threshold, track, volume in carriage_3_music_tiers:
            if twins_trust >= threshold:
                target = track
                target_volume = volume
        request_studio_layer(target, volume=target_volume)

    def play_studio_full_mix():
        request_studio_layer(carriage_3_full_mix, volume=carriage_3_full_mix_volume)

    def stop_all_studio_music():
        renpy.hide_screen("studio_layer_timer")
        renpy.music.stop(channel="music", fadeout=2.0)

    def pick_bad_ending():
        if current_carriage_num >= 3:
            return ending_bad_from_c3
        if current_carriage_num == 2:
            return ending_bad_from_c2
        return ending_bad_from_c1

    def start_ending_loop(e):
        if e.loop is not None:
            renpy.music.play("<volume %.2f>%s" % (e.volume, e.loop), channel="music", loop=True, fadeout=0.01, fadein=0.01)

    # def play_ending_transition(e, next_loop=None):
    #     renpy.music.play("<volume %.2f>%s" % (e.volume, e.transition), channel="music", loop=False, fadeout=0.01, fadein=0.01)
    #     if next_loop is not None:
    #         renpy.music.queue(next_loop, channel="music", loop=True)

    def play_on_beat(sound_file, carriage, volume=1.0, beats=1, channel="sound"):
        wait_time = time_until_next_beat(carriage, beats=beats)
        renpy.pause(wait_time, hard=True)
        renpy.sound.play(sound_file, channel=channel, volume=volume)

screen studio_layer_timer(delay, target, volume=1.0):
    timer delay action [Function(switch_studio_track, target, volume), Hide("studio_layer_timer")]