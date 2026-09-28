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
            from_carriage.music_transition,
            channel='music',
            fadeout=from_carriage.transition_fade_out_duration,
            fadein=from_carriage.transition_fade_in_duration)
        renpy.music.queue(to_carriage.music_loop, channel='music', loop=True, clear_queue=False)

    def apply_studio_layer(target, fadein=0.05):
        current = renpy.music.get_playing(channel="music") or ""
        if target in current:
            return
        pos = renpy.music.get_pos(channel="music")
        start = "<from %.3f>" % pos if pos is not None else ""
        renpy.music.play(start + target, channel="music", loop=True, fadeout=0, fadein=fadein)

    def request_studio_layer(target, fadein=0.05):
        current = renpy.music.get_playing(channel="music") or ""
        if target in current:
            renpy.hide_screen("studio_layer_timer")  # a pending switch is no longer needed
            return
        wait = time_until_next_beat(carriage_3, carriage_3_switch_beats)
        wait = max(wait - carriage_3_switch_lead, 0.0)
        renpy.show_screen("studio_layer_timer", delay=wait, target=target, fadein=fadein)

    def check_studio_music():
        current = renpy.music.get_playing(channel="music") or ""
        if not any(track in current for _, track in carriage_3_music_tiers):
            return  # bed hasn't started yet, don't interrupt the transition
        target = carriage_3_music_tiers[0][1]
        for threshold, track in carriage_3_music_tiers:
            if twins_trust >= threshold:
                target = track
        request_studio_layer(target)

    def play_studio_full_mix():
        request_studio_layer(carriage_3_full_mix, fadein=0.5)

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
            renpy.music.play(e.loop, channel="music", loop=True, fadeout=0.01, fadein=0.01)

    def play_ending_transition(e, next_loop=None):
        renpy.music.play(e.transition, channel="music", loop=False, fadeout=0.01, fadein=0.01)
        if next_loop is not None:
            renpy.music.queue(next_loop, channel="music", loop=True)

screen studio_layer_timer(delay, target, fadein):
    timer delay action [Function(apply_studio_layer, target, fadein), Hide("studio_layer_timer")]