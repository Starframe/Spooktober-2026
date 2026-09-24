
label carriage_2_start:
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
    "A musty odor that lingers in the air."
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

    "Then, I'm left on my own as my senses adjust to the surroundings."
    "A bright light flashes repeatedly from a seat nearby that catches my attention."
    "I can just about make out the faint strains of music emanating from it, like a song I might recognize."
    "Over in the distance, an older woman has drifted off to sleep, probably exhausted at this late hour from all the festivities."
    "The sound of her snoring carries across the carriage, coming and going like waves."

    menu carriage_2_actions: # Player can do two actions within the scene. Other actions not taken are lost afterward.
        set carriage_2_menuset
        remy "What should I do?"

        "Check on the sleeping woman." if carriage_2_actions_taken == 1:
            $ carriage_2_actions_taken += 1
            $ madge_trust += 1
            jump go_to_woman

        "Investigate the flashing light.":
            $ carriage_2_actions_taken += 1
            $ madge_trust += 2
            jump go_to_light

        "Wait and see if anything transpires.":
            $ carriage_2_actions_taken += 1
            jump go_to_carriage_2_interlude

        "Complain to Crow.":
            $ carriage_2_actions_taken += 1
            $ madge_trust -= 1
            jump go_to_crow_2


label go_to_woman:
    "I tread over lightly to the sleeping woman, taking care not to disturb her."
    "Her head bobs in time to the heavy rattling in her throat."
    "Every now and then, she mutters a slew of words fervently like a prayer."
    "This is made more comical by the fact that she's wearing a set of devil horns and a red cape."
    "By her side lies a matching flame-colored trident."

    remy "It feels as if I'm sneaking up on someone."
    remy "Or maybe sneaking out of the house when I was young."
    remy "Hmm… how long ago was that?"
    remy "Wait, do I know this lady?"

    "A loud snore breaks me out of my reverie."

    if remembers_madge == True:
        sleeping_woman "zZZzzzZZ… Maybe those twins could help."
        sleeping_woman "Weren't you together with… Zzzz-ZZZ?"
        sleeping_woman "Music… zzZZ…"

        "And then it hits me."

        remy "Aunt Madge!"
        
        "She jolts awake, eyes darting around frantically."

        madge "Remy?"
        madge "Is that you?"

        remy "Aunt Madge, it's me!"
        remy "It's me!"
        remy "Can you see me?"

        "She looks around, seemingly unaware that I'm standing inches away from her."
        "Sighing, she gives a bittersweet smile and relaxes back into her seat again."

        madge "You'll always be with me, which is more than I could ever ask for."
        madge "Happy Halloween, lil' boo."

        "Releasing a deep breath, she closes her eyes and falls back to sleep peacefully."

        jump go_to_carriage_2_interlude

    else:
        sleeping_woman "zzzZZZ… Were you out late with those kids again? zZZzzz…"
        sleeping_woman "They're bad news.  Zzzz-ZZzzz…"
        sleeping_woman "Especially Al… zzZZ…"
        sleeping_woman "That electronic racket… N-n-noise…"
        sleeping_woman "Back in my day…"
        sleeping_woman "ZZZ-Zzzz…"

        remy "Hello?"
        remy "Hellooo?"
        remy "Can you hear me?"

        "She doesn't respond."
        "Turning away, she continues sleeping."

        jump go_to_carriage_2_interlude


label go_to_light:
    "Heading toward the blinking light, I hear some sorta nostalgic synthwave tune playing in a loop."
    "The notes grow sharper and more intense as I arrive."
    "{i}'What is that? Elevator music?'{/i}"
    "The accusation rings loud and clear in my ears, and I clench my fists."
    "A peal of laughter follows."
    "But when I turn around, there's no one there, save for the sleeping woman at the back and Crow, who's eyeing me curiously."
    "I wonder what that's all about."

    scene bg phone # (POTENTIAL PLACEHOLDER) Will finalize more later.

    remy "Is that… an old phone…?"
    remy "Wow, when was the last time I saw one of these?"
    remy "No one really uses them anymore."
    remy "It's either holos or neurals nowadays…"
    remy "I mean, why would you wanna lug one of these clunky pieces with you just to hit up your friends?"
    remy "Hmm… there's one missed call."

    show phone vibrates # (POTENTIAL PLACEHOLDER) Will finalize more later.

    remy "Oh, a new message?"
    remy "I really shouldn't pry… but this phone… it feels familiar?"

    menu investigate_phone_1:
        "Swipe open the phone.":
            $ phone_pass = renpy.input("Password?", length=5)
            $ phone_pass = phone_pass.strip().lower()

            if phone_pass == "madge":
                $ madge_trust += 2

                jump open_phone
            
            else:
                "Incorrect password."

                menu investigate_phone_2:
                    "Try again.":
                        jump investigate_phone_1
                    
                    "Give up.":
                        $ madge_trust -= 1

                        remy "Well, I guess that's enough fun for tonight."

                        jump go_to_carriage_2_interlude

        "Leave the phone alone.":
            $ madge_trust -= 1

            remy "I don't have any use for this junk."

            jump go_to_carriage_2_interlude


label open_phone:
    "Phone unlocked."

    remy "Hey, that did it."
    remy "Thanks, Madge, whoever you are."

    unknown_message "It's been over a year now."
    unknown_message "Can you believe it?"
    unknown_message "Time flies."

    remy "No shit, wait, who's this?"

    show phone vibrates # (POTENTIAL PLACEHOLDER) Will finalize more later.

    unknown_message "I wish I could see you again… just once."
    unknown_message "I remember when you were a wee little one, how your angry fist wrapped around my pinky finger."
    unknown_message "So tiny and small."
    unknown_message "Yet such a handful!"
    unknown_message "I feel as if I'm forgetting pieces of you."
    unknown_message "How you look like gets blurrier in my head."
    unknown_message "Your features… eroding like a weathered rock…"

    menu phone_response_1:
        "Find out the stranger's identity.":
            $ madge_trust += 1

            remy_message "Who is this?"
            unknown_message "Has it been so long that you've forgotten me too?"

            jump phone_section_1

        "Ask about the stranger's situation.":
            $ madge_trust += 1

            remy_message "What's happened to you?"
            unknown_message "You're gone… for good, and I just miss you."

            jump phone_section_1
        
        "Don't respond.":
            $ phone_no_response += 1

            jump phone_section_1

        "Put down the phone and leave.":
            $ madge_trust -= 1

            jump go_to_carriage_2_interlude


label phone_section_1:
    unknown_message "Call me a crazy old lady all you want, but writing like this… makes me think of writing with you back then."
    unknown_message "{i}Who're you out with?{/i}"
    unknown_message "{i}What time are you getting back?{/i}"
    unknown_message "{i}Hey, my place ain't a hotel, kid!{/i}"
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
            unknown_message "Maybe that's why… well, it's too late now."

            jump phone_section_2

        "Question her reasons for writing to me.":
            $ madge_trust += 1

            remy_message "Why are you telling me all this?"

            unknown_message "Because you never wanted this old phone!"
            unknown_message "Your friends made fun of it!"
            unknown_message "What with the new tech that's all the rage these days."
            unknown_message "Bah! I don't trust it."
            unknown_message "I think it might have led to you… ahh, never mind."

            jump phone_section_2

        "Don't respond.":
            $ phone_no_response += 1

            jump phone_section_2

        "Shut her down before it gets worse.":
            $ madge_trust -= 1

            remy_message "You've got the wrong number, lady."

            unknown_message "I understand."
            unknown_message "After everything that happened, you probably don't want to speak with me again."

            "Phone disconnects."

            jump go_to_carriage_2_interlude


label phone_section_2:
    unknown_message "When I raised you as my own, I swore I'd never abandon you like your folks did."
    unknown_message "I know I was harsh with you, I just wanted you to be safe."
    unknown_message "But I ended up pushing you away."
    unknown_message "That night when you had enough and left…"
    unknown_message "If I could take it all back and change things, I would."

    menu phone_response_3:
        "Empathize with her." if phone_no_response == 0:
            $ madge_trust += 2

            remy_message "Hey, you did your best, even if we had our differences."
            remy_message "You cared a lot about me."
            remy_message "It'll never be perfect and there's so many other things that could've been said or done."
            remy_message "But I don't want you to worry about that."
            remy_message "I don't blame you for what happened to me."
            remy_message "It wasn't within anyone's control."

            unknown_message "Thank you for writing that."
            unknown_message "It still hurts, up to today, and I wish we had a chance to talk face to face, but this will do for now."
            unknown_message "I'm sorry."
            unknown_message "You'll always be my lil' boo, I hope you know that."

            jump phone_section_3

        "Tell her it doesn't matter any more.":
            $ madge_trust += 1

            remy_message "It's in the past now, you should forget about it."
            remy_message "There's nothing else you can do anyway."

            unknown_message "I guess you're right."
            unknown_message "It's over, and if forgetting is what you want, I'll try."
            unknown_message "But I don't think I could ever forgive myself."

            jump phone_section_3

        "Blame her.":
            $ madge_trust -= 1

            remy_message "It's your fault that I ended up the way I am."

            unknown_message "I'm so sorry."
            unknown_message "Please forgive me."

            "Phone disconnects."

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
            remy_message "I remember you, Aunt Madge, through the good and the bad, you were there."
            remy_message "And I'll be here too, just not in the way you're used to."
            remy_message "But didn't you always say, {i}'Goodbyes aren't forever'{/i}?"

            madge_message "Remy! You finally recall everything now, don't you?"
            madge_message "It's been ages where I've felt nothing but grief, and I'm tired… so tired of it."
            madge_message "Reading these words from you fills me with hope that, someday, it'll be alright again."
            madge_message "By the way, when you were still staying with me, I noticed you tinkering away in the early hours on your music."
            madge_message "What came of it?"

            madge_message "A song like that needs to be heard, that's all I'll say."
            madge_message "I guess it's time for goodbye?"
            madge_message "Well, goodbye, boo… but not forever."

            "Phone disconnects."

            jump go_to_carriage_2_interlude

        "Encourage her habit.":
            $ madge_trust += 1

            remy_message "If it makes you feel better, why not?"
            remy_message "I don't see any harm in doing so."

            unknown_message "I'll take your word for it and keep writing then."
            unknown_message "You'll answer back, won't you?"

            "Phone disconnects."

            jump go_to_carriage_2_interlude

        "Don't respond.":
            $ phone_no_response += 1

            if phone_no_response == 4:
                unknown_message "Who am I kidding?"
                unknown_message "There's never been anyone at the end of the line."
                unknown_message "I'm all alone."

                "Phone disconnects."

                jump go_to_carriage_2_interlude

            elif phone_no_response <= 3:
                unknown_message "I guess that's it, then?"
                unknown_message "We didn't even get to say goodbye."

                "Phone disconnects."

                jump go_to_carriage_2_interlude


label go_to_carriage_2_interlude:
    "The train rumbles, rocking and swaying gently to its side."

    if carriage_2_actions_taken <= 1:
        "Outside, a myriad of neon lights from the city glow like one gigantic advertisement, blazing against the pitch black sky."
        "Time passes."

        jump carriage_2_actions

    else:
        "Crow's whistling echoes around the corner."
        "It's time."


        jump carriage_2_end


label go_to_crow_2:
    "I confront Crow, demanding to know what the deal is."

    remy "Hey, what's up with all this cryptic bullshit, huh?"
    remy "Why do I have to go around like Scooby-Doo and figure out some mystery case?"
    remy "Oh, is this what this is?"
    remy "A murder mystery?"
    remy "Hah! You got me."
    remy "Gimme a break already."

    crow "Patience is a virtue, Remy."
    crow "So is knowing where to look for your answers."
    crow "If you're unwilling to put in the work yourself, then perhaps what you left behind wasn't truly important to you."
    crow "That's all I have to say."
    crow "Now, excuse me, I'm busy making tweaks to this sample."

    "Crow activates an integrated digital audio workstation and listens intently, ignoring you."

    jump go_to_carriage_2_interlude


label carriage_2_end:
    crow "I'm afraid that's all you have for this carriage."
    crow "I hope you're slowly piecing things together, but we need to press on."
    
    menu carriage_2_end_response:
        "I'm ready.":
            remy "Let's go then."
            crow "Follow me."
            remy "Gotcha."
            
            "I nod curtly and continue, accepting what fate has in store for me next."
            
            $ wait_time = time_until_next_beat(carriage_2)
            pause wait_time
            $ transition_to_next_carriage(carriage_2, carriage_3)

    
            scene bg carriage_3 with Fade(transition_fade_out_time, transition_hold_time, transition_fade_in_time, color=transition_bg_color)

            jump carriage_3_start
        
        "Stop, I want to leave!":
            remy "This is just too much."
            remy "I can't take it."
            remy "Let me out!"
            
            "With a quiet look of disappointment, Crow ushers me toward another door that I've not noticed before."
            "Hastily, I make my way through it without saying goodbye."
            
            jump bad_ending