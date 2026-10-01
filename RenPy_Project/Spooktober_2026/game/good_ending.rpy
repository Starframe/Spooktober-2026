label good_ending:
    $ level_index = "good_ending"
    $ ending = ending_good
    $ renpy.hide_screen("studio_layer_timer")

    $ renpy.music.stop(channel="music", fadeout=0.5)
    $ renpy.pause(0.5, hard=True)

    $ wait_time = time_until_next_beat(ending)
    $ renpy.pause(wait_time, hard=True)
    $ start_ending_loop(ending)

    scene bg train_end with Fade(transition_fade_out_time, transition_hold_time, transition_fade_in_time, color=transition_bg_color)
    $ renpy.pause(transition_fade_out_time + transition_hold_time + transition_fade_in_time, hard=True)

    show remy face fullbody at center
    with slow_dissolve

    play music "audio/c3_train_stop.ogg"
    queue music "audio/c3_end_build.ogg"
    queue music "audio/c3_end_loop.ogg" loop 
    "The train slowly comes to a halt."
    "Looks like I made it to my next stop after all."
    "I stretch my arms out and yawn."
    "It's been a long journey, but am I ready to leave it all behind?"

    hide remy face fullbody
    with slow_dissolve
    pause(0.5)

    show juno default toy at center, juno_scale_only
    with slow_dissolve

    "From afar, I see Juno, resting happily with the ball in her mouth."

    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    "She peers in my direction and lets out a soft meow as the toy drops to the ground."

    hide juno default toy
    with slow_dissolve
    pause(0.5)

    show madge default
    with slow_dissolve

    play sound (renpy.random.choice(snore_sounds)) volume vol_snore fadeout 0.5
    "Aunt Madge on the other hand is still fast asleep, though she appears more at ease now."
    "The phone is nowhere in sight."
    "Maybe she'll be better off without it."

    hide madge default
    with slow_dissolve
    pause(0.5)

    show alana default at center
    show ambrose default at right
    with slow_dissolve

    "Closest to me are Alana and Ambrose, hunched over the desk, giggling excitedly to each other."
    "They share a pair of headphones and an inside secret only they know."

    hide alana default
    hide ambrose default
    with slow_dissolve
    pause(0.5)

    show remy face fullbody at left
    with slow_dissolve

    "I still can't believe it."
    "Soon, the track I'd kept under wraps for years will get out there."
    "We created something good, something worthwhile..."
    "In my brief moment of existence in this long flow of time."

    show crow default at right
    with slow_dissolve

    "My gaze lingers on all of them for another beat, before Crow whistles a low tune."
    "I recognize it."
    "It calls to me like Pied Piper and I know this is the end."
    "This is what I've been waiting for."

    "Goodbye Juno."
    "Goodbye Aunt Madge."
    "Goodbye Alana."
    "And goodbye Ambrose."
    "It isn't forever."

    "I dip my head slightly and give Crow a two-finger salute, which Crow returns with a heartfelt smile."

    hide crow default
    with slow_dissolve

    "Climbing down the steps of the train, I wade into the dense night..."

    show remy face fullbody at right
    with slow_move_2

    "Letting the darkness engulf me and take me home."

    hide remy face fullbody
    with slow_dissolve

    scene black
    with fade

    "The end."

    $ renpy.music.stop(channel="music", fadeout=2.0)
    pause 2.0

    call reset_run from _call_reset_run_1
    return