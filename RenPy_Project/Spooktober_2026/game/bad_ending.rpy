# Bad Ending can trigger early from Intro, Carriage 1 & 2 if Remy quits. Otherwise the calculation of points will trigger it at the end of Carriage 3.

label bad_ending:
    $ ending = pick_bad_ending()
    $ renpy.hide_screen("studio_layer_timer")
    $ wait_time = time_until_next_beat(ending)
    pause wait_time
    $ start_ending_loop(ending)

    scene bg train_end with Fade(transition_fade_out_time, transition_hold_time, transition_fade_in_time, color=transition_bg_color)
    $ renpy.pause(transition_fade_out_time + transition_hold_time + transition_fade_in_time, hard=True)
    # If there's no time to do a different train background for the ending, we can use bg train_start.
    show remy default at center
    with slow_dissolve

    "It's Halloween again."
    "I can tell, because of the number of people dressed in spooky outfits."
    "Though I can't remember how I got here."
    "Has another year passed?"
    "Wow, time really flies."

    "Where's this train headed to again?"
    "For some reason that question slips from my mind."
    "Instead, I walk from carriage to carriage, admiring the costumes."
    "I take my time to soak up the banter and laughter of the crowd."
    "It's hard to retain my thoughts these days."
    "All of it feels hollow and porous inside."
    "I should probably see a doc about that."

    "But first, I'm searching for something."
    "I don't know what."
    "Did I lose it on this part of the train?"
    "Will I know when I see it?"
    "I don't have much hope in that anymore."

    "I pace back and forth in what seems like a neverending cycle."
    "Aisles and aisles of passengers and seats."
    "All unfamiliar to me."
    "How long have I been waiting here?"
    "Maybe someday I'll get off this train."

    hide remy default
    with slow_dissolve
    scene black
    with fade

    "The end."

    jump ending_back_to_carriage_1

label ending_back_to_carriage_1:
    $ wait_time = time_until_next_beat(ending)
    pause wait_time
    $ play_ending_transition(ending, carriage_1.music_loop)
    call reset_run
    $ came_from_ending = True
    return

label reset_run:
    $ current_carriage_num = 1
    $ juno_trust = 0
    $ madge_trust = 0
    $ twins_trust = 0
    $ remembers_juno = False
    $ remembers_madge = False
    $ remembers_ambrose = False
    $ remembers_alana = False
    $ juno_1_menuset = set()
    $ juno_3_menuset = set()
    $ try_to_pet = False
    $ find_password = False
    $ carriage_2_menuset = set()
    $ carriage_2_actions_taken = 0
    $ phone_pass = ""
    $ phone_no_response = 0
    $ carriage_3_menuset = set()
    $ carriage_3_actions_taken = 0
    $ visited_keyboard = False
    $ holds_lucky_object = False
    $ alana_angry = False
    $ alana_shocked = False
    $ alana_stage = 0
    $ alana_heard_mix = False
    $ ambrose_angry = False
    $ ambrose_shock_dx_done = False
    $ ambrose_drop_done = False
    $ couch_reward_done = False
    $ reach_through_done = False
    return