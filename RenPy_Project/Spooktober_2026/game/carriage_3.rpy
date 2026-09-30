transform carriage_desaturated:
    matrixcolor SaturationMatrix(0.0)

transform carriage_supersaturated:
    matrixcolor SaturationMatrix(2.5)

transform carriage_tinted_glitch:
    matrixcolor TintMatrix("#FF3AF0") * SaturationMatrix(2.5)

transform carriage_default:
    matrixcolor IdentityMatrix()

transform background_depth:
    zoom 0.82

transform remy_flipped:
    xzoom -1

transform juno_reveal:
    xalign 0.95
    yalign 1.0
    zoom 0.7

transform glitch_flicker:
    alpha 1.0
    pause 0.04
    alpha 0.15
    pause 0.03
    alpha 1.0
    pause 0.09
    alpha 0.4
    pause 0.02
    alpha 1.0
    pause 0.06
    alpha 0.7
    pause 0.02
    alpha 1.0

#define config.debug_sound = True

image ambrose glitch:
    "ambrose_costume.png"
    pause 0.1
    "ambrose_default.png"
    pause 0.1
    repeat

image alana glitch:
    "alana_costume.png"
    pause 0.13
    "alana_default.png"
    pause 0.09
    repeat

transform carriage_glitch_loop:
    matrixcolor SaturationMatrix(2.5)
    linear 0.25 matrixcolor SaturationMatrix(0.0)
    linear 0.25 matrixcolor SaturationMatrix(2.5)
    repeat




label carriage_3_start:

    $ wait_time = time_until_next_beat(carriage_2)
    $ renpy.pause(wait_time, hard=True)

    scene black with Dissolve(transition_fade_out_time)
    $ transition_to_next_carriage(carriage_2, carriage_3)
    $ renpy.music.set_audio_filter("music", af.Lowpass(400), replace=True)
    $ renpy.pause(transition_hold_time, hard=True)

    scene bg carriage_3 with Dissolve(transition_fade_in_time)
    $ renpy.pause(transition_fade_in_time, hard=True)


    show crow default at right
    with slow_dissolve


    "The door groans in protest as it slides shut behind me."
    $ renpy.play(audio.door_open_sound)
    $ renpy.music.set_audio_filter("music", af.Lowpass(4000), replace=True, duration=2.0)

    crow "Now there is no hope of that door ever getting fixed.."

    remy "What do you mean?"

    crow "Nothing, nothing. Do you smell that?"

    "I take a deep breath, the smell of stale pizza, mixed with fresh flowers emanate from across the space."

    crow "The scent of unresolved business."

    remy "This place ... it feels familiar."
    remy "A studio."
    remy "I can feel the bass line of a track vibrating through the floorboards."

    crow "Then you know what to do Remy."
    crow "Find the source of that music."
    crow "Put the final pieces together."
    crow "Don't look at me like that, Chop-chop, time's ticking."

    hide crow default
    with slow_dissolve

    "Crow steps into the shadows, leaving me alone in the studio. I take a deep breath and begin to explore the space."

    show ambrose costume at left, background_depth
    show alana costume at right, background_depth
    with slow_dissolve

    "Mumbling comes from one side of the carriage, and I can see a figure hunched over a keyboard."
    "They stare incessantly at the computer monitor tweaking, adjusting and starting and stopping the music constantly."
    "Behind, a young woman flexed her hand and stares out the smudged window, seemingly wishing the rain to come inside."
    "A stack of blinking tech to her side begs for her attention, willingly being ignored."
    "Perched haphazardly to my right, an old weathered keyboard lays broken and mid repair."
    "Wires strewn across the floor, seemingly searching for a place to call home."
    "While a well worn in couch to my left, niggles at memories I can't quite place."

    jump carriage_3_actions


label carriage_3_actions:
    $ carriage_3_actions_since_alana_denial += 1
    hide remy default
    with slow_dissolve

    if remembers_ambrose:
        show ambrose default at left, background_depth
    else:
        show ambrose costume at left, background_depth
    with slow_dissolve

    if remembers_alana:
        show alana default at right, background_depth
    else:
        show alana costume at right, background_depth
    with slow_dissolve

    menu:
        "Investigate the keyboard, something sings to me about it." if not visited_keyboard:
            $ carriage_3_actions_taken += 1
            jump go_to_keyboard

        "Settle into the couch, perhaps something will come to me." if not couch_reward_done:
            $ carriage_3_actions_taken += 1
            jump go_to_couch

        "Approach the producer at his desk." if not visited_keyboard:
            $ carriage_3_actions_taken += 1
            jump go_to_ambrose

        "Approach Ambrose at his desk." if visited_keyboard and not reach_through_done:
            $ carriage_3_actions_taken += 1
            jump go_to_ambrose

        "Approach the girl at the window." if not visited_keyboard:
            $ carriage_3_actions_taken += 1
            jump go_to_alana

        "Approach Alana at the window." if visited_keyboard and not alana_heard_mix:
            $ carriage_3_actions_taken += 1
            jump go_to_alana

        "Leave the studio." if visited_keyboard:
            if not reach_through_done and not alana_heard_mix:
                "The studio's still a mess. Ambrose's mix is a wreck, and Alana barely looks at me."
                "But maybe some things don't get fixed tonight."
            elif not reach_through_done:
                "Ambrose is still staring at that broken mix, but I've made my peace with Alana."
            elif not alana_heard_mix:
                "Alana's still guarded, but the mix Ambrose needed is finally right."
            else:
                "The studio suddenly grows quiet."
                "Ambient tracks humming perfectly in sync."
                "There's nothing left to uncover here."

            hide alana costume
            hide alana default
            hide ambrose costume
            hide ambrose default
            with slow_dissolve

            show crow default at right
            with slow_dissolve
            crow "Interesting, interesting..."

            jump go_to_determine_outcome




label go_to_keyboard:
    scene bg carriage_3 at carriage_desaturated
    with Pixellate(0.3, 4)

    show remy glitch at center, glitch_flicker zorder 10

    "A sense of longing sweeps across my soul as I step towards the keyboard."
    "The memory of once connecting deeply with the instrument on a profound level—notes"
    "Pulses, and chords all syncing seamlessly with my mind—floods back."
    "I go to trace my fingers upon the keys, tracing a path to the cybernetic connection port."


    crow "I wouldn't touch that if I were you..."

    "Crow's voice whispers gently from the shadows"
    "But the pull of the keyboard is too strong to resist."
    "..."
    "As my fingers reach for the mangled connection port"
    "Shivers of energy radiate up and down my arms."
    "The familiar sensation of syncing my consciousness with a mechanical device floods my nervous system."

    "{b}{size=+5}... CONNECTION ESTABLISHED ...{/size}{/b}"
    $ renpy.play("<volume 0.5>audio/sfx_connection_stinger.ogg")

    show crow default at right
    with slow_dissolve
    crow "Now this is interesting."
    hide crow default
    with slow_dissolve


    show bg carriage_3 at carriage_tinted_glitch
    with Pixellate(0.3, 8)

    "A strange, intermittent pulse vibrates throughout me."
    with Pixellate(0.3, 8)

    "Digital wires snake up my arm from the connection port"
    with Pixellate(0.3, 8)

    "Diving painlessly into my skin and knotting themselves around invisible bones."

    with Pixellate(0.3, 8)
    $ play_on_beat("audio/sfx_glitch_crunch.ogg", carriage_3, volume=1.0)
    with hpunch

    "Each knot sparks an explosion of ones and zeros in front of me"

    with Pixellate(0.3, 2)

    "A technicolor landscape of flashing colors and numbers."
    with Pixellate(0.3, 8)

    "As the knotting slows, the flashes of color slowly settle back into the known reality of the carriage."
    "The keyboard no longer looks in disarray"
    "Wires are neatly packed away, and the connection port glistens as if fresh off the sales floor."


    show bg carriage_3 at carriage_default
    with Pixellate(0.3, 20)

    hide remy
    hide ambrose
    hide alana
    show remy default at center zorder 10

    show crow default at right
    with slow_dissolve

    crow "Welcome back Remy. Seems like the cyber world is able to interface with those left here."

    remy "Interface?"

    crow "Have you seen your hand?"

    "My hand, it seemingly glitches in and out of existence."
    "Blocks of color and numbers now confirm my form."
    "Pressing a key on the keyboard produces a sustained violin note."

    crow "A ghost in the machine, what a novel idea."

    hide crow default
    show ambrose default at left, background_depth
    show alana default at right, background_depth
    with slow_dissolve
    alana "{b}{size=+5}No, it can't be.{/size}{/b}"

    "... the note sustains a moment longer before I release the"
    "A melancholic reverb tail dances through the space"

    $ play_on_beat("audio/c3_fsharp_stinger.ogg", carriage_3, volume=vol_cello_stinger)
    alana "F#, Stratinadia preset."
    alana "Ambrose, did you hear that?"

    "The girl at the window turns directly to face the keyboard."
    "Bleary, tear stained eyes focused directly at me..." 
    "Her dark eyes tear stained and heavy with grief."

    alana "Ambrose! Do you see this?"

    "..."

    alana "Ambrose you data nugget! Look!"

    "A groan and slam of the keyboard stops the music temporarily and the figure known as Ambrose "
    "swivels their chair with a creak to look at the girl's outstretched arm."

    ambrose "Alana, what are you.."

    "Both pause, staring at me."

    pause(1.0)

    alana "Tune your specs Ambrose, you see it right?"

    "I can see Ambrose fidgeting with his temple, fingers dialing in some setting in his cybernetic implant."

    ambrose "{i}Alana, are you seeing what I am seeing?{/i}"


    $ remembers_alana = True
    $ remembers_ambrose = True
    $ visited_keyboard = True
    $ twins_trust += 2
    $ check_studio_music()


    hide alana costume
    hide alana default
    hide alana glitch
    hide ambrose costume
    hide ambrose default
    hide ambrose glitch
    with slow_dissolve

    jump carriage_3_actions


label go_to_couch:
    show remy default at center zorder 10
    hide alana costume
    hide alana default
    hide alana glitch
    hide ambrose costume
    hide ambrose default
    hide ambrose glitch
    with slow_dissolve

    "Walking over to the couch, propped up on apple boxes against the left side of the carriage."
    "The fabric is worn thin, and sinking into the cushions feels like falling back through time."

    if remembers_juno and visited_keyboard and not holds_lucky_object:
        $ holds_lucky_object = True

        "Warmth grazes the back of my head while I stare up at the ceiling, soaking in the memories locked in the couch."

        play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
        juno "Meow."

        show juno costume at juno_reveal
        "Juno hops from the back of the couch with a gentle thup."
        "Executing a beautiful cat-cow stretch." 
        "Juno immediately starts pawing at a tear in the cushion."

        "{color=#36CDD4}{b}Item Acquired:{/b} You found your lucky Nonctothrom.{/color} The weighty, cool metallic object feels peacefully at home."

        remy "Juno, you saucy cat. You always did love digging into this couch. Thank you for hiding this for me."
        play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow

        hide juno costume
        with slow_dissolve

    else:
        "The faint scent of old fabric and dust fills the air, but nothing immediately jumps out at me."

    "I close my eyes, letting the heavy bassline vibrating through the floorboards pull me deeper into a trance."

    # regular options
    if remembers_ambrose and remembers_alana:
        "The warmth of the couch reminds me of late nights spent scribbling lyrics"
        "And testing chord progressions."
        "Ambrose would be crashed out on the armrest, snoring over a laptop, while Alana paced back and forth near the window."
        "Working out our next gig or designing the latest video content for the show."
        "This couch wasn't just furniture."
        "It was the designated crash pad for our production family."

        remy "We practically lived on this thing when we were finalizing the album..."

        if not couch_reward_done:
            $ couch_reward_done = True
            $ twins_trust += 2
            $ check_studio_music()

    elif remembers_alana:
        "The texture of the couch brings back a vivid memory of Alana..." 
        "...sitting cross-legged right where I'm sitting."
        "She had a sucker in her mouth and she was lost in her cybernetic vision..." 
        "...plotting and planning the next virtual integration of the show."

        "I remember her smile clearly, seeing her work invisible shapes and structures into animatics and visual effects."
        "Her sketches loose-leaf on the table were merely decoration to the artwork that was evolving in her mind."
        "Alana. Our virtuous designer, manager, and... my love."

        "The memory of nights spent cuddled up on the couch..."
        "Notes of bubblegum and vanilla radiating off her sweater and hair completely overwhelms my senses."
        "A deep ache radiates from my heart and my glitching form pauses..."

        with Fade(0.3, 0.1, 0.3, color="#FF6FCF")
        with Fade(0.3, 0.1, 0.3, color="#36CDD4")

        "...Alana..."
        "The fearless, smart, and creative girl who stole my heart..." 
        "...while simultaneously nicking my wallet at that fateful club three years ago."

        show crow default at right
        with slow_dissolve

        crow "Hmm hm! You two had a good thing going. She will never be the same after you left, kiddo."

        hide crow default
        with slow_dissolve

        if not couch_reward_done:
            $ couch_reward_done = True
            $ twins_trust += 1
            $ check_studio_music()

    elif remembers_ambrose:
        "A specific image flashes behind my eyes, glitching sporadically, but clear enough to feel alive."
        "Ambrose sitting right here aggressively pounding on a beat pad and handing me a pair of headphones."

        "I can almost hear his voice telling me he's pretty sure this beat is the one..." 
        "...but maybe needs some space in the 4-5k range."
        "..."
        "The memory of the guy at the desk feels completely real now even if the woman by the window remains a shadow."

        if not couch_reward_done:
            $ couch_reward_done = True
            $ twins_trust += 1
            $ check_studio_music()
    else:
        "A heavy weight presses down on my chest as I sit in silence."
        "I get the distinct feeling that I spent countless hours in a space just like this..." 
        "surrounded by people who cared about me."
        "..."
        "But their faces and names are trapped behind a wall of thick static."

        remy "Why does a piece of junk couch make me feel so incredibly lonely?"

    "I take a deep breath, pushing myself up off the soft cushions, and step back to the center of the studio."

    hide remy
    with slow_dissolve

    jump carriage_3_actions


label go_to_ambrose:
    show remy default at right, remy_flipped zorder 10
    hide alana costume
    hide alana default
    hide alana glitch
    with slow_dissolve

    if remembers_ambrose:
        show ambrose default at left, background_depth
        with slow_dissolve
    else:
        show ambrose costume at left, background_depth
        with slow_dissolve

    if not visited_keyboard:
        "Unintelligible grumbling comes from the desk, something about a snare and a mix being too muddy."
        "I try to lean over his shoulder, but he looks right through my transparent shape, completely focused on his monitor."

        crow "Don't think you are going to get through to him that way, kiddo."
        crow "Find a way to tune into this carriage first."

        jump carriage_3_actions

    if alana_shocked:
        ambrose "Whoa, Alana, watch the gear! What's got you so.."

        "Ambrose freezes mid-sentence as his eyes track from the smashed journal on the floor up to my glitching form."

        ambrose "So it wasn't a glitch..."
        pause(1.0)
        ambrose "Remy? It's really you?"

        $ alana_shocked = False
        $ ambrose_shock_dx_done = True
        if not reach_through_done:
            $ ambrose_angry = True
        jump proceed_to_ambrose_mixing

    if holds_lucky_object and not ambrose_drop_done:
        "A rather weighty thud surprises Ambrose as I drop the Nonctothrom..."
        "Right on top of a day-old pizza slice sitting on his desk."

        ambrose "{color=#36CDD4}{b}{size=+5}What the actual...?!{/size}{/b}{/color}"

        "I stifle a laugh as Ambrose nearly falls out of his chair in shock, knocking a slider to max on the mixing console."
        "An ear-splitting shriek hums as a feedback loop causes Ambrose to swing wildly at the faders in an attempt to quell the noise." with hpunch

        alana "Ugh, get it together, 'BRO'..."

        "Alana has her ears covered and is staring out the window, a grimace on her face."
        "Ambrose quickly remedies the sound, muting everything, and turns to look at his desk."

        ambrose "Where the heck did this come from?"

        "As he turns the Nonctothrom over in his hand he holds it up." 
        "Staring briefly at it only to focus slowly on the glitching spectral form behind it."

        ambrose "I can't believe it, I must have my tuning off."
        ambrose "Alana, did you make any changes to our shared tune drive recently?"

        "Ambrose seems to fidget with his hand and tries to calibrate..." 
        "His synapses waving sporadically and adjusting invisible knobs."

        ambrose "No, no... Remy? No way, that can't be you."
        ambrose "It must be a hiccup in the rendering synapse, crossed with a damaged memory matrix."

        "He slumps back into his chair..." 
        "A deep sadness etched across his face as he tries to work out the bugged code."
        "He palms the toy in his hand..." 
        "Rolling it between his fingers while he furrows his eyebrows, intent on adjusting the tuning."

        ambrose "Hmm, what the heck... it's all set correctly."

        $ ambrose_drop_done = True
        $ twins_trust += 1
        $ check_studio_music()
        jump carriage_3_actions

    jump proceed_to_ambrose_mixing

label ambrose_after_rant:
        ambrose "What the heck, Alana?! You trying to fry the whole deck?!"

        "Ambrose rubs his eyes as he swivels around and stands from his chair." 
        "Bending to pick up the remnants of the broken journal, a sigh escapes his lips."

        ambrose "Hey man, let her be. You know how she gets. She just needs more time."
        ambrose "She is right, though. You really left us in a bad spot."

        "..."
        pause(1.0)
        "A quick flick of the wrist and Ambrose tosses the smashed journal into the bin under his desk."

        ambrose "Well, I guess it's not like you died on purpose. But still, this sucks."

        "Ambrose settles back into his chair, shoulders heavy with grief, and he begins fiddling with the computer."

        $ alana_angry = False
        jump carriage_3_actions


label proceed_to_ambrose_mixing:

    if reach_through_done:
        ambrose "The mix is finally sitting right. Whatever you did, Remy... thank you."
        jump carriage_3_actions

    if not ambrose_shock_dx_done:
        $ ambrose_shock_dx_done = True
        $ ambrose_mood_roll = renpy.random.choice(["shock", "unbothered"])

        if ambrose_mood_roll == "shock":
            ambrose "No, that's just my brain wishing Remy was telling me to tune the kick track."
            jump carriage_3_actions
        else:
            "Ambrose blinks heavily, rubbing at his temple implants as if rubbing away a visual artifact, before turning back to his screen."

    if ambrose_angry:
        $ ambrose_angry = False
        $ twins_trust += 1
        $ check_studio_music()
        "Ambrose yanks his headphones off, throwing them in anger onto the desk." with hpunch
        "The plastic cracks against the wood."

        ambrose "{b}{size=+5}O.M.G. the high end is completely washed out, Remy!{/size}{/b}"
        ambrose "You left the drum bus ungrouped and the master is clipping!"
        ambrose "Now you expect me to clean up this muddy mix by myself?"
        ambrose "{b}{size=+5}You always did this, leaving mid-mixdown!{/size}{/b}"
        ambrose "I swear you did this on purpose."
        ambrose "You stepped into the net, fried your core, and left me to drag this album across the finish line alone."

        remy "Ambrose, I didn't have a choice..."

        pause(1.0)

        ambrose "Don't talk! Your audio profile is artifacting anyway."
        ambrose "You're just static, Remy. You're just noise in my ears."

        jump carriage_3_actions

    "Ambrose doesn't look at me..."
    "He just keeps staring at the monitor, looping a 4-bar snare pattern until it loses all meaning."

    ambrose "It's too muddy. It's all too muddy now..."
    ambrose "The low end is swallowing the track whole, Remy."

    "Ambrose glances at me, then back at the screen. He can see me. He just can't see a way out of this mix."

    menu:
        "Reach through the console and let your ghostly fingers rest on the digital faders.":
            $ twins_trust += 2
            $ check_studio_music()
            $ reach_through_done = True

            "I extend my hand, watching my fingers phase clean through the physical deck and drop straight into the digital audio workstation software."
            "A strange, icy chill sweeps through the mixing desk as my presence grips the ungrouped drum tracks."
            "Instinct takes over and my hands slide upward, separating frequencies and pulling down the clipping master volume."
            "The suffocating mud disappears instantly. A crisp, driving, thunderous rhythm erupts from the studio subwoofers shaking the floorboards."

            pause(1.5)

            ambrose "{color=#36CDD4}{b}{size=+5}What the actual...?!{/size}{/b}{/color}"
            ambrose "The drum bus just grouped itself?"
            ambrose "No, that compression chain on the rack is..."
            pause(0.5)
            ambrose "Remy...? If you're haunting this deck, do that again. Please. I can't finish this album without you."

            jump carriage_3_actions

        "Step away from the desk and leave him to his grief.":
            "I pull my hand back, leaving the track trapped in its hollow, broken loop."
            jump carriage_3_actions


label go_to_alana:
    show remy default at center zorder 10
    hide ambrose costume
    hide ambrose default
    hide ambrose glitch
    with slow_dissolve

    if remembers_alana:
        show alana default at right, background_depth
    else:
        show alana costume at right, background_depth
    with slow_dissolve


    if not visited_keyboard:
        "I approach the girl at the window, but she doesn't even blink." 
        "Her eyes are fixed entirely on the rain outside." 
        "Her cybernetic implants gently pulsing a dull, rhythmic blue."
        "I reach my hand out toward her shoulder, but it passes right through her jacket like cold mist."

        remy "Alana... can you hear me?"

        "She shivers slightly rubbing her arms as if a sudden draft swept through the studio..." 
        "...she remains completely oblivious to my presence."

        "..."
        "..."

        crow "Save your breath, kiddo."
        crow "You're just background radiation to her right now."
        crow "You need to find a way to plug into this world first."

        jump carriage_3_actions

    if remembers_ambrose:
        show ambrose default at left, background_depth
    else:
        show ambrose costume at left, background_depth
    with Dissolve(0.3)

    if alana_angry and carriage_3_actions_since_alana_denial < 2:
        "Alana won't look at me. She's still processing what just happened."
        jump carriage_3_actions

    if alana_angry and carriage_3_actions_since_alana_denial >= 2:
        "Alana glares directly at me, her ocular implants flashing a sharp, volatile crimson." 
        "The thin techno journals sitting near her shimmer violently..." 
        "...twisting like jagged shapes oriented directly at me."

        if alana_stage == 2 and not alana_heard_mix:
            alana "{b}{size=+5}You proved it's you, and that just makes this worse.{/size}{/b}"
        else:
            alana "{b}{size=+5}You absolute piece of trash, how dare you come back?{/size}{/b}"

        alana "Glitching and dragging us all right back into the pain of losing you!"
        alana "You were never supposed to come back!"
        alana "You were supposed to just go and leave us alone with more work than we could manage"
        alana "And now we have to deal with this shit as well!"
        alana "{b}{size=+5}I hate you! I hate what you did to us!{/size}{/b}" with hpunch
        alana "We can't pay rent, we are eating stale pizza, and Ambrose hasn't finished a track in three days! THREE DAYS!" 

        "..."
        pause(1.0)

        "The journals strewn around her light up in reds and oranges reflecting Alana's rising temper."

        with vpunch

        "They practically rattle with the energy in the carriage."
        "I can see the raw anger welling up inside her."

        "..."

        "Suddenly, her shoulders slump."
        "The journal lights fade out completely..." 
        "She collapses against the window sill mindlessly toying with an empty can." 
        "A tear slides painfully down her crystalline face."

        alana "{i}I..I miss you, Remy.{/i}"

        "Tears errupt, following the loney soldier that first marched toward her chin, carrying smudged makeup and memories..."
        "Late nights setting up shows..."
        "Walks in nearby parks waiting for a set."
        "..."
        pause(1.0)

        "Sitting in green rooms and laughing at Ambrose together or sharing a quick kiss before walking out to the decks."

        "Longing shatters my heart..." 
        "My glitches become grayscale and erratic as warmth, anger, and fear all smash together..."
        "A digital ocean swirling around me."
        "..."

        "I reach out to comfort her, to hold her close and tell her everything will be okay."
        "She turns away and stares back out the window. As my hand passes through her shoulder."
        "..."
        pause(1.0)
        "She didn't even shiver."
        "..."
        pause(1.0)

        $ twins_trust += 1
        $ alana_angry = False
        $ alana_stage = 3
        $ check_studio_music()

        jump ambrose_after_rant

    if alana_stage == 0:
        jump alana_shock

    if alana_stage == 1:
        $ check_studio_music()
        jump alana_denial

    if reach_through_done and not alana_heard_mix:
        jump alana_acceptance

    jump alana_filler


label alana_shock:
    $ alana_shocked = True
    $ alana_stage = 1


    alana "Ambrose... he's still here. Tell me you see him too."

    "Alana steps back, her eyes wide as she looks at my glitching hand."
    "I can sense a pool of emotions bubbling up within her."
    "Her hands shake so hard a journal flies from her fingers smashing against the wall near Ambrose."

    jump go_to_ambrose


label alana_denial:
    $ alana_stage = 2
    $ alana_angry = True

    alana "It's a glitch. My implants are just ghosting."
    alana "You aren't real, Remy. You're just... a projection."

    "I can see the processes executing in her chipped eye set." 
    "Little ants of light flicker up and down her arm and fingers."

    alana "If you're really here, prove it."
    alana "The lead synth melody for the bridge..."
    pause(0.5)
    alana "The one we argued about for three hours."
    alana "What was the progression?"

    menu:
        "Interface with her terminal and inject the correct melody patch.":
            $ twins_trust += 2
            $ check_studio_music()

            "I wave my glitching hand over her blinking techno journal stack."
            "Streams of code emanate from my fingertips directly into the hardware moving the physical keys and faders on the synth."
            "A brilliant, soaring synth melody erupts from the studio monitors, perfectly harmonizing with the background bassline."

            alana "{color=#36CDD4}The E-minor progression... with the delayed decay.{/color}"
            alana "Oh god, it really is you."

            "She covers her mouth, tears instantly spilling over her fingers as the melody fills the space between us."

            jump carriage_3_actions

        "Stay silent and let her believe it's a glitch.":
            $ twins_trust -= 1
            $ check_studio_music()

            remy "Maybe it's better if she doesn't know..."
            pause(1.0)
            alana "See? Static. Just noise in the system."

            jump carriage_3_actions


label alana_acceptance:
    $ alana_heard_mix = True
    $ twins_trust += 1
    $ check_studio_music()

    "The thunderous rhythm of the corrected mix still vibrates violently through the floorboards."
    "Alana stares at the studio monitors, then turns her focus slowly toward me, her arms crossed tight."

    alana "That track... you always said the low end needed presence."
    alana "I hear you, Remy. I hear you in the music."

    jump carriage_3_actions

label alana_filler:
    $ alana_filler_pick = renpy.random.choice(["ignore", "ambrose", "window"])

    if alana_filler_pick == "ignore":
        crow "I don't think you will get any more from her, Remy."

        alana "Where did I leave my drink?"
        alana "This rain is sapping any energy I had left in me."

        "She stands and searches through a pile of notes and leftover chip bags, not noticing my presence in the least bit."

    elif alana_filler_pick == "ambrose":
        crow "I don't think you will get any more from her, Remy."

        ambrose "Ugh, this low end will just not sit right."

        "Neither individual puts much stock into my presence, they each fall back into their own worlds."

    else:
        "Alana remains transfixed by the window, her cybernetic implants pulsing a soft cerulean blue."
        "She has nothing left to say to the static."

    jump carriage_3_actions



label go_to_determine_outcome:
    hide ambrose
    hide alana

    if ((juno_trust + madge_trust + twins_trust)) >= ending_threshold_neutral:
        if ((juno_trust + madge_trust + twins_trust)) >= ending_threshold_good:
            crow "Hmm hm! I guess you really did know what you were doing."
            crow "Found family... a very powerful thing indeed."
            $ play_studio_full_mix()
            jump good_ending

        crow "A bit bitter, a bit sweet."
        crow "They know you were here, but some ghosts are better left undisturbed."

        jump neutral_ending

    else:
        crow "It's best we keep moving, kiddo. They seem to have forgotten already."
        jump bad_ending
