init python:
    snore_sounds = [
        "audio/sfx_snoring_woman.ogg",
        "audio/sfx_snoring_woman002.ogg",
        "audio/sfx_snoring_woman003.ogg",
        "audio/sfx_snoring_woman004.ogg"
    ]


label carriage_2_start:
    $ level_index = "carriage_2"
    $ wait_time = time_until_next_beat(carriage_1)
    $ renpy.pause(wait_time, hard=True)

    scene black with Dissolve(transition_fade_out_time)
    $ transition_to_next_carriage(carriage_1, carriage_2)
    $ renpy.pause(transition_hold_time, hard=True)

    scene bg carriage_2 with Dissolve(transition_fade_in_time)
    $ renpy.pause(transition_fade_in_time, hard=True)

    show crow default at right
    with slow_move_2inleft

    show remy default at left
    with slow_move_2inleft
    
    "I step into the second carriage, trailing after Crow."
    "Having been through the first, you'd think I know exactly what to expect."
    "But I was still hesitant."
    "What if things went differently from before?"
    "What other surprises were up Crow's sleeve?"

    crow "Voilà!"
    crow "We're here."
    crow "What do you think of this one?"

    "I peer around the space, clocking any changes that stand out."
    "It's a rickety carriage from a bygone era which has seen better days."
    "Rust coats the interior walls and the corners are covered in cobwebs."
    "A musty odor lingers in the air."
    "I wrinkle my nose."

    crow "Cat caught your tongue?"

    "Crow smirks in my direction."
    "I groan and roll my eyes at Crow's quip."

    remy "This place is a dump."
    remy "Why's it so dated?"
    remy "Who neglected it?"

    crow "Well, that's for me to know and you to find out."
    crow "Come on, you know the drill by now."
    crow "See if anything in here jogs your memory, even a little."
    crow "Chop-chop, time's a wastin'."

    hide crow default
    with slow_move_2outright

    "Then, I'm left on my own as my senses adjust to the surroundings."
    "A bright light flashes repeatedly from a seat nearby."
    
    with blinking_light
    
    play sound "audio/sfx_phone_ringtone_distant.ogg" volume vol_phone loop
    "I can just about make out the faint strains of music coming from it."

    "It sounds like a song I might recognize."
    stop sound fadeout 1.0 #stop ringtone 
    
    "Over in the distance, an older woman has drifted off to sleep."
    play sound (renpy.random.choice(snore_sounds)) volume vol_snore loop

    "She's probably exhausted at this late hour from all the festivities."
    "Her snoring carries across the carriage, coming and going like waves."
    stop sound fadeout 1.0

label carriage_2_actions:

    show remy default at center
    with fadehold

    menu: # Player can do two actions within the scene. Other actions not taken are lost afterward.
        set carriage_2_menuset

        "Check on the sleeping woman." if carriage_2_actions_taken == 1:
            $ carriage_2_actions_taken += 1
            $ madge_trust += 1

            hide remy default
            with slow_dissolve
            pause(1.0)

            jump go_to_woman

        "Investigate the flashing light.":
            $ carriage_2_actions_taken += 1
            $ madge_trust += 2

            hide remy default
            with slow_dissolve
            pause(1.0)

            jump go_to_light

        "Wait and see if anything transpires.":
            $ carriage_2_actions_taken += 1
            
            hide remy default
            with slow_dissolve

            jump go_to_carriage_2_interlude

        "Complain to Crow.":
            $ carriage_2_actions_taken += 1
            $ madge_trust -= 1

            hide remy default
            with slow_dissolve
            pause(1.0)

            jump go_to_crow_2


label go_to_woman:

    show remy default at left
    with slow_enter_left

    show madge costume at right
    with slow_dissolve

    "I tread over lightly to the sleeping woman, taking care not to disturb her."
    play sound "audio/sfx_snoring_woman002.ogg" volume vol_snore

    "Her head bobs in time to the heavy rattling in her throat."
    "Every now and then, she mutters a slew of words fervently like a prayer."
    "What makes it comical is that she's wearing a set of devil horns and a red cape."
    "By her side lies a matching flame-colored trident."

    remy "It feels as if I'm sneaking up on someone."
    remy "Or maybe sneaking out of the house when I was young."
    remy "Hmm..."
    remy "How long ago was that?"
    remy "Wait, do I know this lady?"

    "A loud snore breaks me out of my reverie."
    play sound "audio/sfx_snoring_woman_annoying.ogg" volume vol_snore

    if remembers_madge == True:
        play sound (renpy.random.choice(snore_sounds)) volume vol_snore loop
        sleeping_woman "zZZzzzZZ..." 
        stop sound fadeout 1.0
        
        sleeping_woman "Maybe those twins could help."
        sleeping_woman "Weren't you together with..."

        play sound (renpy.random.choice(snore_sounds)) volume vol_snore loop
        sleeping_woman "Zzzz-ZZZ?"
        stop sound fadeout 1.0

        sleeping_woman "Music..."

        play sound (renpy.random.choice(snore_sounds)) volume vol_snore loop
        sleeping_woman "zzZZ..."
        stop sound fadeout 1.0

        "And then it hits me."

        remy "Aunt Madge!"

        show black with dissolve
        pause 0.1
        hide black with dissolve
        pause 0.2
        show black with dissolve
        pause 0.3
        hide black with dissolve
        pause 0.2
        show black with dissolve
        pause 1.0
        hide black with dissolve
        
        "She jolts awake, eyes darting around frantically."

        madge "Remy?"
        madge "Is that you?"

        remy "{color=#cc0000}Aunt Madge{/color}, it's me!"
        remy "It's me!"
        remy "Can you see me?"

        "She looks around, seemingly unaware that I'm standing inches away from her."
        "Sighing, she gives a bittersweet smile and relaxes into her seat again."

        madge "You'll always be with me."
        madge "And that is more than I could ever ask for."
        madge "Happy Halloween, {i}lil' boo{/i}."

        "Releasing a deep breath, she closes her eyes and falls back to sleep peacefully."

        hide madge costume
        hide remy default
        with slow_dissolve

        jump go_to_carriage_2_interlude

    else:
        play sound (renpy.random.choice(snore_sounds)) volume vol_snore loop #optionally we could play it everytime the zzz show up, but for now lets try just looping
        sleeping_woman "zzzZZZ..."

        sleeping_woman "Were you out late with those kids again?"

        sleeping_woman "zZZzzz..."

        sleeping_woman "They're bad news."

        sleeping_woman "Zzzz-ZZzzz..."

        sleeping_woman "Especially {color=#cc0000}Al{/color}..."

        sleeping_woman "zzZZ..."

        sleeping_woman "That electronic racket..."
        sleeping_woman "N-n-noise..."
        sleeping_woman "Back in my day..."

        sleeping_woman "ZZZ-Zzzz..."
        

        remy "Hello?"
        remy "{b}{size=+5}Hellooo?{/size}{/b}"
        remy "Can you hear me?"

        "She doesn't respond."
        "Turning away, she continues sleeping."
        stop sound fadeout 1.0 #stop the snoring

        hide madge costume
        hide remy default
        with slow_dissolve

        jump go_to_carriage_2_interlude


label go_to_light:

    scene bg phone_wide with slow_dissolve

    show remy default at left
    with slow_move_2inleft

    $ renpy.music.set_volume(0.2, delay=2.0, channel="music")
    play phone "audio/sfx_phone_ringtone_close.ogg" loop 
    $ renpy.music.set_audio_filter("phone", af.Lowpass(400), replace=True)
    "Heading toward the blinking light, I hear a nostalgic synthwave tune playing in a loop." with blinking_light
    $ renpy.music.set_audio_filter("phone", af.Lowpass(4000), replace=True, duration=2.0)
    "The notes grow sharper and more intense as I arrive."

    scene bg phone_ringing_mid
    with slow_dissolve

    "{i}'What'cha listenin' to?'{/i}"
    "{i}'Elevator music?'{/i}"
    stop phone fadeout 0.5
    $ renpy.music.set_volume(1.0, delay=1.5, channel="music")
    "The accusation rings loud and clear in my ears, and I clench my fists."

    play sound "audio/sfx_ghostly_laughter.ogg" volume vol_ghostly_laughter
    "A peal of laughter follows."

    "But when I turn around, there's no one there."
    "Save for the sleeping woman at the back and Crow, who's eyeing me curiously."
    "I wonder what that's all about."

    scene bg phone_ringing_closeup with slow_dissolve

    remy "Is that... {color=#cc0000}{i}an old phone{/i}{/color}...?"
    remy "Wow, when was the last time I saw one of these?"
    remy "No one really uses them anymore."
    remy "It's either holos or neurals nowadays..."
    remy "I mean, why would you wanna lug one of these clunky pieces around?"
    remy "There's better ways to hit up your friends."
    remy "Hmm... there's one missed call."

    play sound "audio/sfx_phone_vibrate.ogg" volume 2.0
    with hpunch 
    pause(0.5)

    scene bg phone_locked_mid with slow_dissolve

    remy "Oh, a new message?"
    remy "I really shouldn't pry..."
    remy "But this phone..."
    remy "It feels familiar?"

    scene bg phone_wide with fadehold

    show remy default at left
    with slow_dissolve

    menu investigate_phone_1:
        "Swipe open the phone.":
            scene bg phone_locked_mid with slow_dissolve # Should be changed to unlocked screen when bg art is done.
            pause(1.0)
            $ madge_trust += 2

            jump open_phone
            
            #$ phone_pass = renpy.input("Password?", length=5)
            #$ phone_pass = phone_pass.strip().lower()

            #if phone_pass == "madge":
                #$ madge_trust += 2

                #jump open_phone
            
            #else:
                #scene bg phone_locked_closeup with slow_dissolve
                
                #"Incorrect password."

                #menu investigate_phone_2:
                    #"Try again.":
                        #jump investigate_phone_1
                    
                    #"Give up.":
                        #$ madge_trust -= 1

                        #remy "Well, I guess that's enough fun for tonight."
                        
                        #with slow_dissolve

                        #jump go_to_carriage_2_interlude

        "Leave the phone alone.":
            $ madge_trust -= 1

            remy "I don't have any use for this junk."

            hide remy default
            with slow_dissolve

            jump go_to_carriage_2_interlude


label open_phone:
    "Phone unlocked."

    scene bg phone_wide with slow_dissolve

    show remy default at left
    with slow_dissolve

    #remy "Hey, that did it."
    #remy "Thanks, {i}Madge{/i}."
    #remy "Whoever you are."

    play sound "audio/sfx_phone_vibrate.ogg" volume 2.0
    with hpunch
    pause(0.5)

    show madge icon at right
    with slow_dissolve

    unknown_message "It's been over a year now."
    unknown_message "Can you believe it?"
    unknown_message "Time flies."

    remy "No shit."
    remy "{i}Wait{/i}, who's this?"

    unknown_message "I wish I could see you again..."
    unknown_message "Just once."
    unknown_message "I remember when you were little, how your angry fist wrapped around my pinky finger."
    unknown_message "So tiny and small."
    unknown_message "Yet such a handful!"

    unknown_message "I feel as if I'm forgetting pieces of you."
    unknown_message "How you look like gets blurrier in my head."
    unknown_message "Your features..." with slow_teleport_1
    unknown_message "Eroding like a weathered rock..." with slow_teleport_2

    menu phone_response_1:
        "Find out the stranger's identity.":
            $ madge_trust += 1

            remy_message "Who is this?"
            unknown_message "Has it been so long that you've forgotten me too?"

            jump phone_section_1

        "Ask about the stranger's situation.":
            $ madge_trust += 1

            remy_message "What's happened to you?"
            unknown_message "You're gone..."
            unknown_message "For good." 
            unknown_message "And I just miss you."

            jump phone_section_1
        
        "Don't respond.":
            $ phone_no_response += 1

            jump phone_section_1

        "Put down the phone and leave.":
            $ madge_trust -= 1

            hide remy default
            hide madge icon
            with slow_dissolve

            jump go_to_carriage_2_interlude


label phone_section_1:
    unknown_message "Call me a crazy old lady all you want, but writing like this..."
    unknown_message "Makes me think of writing with you back then."
    unknown_message "{i}'Who're you out with?'{/i}"
    unknown_message "{i}'What time are you getting back?'{/i}"
    unknown_message "{i}'Hey, my place ain't a hotel, kid!'{/i}"
    unknown_message "All that back and forth, it drove you nuts!"

    menu phone_response_2:
        "Encourage her to tell more.":
            $ madge_trust += 2

            remy_message "What else can you remember?"

            unknown_message "Oh my, the time when I insisted on you using this phone and nothing else."
            unknown_message "Not even one of those implant things."
            unknown_message "All those arguments we had, it was more than just about new tech, wasn't it?"
            unknown_message "I was too stuck in my ways to see that, but I get it now."
            unknown_message "I used to be afraid that others would take advantage of you being such an open book."
            unknown_message "Maybe that's why..."
            unknown_message "Well, it's too late now."

            jump phone_section_2

        "Question her reasons for writing to me.":
            $ madge_trust += 1

            remy_message "Why are you telling me all this?"

            unknown_message "Because you never wanted this old phone!"
            unknown_message "Your friends made fun of it!"
            unknown_message "What with the new tech that's all the rage these days."
            unknown_message "Bah!"
            unknown_message "I don't trust it."
            unknown_message "I think it might have led to you..."
            unknown_message "Ahh, never mind."

            jump phone_section_2

        "Don't respond.":
            $ phone_no_response += 1

            jump phone_section_2

        "Shut her down before it gets worse.":
            $ madge_trust -= 1

            remy_message "You've got the wrong number, lady."

            unknown_message "I understand."
            unknown_message "After everything that happened, you probably don't want to speak with me again."

            "Phone disconnects." with slow_teleport_1
            
            hide remy default
            hide madge icon
            with slow_dissolve

            jump go_to_carriage_2_interlude


label phone_section_2:
    unknown_message "When I raised you as my own, I swore I'd never abandon you like your folks did."
    unknown_message "I know I was harsh with you, I just wanted you to be safe."
    unknown_message "But I ended up pushing you away."
    unknown_message "That night when you had enough and left..."
    unknown_message "If I could take it all back and change things, I would."

    menu phone_response_3:
        "Empathize with her." if phone_no_response == 0:
            $ madge_trust += 2

            remy_message "Hey, you did your best, even if we had our differences."
            remy_message "You cared a lot about me."
            remy_message "It'll never be perfect."
            remy_message "There's so many things that could've been said or done."
            remy_message "But I don't want you to worry about that."
            remy_message "I don't blame you for what happened to me."
            remy_message "It wasn't within anyone's control."

            unknown_message "Thank you for writing that."
            unknown_message "It still hurts, up to today."
            unknown_message "I wish we had a chance to talk face to face, but this will do for now."
            unknown_message "I'm sorry."
            unknown_message "You'll always be my {i}lil' boo{/i}."
            unknown_message "I hope you know that."

            jump phone_section_3

        "Tell her it doesn't matter any more.":
            $ madge_trust += 1

            remy_message "It's in the past now, you should forget about it."
            remy_message "There's nothing else you can do anyway."

            unknown_message "I guess you're right."
            unknown_message "It's over."
            unknown_message "If forgetting is what you want, I'll try."
            unknown_message "But I don't think I could ever forgive myself."

            jump phone_section_3

        "Blame her.":
            $ madge_trust -= 1

            remy_message "It's your fault that I ended up the way I am."

            unknown_message "I'm so sorry."
            unknown_message "Please forgive me."

            "Phone disconnects." with slow_teleport_1

            hide remy default
            hide madge icon
            with slow_dissolve

            jump go_to_carriage_2_interlude

        "Don't respond.":
            $ phone_no_response += 1

            jump phone_section_3


label phone_section_3:
    unknown_message "Is it wrong of me to hold on to this old phone?"
    unknown_message "I just want to continue chatting with you like it would never end."

    menu phone_response_4:
        "Help her to let go." if madge_trust >= 7:
            $ remembers_madge = True
            $ madge_trust += 2

            remy_message "I want to keep chatting too, but you need to let me go."
            remy_message "Just because you stop writing doesn't mean you'll forget."
            remy_message "It doesn't mean I'm not any closer."
            remy_message "I remember you, {color=#cc0000}{i}Aunt Madge{/i}{/color}."
            remy_message "Through the good and the bad, you were there."
            remy_message "And I'll be here too, just not in the way you're used to."
            remy_message "But didn't you always say, {i}'Goodbyes aren't forever'{/i}?"

            hide madge icon

            show madge default at right
            with slow_dissolve

            madge_message "Remy!"
            madge_message "You finally recall everything now, don't you?"
            madge_message "It's been ages where I've felt nothing but grief."
            madge_message "And I'm tired..."
            madge_message "So tired of it."
            madge_message "Reading these words from you fills me with hope."
            madge_message "That someday, it'll be alright again."

            madge_message "By the way, didn't you always tinker on your music in the early hours?"
            madge_message "What came of it?"
            madge_message "A song like that needs to be heard."
            madge_message "That's all I'll say."
            madge_message "I guess it's time for goodbye?"
            madge_message "Well, goodbye, {i}boo{/i}..."
            madge_message "But not forever."

            "Phone disconnects." with slow_teleport_1

            hide remy default
            hide madge default
            with slow_dissolve

            jump go_to_carriage_2_interlude

        "Encourage her habit.":
            $ madge_trust += 1

            remy_message "If it makes you feel better, why not?"
            remy_message "I don't see any harm in doing so."

            unknown_message "I'll take your word for it and keep writing then."
            unknown_message "You'll answer back."
            unknown_message "Won't you?"

            "Phone disconnects." with slow_teleport_1

            hide remy default
            hide madge icon
            with slow_dissolve

            jump go_to_carriage_2_interlude

        "Don't respond.":
            $ phone_no_response += 1

            if phone_no_response == 4:
                unknown_message "Who am I kidding?"
                unknown_message "There's never been anyone at the end of the line."
                unknown_message "I'm all alone."

                "Phone disconnects." with slow_teleport_1

                hide remy default
                hide madge icon
                with slow_dissolve

                jump go_to_carriage_2_interlude

            elif phone_no_response <= 3:
                unknown_message "I guess that's it, then?"
                unknown_message "We didn't even get to say goodbye."

                "Phone disconnects." with slow_teleport_1

                hide remy default
                hide madge icon
                with slow_dissolve

                jump go_to_carriage_2_interlude


label go_to_carriage_2_interlude:

    scene bg carriage_2 with fadehold

    "The train rumbles, rocking and swaying gently to its side."

    if carriage_2_actions_taken <= 1:
        "Outside, a myriad of neon lights from the city glow like one gigantic advertisement."
        "It blazes against the pitch black sky."
        "Time passes."

        jump carriage_2_actions

    else:
        "Crow's whistling echoes around the corner."
        "It's time."

        jump carriage_2_end


label go_to_crow_2:

    show crow default at right
    with slow_dissolve

    show remy default at left
    with slow_move_2inleft

    "I confront Crow, demanding to know what the deal is."

    remy "Hey, what's up with all this cryptic bullshit, huh?"
    remy "Why do I have to go around like Scooby-Doo and figure out some mystery case?"
    remy "Oh, is this what this is?"
    remy "A murder mystery?"
    remy "{size=+5}Hah!{/size}"
    remy "You got me."
    remy "Gimme a break already."

    crow "Patience is a virtue, Remy."
    crow "So is knowing where to look for your answers."
    crow "If you can't put in the work, then perhaps what you left behind wasn't truly important to you."
    crow "Now, excuse me."
    crow "I'm busy making tweaks to this sample."

    "Crow activates an integrated digital audio workstation."
    "Listening intently, Crow ignores you."

    hide crow default
    hide remy default
    with slow_dissolve

    jump go_to_carriage_2_interlude


label carriage_2_end:

    show crow default at right
    show remy default at left
    with slow_dissolve

    crow "I'm afraid that's all you have for this carriage."
    crow "I hope you're slowly piecing things together, but we need to press on."
    
    menu carriage_2_end_response:
        "I'm ready.":
            remy "Let's go then."
            crow "Follow me."
            remy "Gotcha."
            
            "I nod curtly and continue, accepting what fate has next in store for me."

            hide crow default
            hide remy default
            with slow_dissolve
            
            jump carriage_3_start
        
        "Stop, I want to leave!":
            remy "This is just too much."
            remy "I can't take it."
            remy "{b}{size=+5}Let me out!{/size}{/b}"
            
            "With a quiet look of disappointment, Crow ushers me toward another door."
            $ renpy.play(audio.door_open_sound)
            "Strange, I've never noticed that one before."
            pause(0.5)
            "Hastily, I make my way through it without saying goodbye."

            hide remy default
            with moveoutleft
            $ renpy.play(audio.door_close_sound)
            
            jump bad_ending