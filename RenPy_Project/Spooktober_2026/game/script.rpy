label splashscreen:

    scene black
    with Pause(1)

    show splash spooktober with dissolve
    with Pause(2)

    hide splash spooktober with teleport
    with Pause(1)

    scene grey with dissolve
    with Pause(1)

    show splash logo with dissolve
    with Pause(2)

    hide splash logo with teleport
    with Pause(1)

    with teleport
    return

label start:
    $ _game_menu_screen = "preferences"

    $ level_index = "script" 

    # Play tutorial music
    play music carriage_0.music_loop fadein 0.05 volume vol_c0
    
    scene bg train_start
    with fade
            
    show remy default at center
    with slow_dissolve

    "Another year has flown by."
    "It's as if I've blinked and found myself back at Halloween again."
    "The days all blend into one."
    "I can't tell the difference between what I did last year to how I celebrated tonight."
    "I think I got back from a party at the beach..."
    "Or was it a club?"
    "Everything's mixed up in my head."
    "Must be all the alcohol running through my veins."

    "This late-night train I'm on is heaving with passengers."
    "They're wearing a variety of costumes that range from spicy to outright terrifying."
    "Most are a little worse for wear and ready to head home."
    "The train whirs to life and we set off at light speed."
    "Glancing out of the window, I take in the gaudy illuminations of the city."
    "This ugly megalopolis of concrete, smoke and metal."
    "I watch it breathe."

    play sound "audio/sfx_commotion.ogg" loop volume 1.0
    $ renpy.music.set_audio_filter("sound", af.Lowpass(800), replace=True)
    "All of a sudden, a commotion erupts."

    show remy default at left
    with move

    menu intro_action_1:
        "Check out what's the cause.":
            remy "Ahh, what the hell."
            remy "Curiosity never killed the cat, amirite?"
            
            jump check_commotion
            
        "Ignore it.":
            remy "Whatever, I know better than to get involved in something that doesn't concern me."
            remy "Gonna keep my head down and mind my own business."

            stop sound fadeout 1.0
            
            jump ignore_commotion


label check_commotion:
    $ renpy.music.set_audio_filter("sound", af.Lowpass(4000), replace=True, duration=3.0)
    "I get up from my seat and head over to the source of the commotion."
    "Turns out it's just a bunch of drunk kids fighting over scrap."
    "At some point, they reach a stalemate, to the other passengers' relief."
    "Until one of them comes charging in my direction, electricity sparking from his eyes with rage."

    remy "{b}{size=+5}HEY!{/size}{/b}"
    remy "{size=+5}Watch where you're going!{/size}"
    remy "{size=+2}What the f—{/size}" with hpunch # screen shake

    "But the guy doesn't even bump into me."
    $ renpy.music.set_audio_filter("sound", af.Lowpass(800), replace=True, duration=1.0)
    "He passes right through me!"

    remy "{size=+5}What the hell's going on?!{/size}"
    stop sound fadeout 0.5

    "Spinning around, I see the guy continuing to stomp down the aisle, not giving a shit if I exist."
    "I turn back and lurch forward, stumbling across the carriage."

    jump meet_crow_1


label ignore_commotion:
    "Eventually, the noise dies down and a guy comes barrelling down the aisle."
    "His eyes are lit up in sparks as he curses under his breath."
    "A punk with a blue mohawk snorts in response and slumps down onto the seat opposite me."
    "The ashen face and fake blood on their mouth brings to mind some half-assed zombie."
    "I take their snicker as an invitation to make a sardonic remark."

    remy "Aww, big boy didn't get his way and threw a temper tantrum."

    "I laugh."
    "They don't."
    "In fact, it's as if they aren't listening to me at all."

    remy "Hey, did you hear what I said?"

    "{i}No response.{/i}"
    "They just stare blankly in my direction."
    "I'm about cut my losses and pretend our conversation never happened."
    "Until they put their legs up onto the seat I'm in."
    "Their limbs sink right through my lap as if it were empty."
    "I yelp and spring up, stumbling across the carriage." with vpunch # screen shake

    remy "Ohhh... shit, {size=+2}shit{/size}, {b}{size=+5}shit{/size}{/b}!"

    jump meet_crow_1


label meet_crow_1:
    "Looking down at my feet and then my hands, I pinch myself."

    remy "{b}{size=+5}Ow!{/size}{/b}"
    remy "Okay, that felt real."
    remy "Is this some kinda augmentation I didn't know about?"
    remy "Y'know the kind that's hidden under an upgrade like a virus."
    remy "And it makes you go invisible or somethin'..."

    "I trail off, realizing that no one seems to notice my rambling."
    "In desperation, I yell and scream in front of people's faces."
    "But there's no reaction."
    "I tinker with the touchpad on my palm, trying to find a way to reverse this." 

    remy "Come on, {size=+2}come on{/size}, {b}{size=+5}GODDAMMIT!!{/size}{/b}"

    show crow default at right
    with moveinright

    crow "{size=+5}Hello, you!{/size}"
    crow "{size=+2}Yes, you!{/size}"
    crow "Can you keep that racket down over there?"
    crow "I'm trying to listen to this track!"

    "I freeze on the spot like a deer in headlights."
    "The person, {i}no{/i}, creature, towers over me, like a gargantuan dark cloud."
    "Dressed like a member of the corvid family with sharp eyes, a long beak and electric blue wings."
    "A mecha raven?"
    "Almost as if my thoughts could be read, the creature's head shakes in disappointment."

    crow "Honestly!"
    crow "The name's Crow, if you must ask."
    crow "Now, what {i}are{/i} you..."

    # Crow inspects Remy
    show crow default at center
    with slow_move_1
    pause(1.0)

    "Crow circles around me, head jerking awkwardly like a bird, inspecting me from various angles."

    show crow default at right
    with slow_move_1

    crow "Ahh..."
    crow "I see, I see."
    crow "I almost didn't recognize you, there's so many of {i}your kind{/i} around these days."

    menu intro_response_1:
        set crow_intro_1_menuset
            
        "Figure out why Crow can see you.":
            remy "Hang on, why can you see me, but nobody else can?"
            crow "Oh dear, tell me, how much do you remember from our past meeting?"
                
            remy "What are you on about?"
            remy "I've never seen you in my entire life!"
                
            crow "Hmm..."
            crow "That does not bode well."
            crow "Anyway, it's best to look forward, don't you think?"
            crow "Let's just say these passengers are willfully blind to your condition."
            crow "But I?"
            crow "I have keener senses."
            crow "Mmm..."
            crow "Yes, yes, that's how I would describe it alright."
                
            jump intro_response_1
            
        "Compliment Crow's costume.":
            remy "Sick outfit!"
            remy "Looks super realistic with the mask and feathers and stuff."
            "Crow looks unimpressed."
            
            crow "Uh-huh."
            crow "I shudder to think what you would guess I look like underneath."
                
            jump intro_response_1
            
        "Question the meaning behind {i}'your kind'{/i}":
            $ intro_memory_question += 1
            
            remy "What do you mean, {i}my kind{/i}?"
            
            crow "The kind that doesn't remember much!"
            crow "Lost souls, the whole lot of you."
                
            remy "Look, what's your problem?"
            remy "And my memory's pretty intact, the last I checked."
            remy "Even got a RAM upgrade the other day."
                
            "Crow looks unconvinced."
            
            crow "The other day, hmm?"
            crow "Is that so?"
            
            jump intro_response_1

        "Press Crow about your memory." if intro_memory_question == 1:
            $ intro_memory_question += 1
            remy "What's all this shade about my memory, huh?"
            
            crow "If it serves you so well, then perhaps you remember how you got onboard this train?"
            
            remy "That's easy."
            remy "I was at the..."
            remy "Wait, I'm pretty sure it was..."
            remy "Was it an hour ago?"
            remy "Feels longer, I... I don't know."
            
            crow "Hmpf, thought so."
            crow "Word of advice, maybe you should be looking into those memory leaks of yours."
            
            jump intro_response_1
            
        "Nothing else to say.":
            jump meet_crow_2


label meet_crow_2:
    "Crow motions to me to follow."
    
    hide crow default
    with slow_move_2outright

    "After some hesitation, I walk over to the gangway, where fewer people are gathered."

    # Showing movement to another location. Different background would be nice, but not necessary.
    hide remy default
    with slow_exit_right
    pause(0.5)

    show crow default at right
    with slow_move_2inleft
    pause(0.5)

    show remy default at left
    with slow_enter_left

    "I have so many questions, but Crow seems to enjoy speaking in riddles a little too much."

    menu intro_response_2:
        set crow_intro_2_menuset

        "Memory leaks?" if intro_memory_question == 2:
            remy "You got a solution for these memory leaks you talked about?"
            
            crow "Mmm... how about we switch gears for a minute?"
            crow "Humor me, but does anything about this train strike you as odd?"
            
            "I give my surroundings a once-over."
            "There's nothing in particular that catches my eye."
            "It's more about the way the space makes me feel that bothers me."
            
            remy "I dunno how to describe it, but..."
            remy "Something's not right."
            remy "It's as if I'm wrapped in a cocoon, trying to wake up—"
            remy "Hey, does this train ever stop?"
            remy "Feels like we've been here a while."
            
            "Crow clucks and nods approvingly."
            
            crow "Very good, you are learning."
            crow "Perhaps you'll reach your stop in time to come."
            
            jump intro_response_2
            
        "Introduce yourself (finally).":
            remy "So, uh, I never told you my name."
            remy "I'm—"
            
            crow "Remy, I know."
            
            "Crow smiles at me smugly."
            
            crow "I told you, we've met before."
            
            jump intro_response_2
            
        "The gangway?":
            remy "Why did you bring me here?"
            remy "You're not gonna try anything funny, are ya?"
            
            crow "I beg your pardon, what do you take me for?"
            crow "The nerve to suggest such a thing!"
            crow "I simply wanted to make it easier for you to make your next move."
            
            jump intro_response_2

        "Make small talk.":
            remy "You said something about a song?"
            remy "What are you, a musician or somethin'?"
            
            "Crow chuckles wistfully."
            
            crow "Oh yes."
            crow "I {i}was{/i}, once."
            crow "Nowadays, I'm more of a mentor, so to speak."
            crow "Why, do you have demo for me to critique?"
            
            remy "I don't make..."
            remy "But wait, I think I...?"
            remy "Okay, whatever, I guess I just like music."
            
            jump intro_response_2
            
        "Nothing else to say.":
            jump intro_end


label intro_end:
    crow "If you're done playing twenty questions, then it's high time we get going."
    crow "There are far better carriages to be on than where we're at."
    crow "Maybe you'll even find one that takes your fancy."
    crow "Just be sure to suss it out before deciding."

    "Crow winks." # Would be nice to have Crow blinking or winking here

    crow "And don't worry, I'll be right there with you."

    menu intro_end_response:
        crow "Are you ready, Remy?"

        "Yes.":
            remy "Yeah, okay."
            remy "It's already been one helluva night."
            remy "So what's the worst that could happen?"
            remy "Lead the way, Crow."
            
            "A roguish grin forms across Crow's face."
            
            crow "As you wish."
            
            "We go through the gangway door."

            $ renpy.play(audio.door_open_sound)

            hide crow default
            hide remy default
            with slow_dissolve
        
            jump carriage_1_start
        
        "No.":
            remy "{b}{size=+5}Hell no!{/size}{/b}"
            remy "I ain't following some strange bird to wherever."
            remy "Enjoy your solo party, Crow."
            remy "I'm out."
            
            crow "As you wish."
            
            "Crow eyes me with an unreadable expression."
            "Taking a bow, Crow disappears through the gangway door."

            hide crow default
            with slow_dissolve
        
            jump bad_ending
        
        "Maybe.":
            remy "I'm not sure about this."
            remy "Do I really have to?"
            
            crow "No one's forcing you to do anything, Remy."
            crow "It's your choice."
            crow "You can always leave if you wish."
            
            remy "Fine, I guess."
            
            "In silence, we go through the gangway door."
            $ renpy.play(audio.door_open_sound)
            
            hide crow default
            hide remy default
            with slow_dissolve

            jump carriage_1_start