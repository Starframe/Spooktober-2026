# Bad Ending can trigger early from Intro, Carriage 1 & 2 if Remy quits. Otherwise the calculation of points will trigger it at the end of Carriage 3.

label bad_ending:

    # Placeholder for audio transition

    scene bg train_end with Fade(transition_fade_out_time, transition_hold_time, transition_fade_in_time, color=transition_bg_color)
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

    return