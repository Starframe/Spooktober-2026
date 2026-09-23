label start:

    # Play tutorial music
    $ renpy.music.play(carriage_0.music_loop, channel='music', fadein=0.05)
    
    # (POTENTIAL PLACEHOLDER) Will finalize more later.
    scene bg train 
            
    show remy default at left

    thoughts "Another year has flown by."
    thoughts "It's as if I've blinked and found myself back at Halloween again."
    thoughts "The days blend into one and I can't tell the difference between what I did last year to how I celebrated tonight."
    thoughts "I think I got back from a party at the beach..."
    thoughts "Or was it a club?"
    thoughts "Everything is mixed up in my head."
    thoughts "Must be all the alcohol running through my veins."

    thoughts "This late-night train I'm on is heaving with passengers, wearing a variety of costumes that range from spicy to outright terrifying."
    thoughts "Most are a little worse for wear and ready to head home."
    thoughts "The train whirrs to life and we take off at light speed."
    thoughts "Glancing out of the window, I take in the gaudy illuminations of the city, this ugly megalopolis of concrete, smoke and metal."
    thoughts "I watch it breathe."

    thoughts "All of a sudden, a commotion erupts."

    menu intro_action_1:
        "Check out what's the cause.":
            remy "Ahh, what the hell."
            remy "Curiosity never killed the cat, amirite?"
            
            jump check_commotion
            
        "Ignore it.":
            remy "Whatever, I know better than to get involved in something that doesn't concern me."
            remy "Gonna keep my head down and mind my own business."
            
            jump ignore_commotion


label check_commotion:
    thoughts "I get up from my seat and head over to the source of the commotion."
    thoughts "Turns out it's just a bunch of drunk kids fighting over scrap."
    thoughts "At some point, they reach a stalemate, to the other passengers' relief."
    thoughts "Until one of them comes charging in my direction, electricity sparking from his eyes with rage."

    remy "HEY!"
    remy "Watch where you're going!"
    remy "What the f—"

    thoughts "But the guy doesn't even bump into me."
    thoughts "He passes right through me!"

    remy "What the hell's going on?!"

    thoughts "Spinning around, I see the guy continuing to stomp down the aisle, not giving a shit if I exist."
    thoughts "I turn back and lurch forward, stumbling across the carriage."

    jump meet_crow_1


label ignore_commotion:
    thoughts "Eventually, the noise dies down and a guy comes barrelling down the aisle, his eyes lit up in sparks as he curses under his breath."
    thoughts "A punk with a blue mohawk snorts in response and slumps down onto the seat opposite me."
    thoughts "The white face paint, black circles around their eyes and fake blood on their mouth brings to mind a half-assed zombie."
    thoughts "Still, I take their snicker as an invitation to make a sardonic remark."

    remy "Aww, big boy didn't get his way and threw a temper tantrum."

    thoughts "I laugh."
    thoughts "They don't."
    thoughts "In fact, it's as if they aren't listening to me at all."

    remy "Hey, did you hear what I said?"

    thoughts "No response."
    thoughts "They just stare blankly in my direction."
    thoughts "I'm about cut my losses and pretend our conversation never happened, when they put their legs up and onto the seat I'm in."
    thoughts "Their limbs sink right into my lap as if I were hollow."
    thoughts "I yelp and spring up, stumbling across the carriage."

    remy "Ohhh... shit, shit, shit!"

    jump meet_crow_1


label meet_crow_1:
    thoughts "Looking down at my feet and then my hands, I pinch myself."

    remy "Ow!"
    remy "Okay, that felt real."
    remy "Is this some kinda augmentation I didn't know about?"
    remy "Y'know the kind that's hidden under an upgrade like a virus and it makes you go invisible or somethin'..."

    thoughts "I trail off, realizing that no one seems to notice my rambling."
    thoughts "In desperation, I yell and scream in front of people's faces."
    thoughts "But there's no reaction."
    thoughts "I tinker with the touchpad on my palm, trying to find a way to reverse this." 

    remy "Come on, come on, GODDAMMIT!!"

    show crow default at right # (POTENTIAL PLACEHOLDER) Will finalize more later.

    crow "Hello, you!"
    crow "Yes, you!"
    crow "Can you keep that racket down over there?"
    crow "I'm trying to listen to this track!"

    thoughts "I freeze on the spot like a deer in headlights."
    thoughts "The person, no, creature, towers over me, like a gargantuan dark cloud."
    thoughts "Dressed like a member of the corvid family with sharp eyes, a long beak and obsidian wings"
    thoughts "A raven?"
    thoughts "Almost as if my thoughts could be read, the creature's head shakes in disappointment."

    crow "Honestly!"
    crow "The name's Crow, if you must ask."
    crow "Now, what {i}are{/i} you..."

    thoughts "Crow circles around me, head jerking awkwardly just like a life-like bird, inspecting me from various angles."

    crow "Ahh... I see, I see."
    crow "I almost didn't recognize you, there's so many of {i}your kind{/i} around these days."

    menu intro_response_1:
        set crow_intro_1_menuset
            
        "Figure out why Crow can see you.":
            remy "Hang on, why can you see me, but nobody else can?"
            crow "Oh dear, tell me, how much do you remember from our past meeting?"
                
            remy "What are you on about?"
            remy "I've never seen you in my entire life!"
                
            crow "Hmm... that does not bode well."
            crow "Anyway, it's best to look forward, don't you think?"
            crow "Let's just say these passengers are willfully blind to your condition."
            crow "But I?"
            crow "I have keener senses."
            crow "Hmm... yes, yes, that's how I would describe it alright."
                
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
            
            remy "What do you mean, {i}'my kind'{/i}?"
            
            crow "The kind that doesn't remember much!"
            crow "Lost souls, the whole lot of you."
                
            remy "Look, what's your problem?"
            remy "And my memory's pretty intact, the last I checked."
            remy "Even got a RAM upgrade the other day."
                
            "Crow looks unconvinced."
            
            crow "The other day, hmm?"
            crow "Is that so?"
            
            jump intro_response_1

        "Press Crow about your memory" if intro_memory_question == 1:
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
    "Crow motions to me to follow, and after some hesitation, I walk over to the gangway, where fewer people are gathered."
    "I have so many questions, but Crow seems to enjoy speaking in riddles a little too much."

    menu intro_response_2:
        set crow_intro_2_menuset

        "Memory leaks?" if intro_memory_question == 2:
            remy "You got a solution for these memory leaks you talked about?"
            
            crow "Mmm... how about we switch gears for a minute?"
            crow "Humor me, but does anything about this train strike you as odd?"
            
            "I give my surroundings a once-over."
            "There's nothing in particular that catches my eye, but it's more about the way the space makes me feel that bothers me."
            
            remy "I dunno how to describe it, but it's just... something's not right."
            remy "Being here is like being wrapped in a cocoon, like I'm trying to wake up but—"
            remy "Hey, does this train ever stop?"
            remy "It feels like we've been here a while."
            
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
            remy "You're not gonna try anything funny are ya?"
            
            crow "I beg your pardon, what do you take me for?"
            crow "The nerve to suggest such a thing!"
            crow "I simply wanted to make it easier for you to make your next move."
            
            jump intro_response_2

        "Make small talk.":
            remy "You said something about a song?"
            remy "What are you, a musician or somethin'?"
            
            "Crow chuckles wistfully."
            
            crow "Oh yes, I was, once."
            crow "Nowadays I'm more of a mentor, so to speak."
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

    "Crow winks."

    crow "And don't worry, I'll be right there with you."

    menu intro_end_response:
        crow "Are you ready, Remy?"

        "Yes.":
            remy "Yeah, okay."
            remy "This has been one helluva a night already, so what's the worst that could happen?"
            remy "Lead the way, Crow."
            
            "A roguish grin forms across Crow's face."
            
            crow "As you wish."
            
            "We go through the gangway door."
        
            jump carriage_1_start
        
        "No.":
            remy "Hell no, I ain't following some strange bird to wherever."
            remy "Enjoy your solo party, Crow, I'm out."
            
            crow "As you wish."
            
            "Crow eyes me with an unreadable expression before taking a bow and disappearing through the gangway door."
        
            jump bad_ending
        
        "Maybe.":
            remy "I'm not sure about this to be honest."
            remy "Do I really have to?"
            
            crow "No one's forcing you to do anything, Remy, it's your choice."
            crow "You can always leave if you wish."
            
            remy "Fine, I guess."
            
            "In silence, we go through the gangway door."


            jump carriage_1_start