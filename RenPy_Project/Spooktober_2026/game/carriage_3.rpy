# init variable on file/game start and do not store it, but allow us to use it in different functions
default ending_trust_calculation = 0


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

    $ check_studio_music()

    "Mumbling comes from one corner of the room, and I can see a figure hunched over a keyboard. They stare incessantly at the computer monitor, tweaking, adjusting and starting and stopping the music constantly."
    "Behind, a young woman flexed her hand and stares out the smudged window, seemingly wishing the rain to come inside."
    "A stack of blinking tech to her side begs for her attention, willingly being ignored."
    "Perched haphazardly to my right, an old weathered keyboard lays broken and mid repair, wires strewn across, seemingly searching for a place to call home."
    "While a well worn in couch to my left, niggles at memories I can't quite place."

    jump carriage_3_actions


label carriage_3_actions:
    menu:
        set carriage_3_menuset
        remy "What should I check out first?"

        "Investigate the keyboard, something sings to me about it.":
            $ carriage_3_actions_taken += 1
            jump go_to_keyboard

        "Settle into the couch, perhaps something will come to me.":
            $ carriage_3_actions_taken += 1
            jump go_to_couch

        "Approach the producer at his desk.":
            $ carriage_3_actions_taken += 1
            jump go_to_ambrose

        "Approach the girl at the window":
            $ carriage_3_actions_taken += 1
            jump go_to_alana

    # If all options are exhausted, default to the text below
    "The studio suddenly grows quiet, the ambient tracks humming perfectly in sync. There's nothing left to uncover here."

    crow "Interesting, interesting..."

    jump go_to_determine_outcome



# onetime event that unlocks remembering alana and ambrose as well as gaining the cyber interface skill
label go_to_keyboard:

    "A sense of longing sweeps across your soul as I step towards the keyboard."
    "The memory of once connecting deeply with the instrument on a profound level, notes, pulses and chords all synced seamlessly with my mind,"
    "I go to trace my fingers upon the keys, tracing a path to the cybernetic connection port."

    crow "I wouldn't touch that if I were ..."
    
    "Crow's voice gently whispered from the shadows, but the calling of the keyboard deeply calls to me."
    "As my fingers reach for the now mangled connection port, shivers of energy radiate up and down my arms,"
    "Familiar feelings of syncing consciousness with mechanical device floods my nervous system"

    "... CONECTION ESTABLISHED.."
    
    crow "Now this is interesting"
    
    "A strange intermittent pulse vibrates through out me. Digial wires snake up my arm from the connection port," 
    "diving painlessly into them and knotting themselves around invisible bones."

    "Each knot, sparks an explosion of ones and zeros in front of me, a technicolor landscape of flashing colors and numbers."
    "As the knotting slows down, slowly flashes of color settle into the known reality of the carriage." 
    "The keyboard no longer looks in disarray, wire neatly packed in and the connection port glistening as if fresh of the sales floor."

    crow "Welcome back Remy, seems like the cyber world is able to interface with those left here."

    remy "Interface?"

    crow "Have you seen your hand?"

    "My hand, it seemingly glitches in and out of existence. Blocks of color and numbers now confirm my form."
    "Pressing a key on the keyboard produces a sustained violin note."

    crow "A ghost in the machine, what a novel idea."

    alana "Ambrose, did you feel that?"

    "The girl at the window turns directly to face the keyboard, bleary, tear stained eyes focused directly at me, her dark eyes tear stained and heavy with grief."

    alana "Ambrose! Do you see this?"

    "..."

    alana "Ambrose you data nugget! Look!"

    "A groan and slam of the keyboard stops the music temporarily and the figure known as " 
    "Ambrose swivels their chair with a creak to look at the girls out stretched arm."

    ambrose "Alana, what are you.."
    
    "Both pause, staring at me."

    alana "Tune your specs Ambrose, you see it right?"

    "I can see Ambrose fidgeting with his temple, fingers dialing in some setting in his cybernetic implant."

    ambrose "Alana, are you seeing what I am seeing?"

    $ remembers_alana = True
    $ remembers_ambrose = True
    $ visited_keyboard = True
    $ twins_trust += 2
    $ check_studio_music() 

    jump carriage_3_actions


label go_to_couch:
    "Walking over to the couch, propped up on apple boxes against the left side of the carriage."
    "The fabric is worn thin, and sinking into the cushions feels like falling back through time."

    if remembers_juno and visited_keyboard and not holds_lucky_object:
        $ holds_lucky_object = True

        "Warmth grazes the back of my head while I stare up at the ceiling, soaking in the memories locked in the couch."
        juno "meow"
        "Juno hops from the back of the couch with a gentle thup."
        "Executing a beautiful cat-cow stretch, Juno immediately starts pawing at a tear in the cushion."

        "{b}Item Acquired:{/b} You found your lucky Nonctothrom. The weighty, cool metallic object feels peacefully at home."

        remy "Juno, you saucy cat. You always did love digging into this couch. Thank you for hiding this for me."

    else:
        "The faint scent of old fabric and dust fills the air, but nothing immediately jumps out at me."

    "I close my eyes, letting the heavy bassline vibrating through the floorboards pull me deeper into a trance."

    # regular options
    if remembers_ambrose and remembers_alana:
        "The warmth of the couch reminds me of late nights spent scribbling lyrics and testing chord progressions."
        "Ambrose would be crashed out on the armrest, snoring over a laptop, while Alana paced back and forth near the window, either working out our next gig or designing the latest video content for the show."
        "This couch wasn't just furniture. It was the designated crash pad for our production family."

        remy "We practically lived on this thing when we were finalizing the album..."

        $ twins_trust += 2
        $ check_studio_music() 
        jump carriage_3_actions

    elif remembers_alana:
        "The texture of the couch brings back a vivid memory of Alana sitting cross-legged right where I'm sitting."
        "She had a sucker in her mouth and she was lost in her cybernetic vision, plotting and planning the next virtual integration of the show."
        "I remember her smile clearly, seeing her work invisible shapes and structures into animatics and visual effects."
        "Her sketches loose-leaf on the table were merely decoration to the artwork that was evolving in her mind."
        "Alana. Our virtuous designer, manager, and... my love."

        "The memory of nights spent cuddled up on the couch, notes of bubblegum and vanilla radiating off her sweater and hair, completely overwhelms my senses."
        "A deep ache radiates from my heart, and my glitching form pauses, shimmering between pink and blue."
        "Alana. The fearless, smart, and creative girl who stole my heart while simultaneously nicking my wallet at that fateful club three years ago."
        
        crow "Hmm hm! You two had a good thing going. She will never be the same after you left, kiddo."
        $ twins_trust += 1
        $ check_studio_music() 

    elif remembers_ambrose:
        "A specific image flashes behind my eyes, glitching sporadically, but clear enough to feel alive." 
        "Ambrose sitting right here, aggressively pounding on a beat pad and handing me a pair of headphones."
        "I can almost hear his voice telling me he's pretty sure this beat is the one, but maybe needs some space in the 4-5k range."
        "The memory of the guy at the desk feels completely real now, even if the woman by the window remains a shadow."
        $ twins_trust += 1
        $ check_studio_music() 

    else:
        # If the player remembers neither person yet
        "A heavy weight presses down on my chest as I sit in silence."
        "I get the distinct feeling that I spent countless hours in a space just like this, surrounded by people who cared about me."
        "But their faces and names are trapped behind a wall of thick static."
        remy "Why does a piece of junk couch make me feel so incredibly lonely?"

    "I take a deep breath, pushing myself up off the soft cushions, and step back to the center of the studio."

    # Back to menu hub
    jump carriage_3_actions


label go_to_ambrose:
    if alana_angry:
            # we came from a convo with Alana that took us to this
            ambrose "What the heck, Alana?! You trying to fry the whole deck?!"

            "Ambrose rubs his eyes as he swivels around and stands from his chair. Bending to pick up the remnants of the broken journal, a sigh escapes his lips and I notice his shoulders sag, suggesting this is nothing new. It isn't."

            ambrose "Hey man, let her be. You know how she gets. She just needs more time. She is right, though. You really left us in a bad spot."

            "..."

            "A quick flick of the wrist and Ambrose tosses the smashed journal into the bin under his desk."

            ambrose "Well, I guess it's not like you died on purpose. But still, this sucks."

            "Ambrose settles back into his chair, shoulders heavy with grief, and he begins fiddling with the computer."

            $ alana_angry = False

            jump carriage_3_actions

    elif alana_shocked:

        ambrose "Whoa, Alana, watch the gear! What's got you so—"

        "Ambrose freezes mid-sentence as his eyes track from the smashed journal on the floor up to my glitching form."

        ambrose "No way... My optics must be completely fried. Remy? Is that... really you?"
        
        $ alana_shocked = False

        jump carriage_3_actions

    elif holds_lucky_object:
        "A rather weighty thud surprises Ambrose as I drop the Nonctothrom right on top of a day-old sandwich sitting on his desk."

        ambrose "What the actual—?!"

        "I stifle a laugh as Ambrose nearly falls out of his chair in shock, knocking a slider to max on the mixing console."
        "An ear-splitting shriek hums as a feedback loop causes Ambrose to swing wildly at the faders in an attempt to quell the noise."

        alana "Ugh, get it together, 'BRO'..."

        "Alana has her ears covered and is staring out the window, a grimace on her face."
        "Ambrose quickly remedies the sound, muting everything, and turns to look at his desk."

        ambrose "Where the heck did this come from?"
        "As he turns the Nonctothrom over in his hand, he holds it up, staring briefly at it only to focus slowly on the glitching spectral form behind it."

        ambrose "I can't believe it, I must have my tuning off. Alana, did you make any changes to our shared tune drive recently?"

        "Ambrose seems to fidget with his hand and tries to calibrate his synapses, waving sporadically and adjusting invisible knobs."

        ambrose "No, no... Remy? No way, that can't be you. It must be a hiccup in the rendering synapse, crossed with a damaged memory matrix."

        "He slumps back into his chair, a deep sadness etched across his face as he tries to work out the bugged code."
        "He palms the toy in his hand, rolling it between his fingers while he furrows his eyebrows, intent on adjusting the tuning."

        ambrose "Hmm, what the heck... it's all set correctly."

        $ twins_trust += 1
        $ check_studio_music() 
        jump carriage_3_actions

    elif visited_keyboard and not ambrose_shock_dx_done:
        $ ambrose_mood_roll = renpy.random.choice(["shock", "unbothered"])

        # percentage chance of getting the shock text once
        if ambrose_mood_roll == "shock":
            $ ambrose_shock_dx_done = True
            
            ambrose "No, that's just my brain wishing Remy was telling me to tune the kick track."

        jump carriage_3_actions

    elif visited_keyboard and ambrose_angry:
        $ ambrose_angry = False
        $ twins_trust += 1
        $ check_studio_music() 

        "Ambrose yanks his headphones off, throwing them onto the desk. The plastic cracks against the wood."
        ambrose "O.M.G. the high end is completely washed out, Remy! You left the drum bus ungrouped and the master is clipping!"
        ambrose "Now you expect me to clean up this muddy mix by myself? You always did this, leaving mid-mixdown!"
        ambrose "I swear you did this on purpose. You stepped into the net, fried your core, and left me to drag this album across the finish line alone."

        remy "Ambrose, I didn't have a choice..."

        ambrose "Don't talk! Your audio profile is artifacting anyway. You're just static, Remy. You're just noise in my ears."

        jump carriage_3_actions

    elif visited_keyboard:
        "Ambrose doesn't look at me. He just keeps staring at the monitor, looping a 4-bar snare sequence until it loses all meaning."

        ambrose "It's too muddy. It's all too muddy now... The low end is swallowing the track whole, Remy."

        "He looks right through my translucent form, completely unaware that the ghost of his partner is standing over his shoulder."

        menu:
            "Reach through the console and let your ghostly fingers rest on the digital faders.":
                $ twins_trust += 2
                $ check_studio_music() 

                "I extend my hand, watching my fingers phase clean through the physical deck and drop straight into the digital audio workstation software."
                "A strange, icy chill sweeps through the mixing desk as my presence grips the ungrouped drum tracks."
                "Instinct takes over. My hands slide upward, separating frequencies and pulling down the clipping master volume."
                
                "The suffocating mud disappears instantly. A crisp, driving, thunderous rhythm erupts from the studio subwoofers, shaking the floorboards."
                
                ambrose "What the actual...?! The drum bus just grouped itself? No, that compression chain on the rack is..."
                
                "Ambrose leaps out of his chair, spinning around frantically to look at the empty air where I am currently... floating?"
                "I've never really considered that..."
                
                ambrose "Remy...? If you're haunting this deck, do that again. Please. I can't finish this album without you."
                
                jump carriage_3_actions

            "Step away from the desk and leave him to his grief.":
                "I pull my hand back, leaving the track trapped in its hollow, broken loop."
                jump carriage_3_actions

    else:
        "Unintelligible grumbling, something about a snare and a mix being too muddy."
        crow "Don't think you are going to get through to him that way, kiddo."

        jump carriage_3_actions


label go_to_alana:
    if alana_angry:
        "Alana glares directly at me, her ocular implants flashing a sharp, volatile crimson."
        "The thin journals sitting near her shimmer violently, twisting like jagged shapes oriented directly at me."

        alana "You absolute piece of trash, how dare you come back? Glitching and dragging us all right back into the pain of losing you!"
        alana "You were never supposed to come back! You were supposed to just go and leave us alone with more work than we could manage, and now we have to deal with this shit as well!"
        alana "I hate you! I hate what you did to us! We can't pay rent, we are eating stale pizza, and Ambrose hasn't finished a track in three days! THREE DAYS!"
        
        "..."

        "The techno journals strewn around her light up in reds and oranges, reflecting Alana's rising temper."
        "They practically rattle with the energy in the room. I can see the raw anger welling up inside her."
        "Suddenly, her shoulders slump. The journal lights fade out completely, and she collapses against the window sill, mindlessly toying with an empty can."
        
        alana "I..I miss you, Remy."

        "Tears streak down her pale face, carrying smudged makeup and memories of late nights setting up shows, of walks in nearby parks waiting for a set."
        "Sitting in green rooms, laughing at Ambrose together or sharing a quick kiss before walking out to the decks."
        "Longing shatters my heart. My glitches become grayscale and erratic as warmth, anger, and fear all smash together in a digital ocean swirling around me."
        "I reach out to comfort her, to hold her close and tell her everything will be okay."
        "She turns away and stares back out the window..."
        "..."

        jump go_to_ambrose

    if len(alana_available_moods) > 0:
        $ alana_mood_roll = renpy.random.choice(alana_available_moods)
        $ alana_available_moods.remove(alana_mood_roll)

        if alana_mood_roll == "shock":
            $ alana_shocked = True

            alana "Ambrose... tell me you see this. Tell me my implants aren't just ghosting."

            "Alana steps back, her eyes wide as she looks at my glitching hand. I can sense a pool of emotions bubbling up within her. Her hands shake so hard a journal flies from her fingers, smashing against the wall near Ambrose."

            jump go_to_ambrose

        elif alana_mood_roll == "denial":
            $ alana_denial_mood_roll = renpy.random.choice(alana_available_denial_moods)
            $ alana_available_denial_moods.remove(alana_denial_mood_roll)

            alana "It's just a localized glitch. The humidity in this carriage is causing my spectral tracking to alias incorrectly." 
            alana "You aren't real, Remy. You're just... just a projection."

            if alana_denial_mood_roll == "bargaining":
                "I can see the processes executing in her chipped eye set. Little ants of light flicker up and down her arm and fingers."

                alana "If you're really here, prove it. The lead synth melody for the bridge—the one we argued about for three hours. What was the progression?"
                
                menu:
                    "Interface with her terminal and inject the correct melody patch.":
                        $ twins_trust += 2
                        $ check_studio_music() 
                        
                        "I wave my glitching hand over her blinking techno journal stack. Streams of code emanate from my fingertips directly into the hardware, moving the physical keys and faders on the synth."
                        "A brilliant, soaring synth melody erupts from the studio monitors, perfectly harmonizing with the background bassline."
                        
                        alana "The F-minor progression... with the delayed decay. Oh god, it really is you."
                        "She covers her mouth, tears instantly spilling over her fingers as the melody fills the space between us."
                        
                        jump carriage_3_actions

                    "Stay silent and let her believe it's a glitch.":
                        $ madge_trust -= 1
                        
                        remy "Maybe it's better if she doesn't know..."
                        alana "See? Static. Just noise in the system."
                        
                        jump carriage_3_actions

            elif alana_denial_mood_roll == "crow":
                $ alana_denial_mood_roll_b = renpy.random.choice(alana_available_denial_moods_b)
                $ alana_available_denial_moods_b.remove(alana_denial_mood_roll_b)

                crow "I don't think you will get any more from her, Remy."

                if alana_denial_mood_roll_b == "ignore":
                    alana "Where did I leave my drink? This rain is sapping any energy I had left in me."

                    "She stands and searches through a pile of notes and leftover chip bags, not noticing my presence in the least bit."

                    jump carriage_3_actions

                elif alana_denial_mood_roll_b == "ambrose":
                    ambrose "Ugh, this low end will just not sit right."

                    "Neither individual puts much stock into my presence as they each fall back into their own worlds."

                    jump carriage_3_actions

            jump carriage_3_actions

        jump carriage_3_actions
    else:
        "Alana remains transfixed by the window, her cybernetic implants pulsing a soft cerulean blue. She has nothing left to say to the static."

    jump carriage_3_actions


label go_to_determine_outcome:
    $ ending_trust_calculation = (madge_trust + twins_trust) / 2
    $ stop_all_studio_music()

    if ending_trust_calculation >= ending_threshold_neutral:
        if ending_trust_calculation >= ending_threshold_good:
            crow "Hmm hm! I guess you really did know what you were doing. Found family... a very powerful thing indeed."
            jump good_ending

        crow "A bit bitter, a bit sweet. They know you were here, but some ghosts are better left undisturbed."
        
        jump neutral_ending

    else:
        crow "It's best we keep moving, kiddo. They seem to have forgotten already."
        
        jump bad_ending


