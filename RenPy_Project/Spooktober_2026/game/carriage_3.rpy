label carriage_3_start:
    "The door groans in protest as I try to gently close it behind me."

    crow "Now there is no hope of that door ever getting fixed.."
    
    remy "What do you mean?"
    
    crow "Nothing, nothing. Do you smell that?"

    "I take a deep breath, the smell of stale pizza, mixed with fresh flowers emanate from across the space"

    crow "The scent of unresolved business."

    remy "This place ... it feels familiar. A studio. I can feel the bass line of a track vibrating through the floorboards."

    crow "Then you know what to do Remy. Find the source of that music. Put the final pieces together."
    crow "Don't look at me like that, Chop-chop, time's ticking."

    "Crow steps into the shadows, leaving me alone in the studio. I take a deep breath and begin to explore the space."
    "Mumbling comes from one corner of the room, and I can see a figure hunched over a keyboard. They stare incessantly at the computer monitor, tweaking, adjusting and starting and stopping the music constantly."
    "Behind, a young woman flexed her hand and stares out the smudged window, seemingly wishing the rain to come inside."
    "A stack of blinking tech to her side begs for her attention, willingly being ignored."
    "Perched haphazardly to your right, an old weathered keyboard lays broken and mid repair, wire's strewn across, seemingly searching for a place to call home."
    "While a well worn in couch to your left, niggles at memories you are not quite sure of."

    jump carriage_3_actions

#primary interaction zone
label carriage_3_actions:
    menu:
        set carriage_3_menuset
        remy "What should I check out first?"

        "Investigate the keyboard, something sings to you about it.":
            $ carriage_3_actions_taken += 1
            jump go_to_keyboard

        "Settle into the couch, perhaps something will come to you.":
            $ carriage_3_actions_taken += 1
            jump go_to_couch

        "Approach the producer at his desk.":
            $ carriage_3_actions_taken += 1
            jump go_to_ambrose

        "Approach the girl at the window":
            $ carriage_3_actions_taken += 1
            jump go_to_alana


# onetime event that unlocks remembering alana and ambrose as well as gaining the cyber interface skill
label go_to_keyboard:

    "A sense of longing sweeps across your soul as you step towards the keyboard."
    "The memory of once connecting deeply with the instrument on a profound level, notes, pulses and chords all synced seamlessly with your consciousness,"
    "Allowing your fingers to dance upon the keys. Queuing, syncing, playing tones, clips, loops and beats."

    crow "I wouldn't touch that if I were ..."
    
    "Crow's voice gently whispered from the shadows, but the calling of the keyboard deeply calls to you."
    "As you reach for the now mangled connection port, shivers of energy radiate up and down your arms,"
    "Familiar feelings of syncing consciousness with mechanical device floods your system, the keyboard wires lurch towards your figure."
    "Unable to pull your hand back in time, the wires engulf your outstretched hand"
    
    crow "Now this is interesting"
    
    "A strange intermittent pulse vibrates through your core. As wires snake up your arm, diving painlessly into your core and knotting themselves around your center."
    "Each knot, sparks a connection behind your eyes, exploding into a technicolor landscape of flashing colors and shapes."
    "As the knotting slows down, and flashes of color settle into the known reality of the carriage." 
    "The keyboard no longer looks in disarray, wire neatly packed in and the connection port glistening as if fresh of the sales floor."

    crow "Welcome back Remy, seems like the cyber world is able to interface with those left here."

    remy "Interface?"

    crow "Have you seen your hand?"

    "As you look at your hand, it seemingly glitches in and out of existence. Blocks of color blink in and out."
    "Pressing a key on the keyboard produces a sustained violin note."

    crow "A ghost in the machine, what a novel idea."

    alana "Ambrose, did you feel that?"

    "The girl at the window turns directly to face the keyboard, bleary, tear stained eyes focused directly on you"

    alana "Ambrose! Do you see this?"

    alana "Ambrose you data nugget! Look!"

    "A might groan and a slam of keyboard stops the music temporarily and the figure known as" 
    "Ambrose swivels their chair with a creak to look at the girls out stretched arm."

    ambrose "Alana, what are you.."
    
    "Both pause, staring at you."

    alana "Tune your specs Ambrose, you see it right?"

    "You can see Ambrose fidgeting with his temple, fingers dialing in some setting in his cybernetic implant."

    ambrose "Alana, are you seeing what I am seeing?"

    $ remembers_alana = True
    $ remembers_ambrose = True
    $ visited_keyboard = True
    $ twins_trust += 2

    jump carriage_3_actions


label go_to_couch:
    "Walking over to the couch, propped up on apple boxes against the left side of the carriage."
    "The fabric is worn thin and sinking into the cushions feels like falling back through time."

    if remembers_juno == True and visited_keyboard == True and holds_lucky_object == False:
        $ holds_lucky_object = True

        "Warmth grazes the back of your head while you stare up at the ceiling, soaking in the memories locked in the couch."
        juno "meow"
        "Juno hops from the back of the couch, with a gentle thup."
        "Executing a beautiful cat cow, Juno immediately starts pawing at a tear in the cushion."

        "{b}Item Acquired:{/b} You found your lucky fidget spinner. The weighty cool metallic dodecahedron feels peacefully at home."

        remy "Juno you saucy cat. You always did love digging into this couch. Thank you for hiding this for me."

    else:
        "The faint scent of old fabric and dust fills the air, but nothing immediately jumps out at me."

    "I close my eyes, letting the heavy bassline vibrating through the floorboards pull me deeper into a trance."

    #regular options
    if remembers_ambrose and remembers_alana:
        "The warmth of the couch reminds you of late nights, scribbling lyrics and testing chord progressions."
        "Ambrose would be crashed out on the arm, snoring over a laptop, while Alana paced back and forth near the window, "
        "either working out our next gig or designing the latest video content for the show."
        "This couch wasn't just furniture. It was the designated crash pad for our production family."

        remy "We practically lived on this thing when we were finalizing the album..."

        $ twins_trust += 2
        jump carriage_3_actions

    elif remembers_alana:
        "The texture of the couch brings back a vivid memory of Alana sitting cross-legged right where I'm sitting."
        "She had a sucker in her mouth and she was lost in her cybernetic vision. Plotting and planning the next virtual integration of the show."
        "I remember her smile clearly, seeing her work invisible shapes and structures into animatics and visual effects."
        "Her sketches loose leaf on the table, merely decoration to the artwork that was evolving in her mind."
        "Alana. Our virtuous designer, manager and ..."
        "and my love."

        "The memory of nights spent cuddled up on the couch, notes of bubblegum and vanilla radiating off her sweater and hair, overwhelm your sense."
        "A deep ache, radiates from your heart and the glitching around you pauses, shimmering between a pinky, blue."
        "Alana, the fearless, smart and creative girl who stole your heart while nicking your wallet at the fateful club 3 years ago."
        
        crow "You two had a good thing going. She will never be the same after you."
        $ twins_trust += 1

    elif remembers_ambrose:
        "A specific image flashes behind my eyes, glitching sporadically, but clear enough to feel alive." 
        "Ambrose sitting right here, aggressively pounding on a beat pad and handing me a pair of headphones."
        "I can almost hear his voice telling me he's pretty sure this beat is the one. But maybe needs some space in the 4-5k range."
        "The memory of the guy at the desk feels completely real now, even if the woman by the window remains a shadow."
        $ twins_trust += 1

    else:
        # If the player remembers neither person yet
        "A heavy weight presses down on my chest as I sit in silence."
        "I get the distinct feeling that I spent countless hours in a space just like this, surrounded by people who cared about me."
        "But their faces and names are trapped behind a wall of thick static."
        remy "Why does a piece of junk couch make me feel so incredibly lonely?"

    "I take a deep breath, pushing myself up off the soft cusions, and step back to the center of the studio."

    #Back to menu hub
    jump carriage_3_actions


label go_to_ambrose:
    if alana_angry == True:
            # we came from a convo with Alana that took us to this
            #TODO - React to Alana Angry & decide if we should remove this option after or not
            ambrose "Hey man, let her be. You know how she get's. She just needs more time. She is right though. You really left us in a bad spot."
            ambrose "Well, I guess it's not like you died on purpose. But still, this sucks."

            "Ambrose settles back into his chair, shoulders heavy with grief and he begins fidlling with the computer."
            $ alana_angry = False
            jump carriage_3_actions

    elif alana_shocked == True:
            #TODO - React to Alana Shocked & decide if we should remove this option after or not
            # we came from a convo with Alana that took us to this
            "Ambrose reacing to Alana shocked"
            $ alana_shocked = False
            jump carriage_3_actions


    elif holds_lucky_object == True:
        #TODO - More text :)
        "The fidget toy makes a _____"

        ambrose "I can't beleive it, I must have my tuning off. Alana what settings did you tune to?"

        "Ambrose seems to fidget with his hand and tries to adjust his tuning. It looks a bit silly as he is waving sporadically, adjstuing invisible knobs"

        ambrose "No, no, no, no. Remy? No way, that can't be you."

        "He slumps back into his chair, a deep sadness etched across his face."
        "He palms the toy in his hand, rolling it between his fingers and staring intently at it."

        ambrose "Damn Remy, I can't beleive you are gone. We were so close bro. I'm gonna miss you homie."

        $ twins_trust += 1
        jump go_to_determine_outcome


    elif visited_keyboard == True and ambrose_shock_dx_done == False:
        $ ambrose_mood_roll = renpy.random.choice(["shock", "unbothered"])

        #percentage chance of getting the shock text once
        if ambrose_mood_roll == "shock":
            $ ambrose_shock_dx_done = True
            
            ambrose "No, that's just my brain wishing Remy was telling me to tune the kick."

        jump carriage_3_actions

    elif visited_keyboard == True and ambrose_angry == True:
        $ ambrose_angry = False
        $ twins_trust += 1

        "Ambrose yanks his headphones off, throwing them onto the desk. The plastic cracks against the wood."
        ambrose "O.M.G the high end is completly washed out, Remy! You left the drum bus ungrouped amd the master is clipping."
        ambrose "Now you expect me to clean up this muddy mix by mytself? You always did this, leaving mid mix down!"
        ambrose "I swear you did this on purpose. You stepped into the net, fried your core, and left me to drag this album across the finish line alone."

        remy "Ambrose, I didn't have a choice..."

        ambrose "Don't talk! Your audio profile is artifacting anyway. You're just... static, Remy. You're just noise in my ears."

        jump carriage_3_actions

    elif visited_keyboard == True:
        "Ambrose doesn't look at you. He just keeps staring at the monitor, looping a 4-bar snare sequence until it loses all meaning."
        ambrose "It's too moddy. it's all too muddy now..."
        "What anger might have been present seems to drain out of him, leaving nothing but a hollow shell hunched over the keys."
        
        jump go_to_determine_outcome

    else:
        #optionally add a few more nothingness options below and RNG them
        "Unitelligble grumbling, something about a snare and too muddy."
        crow "Don't think you are going to get through to him that way"

        jump carriage_3_actions


label go_to_alana:
    if alana_angry == True:
        #TODO: Alana Angry
        "dagger, eyes, grumpy"
        alana "You actual piece of trash, how dare you come back. glitching and dragging us all back into the pain of loosing you."
        alana "You were never supposed to come back, you were supposed to just go and leave us alone and with more work than we could manage and now we have to deal with this shit as well."
        alana "I hate you, I hate what you did to us, we can't pay rent, we are eating stale pizza and Ambrose hasn't finished a track in 3 days! 3 DAYS!"
        
        "..."

        "Daggers that danced around her head, materialized by cybernetic magic, fell to her side. Deflated and afraid."
        alana "I..I miss you Remy."

        "Tears streak down her pale face, carrying smudged makeup and memories of late nights setting up shows, of walks in nearby parks waiting for a set."
        "Sitting in the green rooms, laughing at Ambrose together or sharing a quick kiss before walking out to the decks."
        "Longing, shatters your heart, glitches become greyscale and erratic, warmth, anger and fear all smash together in a digital ocean swirling around you."
        "You reach out, to comfort her, to hold her close and tell her everything will be ok."
        "She turns away and stares out the window.."
        "..."

        jump go_to_ambrose

    if len(alana_available_moods) > 0:
        $ alana_mood_roll = renpy.random.choice(alana_available_moods)
        $ alana_available_moods.remove(alana_mood_roll)

        if alana_mood_roll == "shock":
            $ alana_shocked = True
            alana "s"
            jump go_to_ambrose

        elif alana_mood_roll == "denial":
            $ alana_denial_mood_roll = renpy.random.choice(alana_available_denial_moods)
            $ alana_available_denial_moods.remove(alana_denial_mood_roll)

            #TODO - Fill in Denial text for Alana
            alana "Denial option"

            if alana_denial_mood_roll == "bargaining":
                #TODO - Alana bargaining text
                jump go_to_determine_outcome

            elif alana_denial_mood_roll == "crow":
                $ alana_denial_mood_roll_b = renpy.random.choice(alana_available_denial_moods_b)
                $ alana_available_denial_moods_b.remove(alana_mood_roll_b)

                crow "I don't think you will get any more from her"

                if alana_denial_mood_roll_b == "ignore":
                    alana "Where did I leave my drink? This rain is sapping any energy I had left in me."

                    "She stands and searches through a pile of techno notes and leftover chip bags. Not noticing you in the least bit."

                    jump go_to_determine_outcome

                elif alana_denial_mood_roll_b == "ambrose":
                    ambrose "Ugh, this low end will just not sit right."

                    "Neither individual puts much stock into your presence as they each fall back into their own worlds."

                    jump go_to_determine_outcome

            jump carriage_3_actions

        jump carriage_3_actions
    else:
        #TODO if no more Alana options
        "lorem ipsum"

    jump carriage_3_actions


label go_to_determine_outcome:
    if twins_trust >= 5:
        "They believe in you"
        crow "something pithy"
        jump go_to_acceptance
    else:
        jump bad_ending


label go_to_acceptance:
    #TODO: depending on math crow says something
    #this is also where we determine which of the remaining two win conditions we select
    return