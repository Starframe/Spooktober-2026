label neutral_ending:
    $ ending = ending_neutral_from_c3
    $ renpy.hide_screen("studio_layer_timer")

    $ renpy.music.stop(channel="music", fadeout=0.5)
    $ renpy.pause(0.5, hard=True)

    $ wait_time = time_until_next_beat(ending)
    $ renpy.pause(wait_time, hard=True)
    $ start_ending_loop(ending)

    scene bg train_end with Fade(transition_fade_out_time, transition_hold_time, transition_fade_in_time, color=transition_bg_color)
    $ renpy.pause(transition_fade_out_time + transition_hold_time + transition_fade_in_time, hard=True)
    # If there's no time to do a different train background for the ending, we can use bg train_start.

    show remy default at left
    with slow_dissolve

    "The train has finally come to a stop."
    "I guess I should get off here if I want to move on."

    show crow default at right
    with slow_dissolve

    "Crow looks at me expectantly."
    "It's dark outside, not a single trace of light."
    "Should I go?"

    hide crow default
    with slow_dissolve

    show remy default at center
    with slow_move_2

    "I understand now, what Crow was trying to show me."
    "That I have no place among the living."
    "For the last time, I think back on those whom I've left behind."
    "Their faces, their touch, everything I will miss."
    "And then, I catch a tune that could mean something."
    "But it disappears as quickly as it came."

    "The other passengers are already leaving."
    "But I can't."
    "Not yet, anyway."
    "I know there's something more here."
    "That tune, what is it?"

    "I'm gonna stick around to find out."
    "Spend more time with those I have loved."
    "Even with the barriers that separate us."
    "It can't be too bad, can it?"

    hide remy default
    with slow_dissolve

    scene black
    with fade

    "The end."

    $ renpy.music.stop(channel="music", fadeout=2.0)
    pause 2.0

    call reset_run
    return