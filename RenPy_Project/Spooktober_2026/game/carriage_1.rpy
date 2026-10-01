init python:
    cat_sounds = [
        "audio/sfx_cat_meow-000.ogg",
        "audio/sfx_cat_meow-001.ogg",
        "audio/sfx_cat_meow-002.ogg",
        "audio/sfx_cat_meow-003.ogg",
        "audio/sfx_cat_meow-004.ogg",
        "audio/sfx_cat_meow-005.ogg"
    ]
    cat_purr_sounds = [
        "audio/sfx_cat_purr-001.ogg",
        "audio/sfx_cat_purr-002.ogg",
        "audio/sfx_cat_purr-003.ogg",
        "audio/sfx_cat_purr-004.ogg"
    ]
    cat_growl_sounds = [
        "audio/sfx_cat_growl-001.ogg",
        "audio/sfx_cat_growl-002.ogg",
        "audio/sfx_cat_growl-003.ogg",
        "audio/sfx_cat_growl-004.ogg",
        "audio/sfx_cat_growl-005.ogg"
    ]
    cat_collar_sounds = [
        "audio/sfx_cat_collar-001.ogg",
        "audio/sfx_cat_collar-002.ogg",
        "audio/sfx_cat_collar-003.ogg",
        "audio/sfx_cat_collar-004.ogg"
    ]

label carriage_1_start: # assume all characters present are set to hidden at load
    $ level_index = "carriage_1"
    $ wait_time = time_until_next_beat(carriage_0)
    $ renpy.pause(wait_time, hard=True)

    scene black with Dissolve(transition_fade_out_time)
    $ transition_to_next_carriage(carriage_0, carriage_1)
    $ renpy.pause(transition_hold_time, hard=True)

    scene bg carriage_1 with Dissolve(transition_fade_in_time)
    $ renpy.pause(transition_fade_in_time, hard=True)

    show crow default at right
    with slow_move_2inleft
    pause (1.0)

    show remy default at left
    with slow_move_2inleft

    "As I follow Crow to a quieter- no, empty carriage-"
    "-I can't help but wonder how any of this is possible."
    "Why can't I remember how I got here? Why can't I remember the previous day?"
    "Why {i}can't{/i} I remember-"
    
    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    cat "ekekek... mrrreow..."
    remy "Huh?"
    "I hear a cat... on the train?"

    scene bg juno_closeup
    hide remy default
    hide crow default  
    show juno costume at right, juno_scale_only
    with dissolve

    "I look past Crow to see a tuxedo cat dressed as a witch."
    "It's sitting on seat close to the next gangway door."
    "A portion of the cat has black fur, possibly synthetic."
    "The rest of its body is covered in light, translucent plasteel, revealing a web of fiberoptic wires underneath."
    "The cat is focusing on something under the opposite seat."
    "I can't see what it is, but its tail is impatiently flicking back and forth."
    "That's cute as shit."

    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    cat "mrrreow..." # "I can't get to it... I'm frustrated. I want it. But I can't get to it..."

    scene bg carriage_1
    hide juno costume
    show remy default at left
    show crow default at right
    with dissolve
    
    crow "Hmm hm! What an adorably sad cat!"
    
    "I turn to Crow nonchalantly."

    remy "..."

    crow "What? She wants something too, can't you relate?"
    remy "I mean, don't we all?"
    crow "Hmm hm!"

    "I ignore Crow's chuckles."

    hide crow default
    hide remy default
    with slow_dissolve

    "I walk to the cat with the intent to give pets without thinking."
    "It seems right but... why am I questioning that?"

    scene bg juno_closeup
    show juno costume at right, juno_scale_only
    with dissolve

    "As I get closer-"

    play sound (renpy.random.choice(cat_growl_sounds)) volume vol_cat_growl
    cat "{size=+5}HIIISS!{/size}" # "WHO IS THIS? WHO ARE YOU?? GET AWAY FROM ME! FUCK OFF!" (either sees or senses Remy)

    play sound (renpy.random.choice(cat_collar_sounds)) volume vol_cat_collar
    "The cat suddenly turns to me with her ears lowered. Her collar jingles with her sudden movement."

    remy "A-ah!" with vpunch

    "I jump back in surprise."

    play sound (renpy.random.choice(cat_growl_sounds)) volume vol_cat_growl
    cat "Grrrrrowl..." # "Stay AWAY. I will bite or scratch your face to keep you AWAY."
    remy "Hey hey! I'm not gonna hurt you! Why would you think that?"

    scene bg carriage_1
    hide juno costume
    show remy default at left
    show crow default at right
    with dissolve
    pause(0.5)

    crow "I mean, how would you react if a person suddenly made themselves known?"

    "Crow chuckles again."

    remy "Zip it, bird-for-brains."

    "Crow continues to chuckle, clearly enjoying the show."
    "Interestingly, the cat doesn't seem to mind or even {i}notice{/i} Crow."
    "She's been staring daggers at me the whole time."

    scene bg juno_closeup
    hide remy default
    hide crow default
    show juno costume at right, juno_scale_only
    with dissolve
    
    play sound (renpy.random.choice(cat_growl_sounds)) volume vol_cat_growl
    cat "Grrrrrrrrr..." # "GO AWAY. I don't trust you! Don't come near me!"
    remy "I promise {i}I will not hurt you{/i}."
    
    menu carriage_1_actions: # Actions for approaching Juno.
                
        "Leave the cat alone.":
            jump leave_juno_1
        
        "Let the cat sniff you.":
            $ juno_trust += 1
            jump let_juno_sniff


label let_juno_sniff:
 
    scene bg carriage_1
    hide juno costume
    show remy default at left
    show crow default at right
    with slow_dissolve

    "I wonder, don't cats like sniffing things they don't recognize?"

    remy "{size=-5}Maybe if I let her sniff me..?{/size}"
    crow "{size=-5}Maybe something happens? Ohoho...{/size}"

    scene bg juno_closeup
    hide remy default
    show juno costume at right, juno_scale_only
    with slow_dissolve

    "Ignoring Crow, I kneel slighty to be closer to her level and slowly offer my index finger."
    "Her green eyes intently follow my finger. Her body language doesn't change as I get closer."
    "Maybe this was right?"
    "She sniffs my finger for a few seconds..."
    "...and she relaxes slightly."

    remy "See? I'm not gonna do anything. It's ok."

    scene bg carriage_1
    hide juno costume
    show remy default at left
    show crow default at right
    with slow_dissolve

    crow "Hm! I'm surprised she can smell you. Cats have sharper senses than I recall."
    remy "Yeah, but she's still defensive."

    scene bg juno_closeup
    show juno costume at right, juno_scale_only
    hide remy default
    hide crow default
    with slow_dissolve

    "What else can I do to show I'm not scary?"
    
    menu juno_interactions_1:
        set juno_1_menuset
        
        "Try to pet the cat.":
            $ juno_trust -= 1
            jump go_to_pet_cat_1
    
        "Look at her name tag.":
            jump look_at_collar_1
            
        "Look for the object she was staring at earlier.":
            $ juno_trust += 2
            jump look_for_toy
    
        "Give up. The cat is clearly still too scared.":
            jump leave_juno_1


label look_at_collar_1:
    $ find_password = True
        
    "Maybe if I call her name? Hopefully her fiberoptics are for more than just looks."
    
    "I look closely at her collar for her name tag."
    play sound (renpy.random.choice(cat_collar_sounds)) volume vol_cat_collar
    "The name tag is quite dated. A simple gold disk with a name and phone number imprinted on it."
    
    remy "'M..Madge?' Strange name for a cat."
    
    cat "..." # ...
    
    "Besides an ear flick, the cat doesn't respond to the name."
    
    jump juno_interactions_1


label go_to_pet_cat_1: # Remy tries to pet Juno and Juno no likey.

    "I instinctively raise my hand to pet her. Maybe she trusts me enough for pets?"
    "As my hand reaches towards her head, she swipes!"
    
    play sound (renpy.random.choice(cat_growl_sounds)) volume vol_cat_growl
    cat "{size=+5}HISS{/size}!" with hpunch # Don't do that!! Who said you had permission!"
    remy "Ow?! Sorry!"
    
    scene bg carriage_1
    hide juno costume
    show remy default at left
    show crow default at right
    with slow_dissolve
    
    crow "Well, what did you expect to happen? She was demanding you piss off."
    
    "I ignore Crow's quip as I realize... her paw went {i}right through me{/i}."
    "I swear I felt the claws but... there's no marks."
    "I know I'm dead but... that's so weird."
    "I felt my pinch earlier, but not that guy running through me."
    "{i}But{/i} now this."
    
    remy "Goddamn... this is weird."
    crow "It's really not."
    
    "Crow's smirking."
    
    scene bg juno_closeup
    show juno costume at right, juno_scale_only
    hide remy default
    hide crow default
    with slow_dissolve
    
    jump juno_interactions_1


label look_for_toy:

    "I almost forgot she was looking for something under one of the seats."
    "Maybe if I give her {color=#16c75e}whatever it is{/color} she'll trust me a little more."
    "As I stand back up-"
    
    play sound (renpy.random.choice(cat_growl_sounds)) volume vol_cat_growl
    cat "Grrrr..." # What are you doing moving like that? What are you planning on doing..?
    remy "{size=-5}Ohmyfuckinggod{/size} I swear I'm not gonna hurt you. Stop being a such drama queen."

    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    cat "...grr?" # Is that... them? Only they called me a queen... But I don't recognize this ghost!"

    scene bg carriage_1
    hide juno costume
    show remy default at left
    show crow default at right
    with slow_dissolve

    crow "...?"
    
    "We all exchange glances before I crouch down to check under the seats."

    hide remy default
    with moveoutbottom
    pause (0.5)

    "It doesn't take long to find a cat toy somehow lodged under the seat."

    # show the toy here (scene change?)
    
    "It's one of those {color=#16c75e}balls from a tower of tracks{/color}."
    "I'm guessing she smacked it out of the tower? Who knows."
    "The ball is {color=#16c75e}green{/color} and shaped like a potion."
    "How fitting for the holiday."
    "Actually, when looking at it more closely, the green matches her {color=#16c75e}eyes{/color}."

    # scene bg carriage_1 (if scene change happens)

    show remy default at left
    with moveinbottom
    pause (0.5)
    
    "I stand back up and turn to the cat and Crow."
      
    crow "Cats really play with shit like that?"
    remy "Yes, {i}cats really play with shit like this{/i}. They even like crumbled up plastic."
    crow "Did you people run out of mice or something?"

    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    cat "Mrrr?" # Is that my toy?"

    scene bg juno_closeup
    show juno costume at right, juno_scale_only
    hide remy default
    hide crow default
    with slow_dissolve
    
    "We both look at the cat, whose pupils are now dilated and body set to pounce."
    
    scene bg carriage_1
    hide juno costume
    show remy default at left
    show crow default at right
    with slow_dissolve
        
    crow "Oh. My. Goodness. What a darling."

    scene bg juno_closeup
    show juno costume at right, juno_scale_only
    hide remy default
    hide crow default
    with slow_dissolve

    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    queue sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    cat "Ekekekek. Ekekekek." # I want it but you're holding it. Please give me my toy."
    remy "This girl is talkative! You really want this thing, huh?"

    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    cat "Ekekekekekek!" # Yes I want the spring!"
    remy "This thing's the golden ticket, huh?"
    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    cat "Ekek." # Yes.
    crow "What a lovely voice~"

    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    queue sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    cat "Ekekekekek ekekekek." # I want the spring so bad. I don't care about whatever Crow just said."
    
    "She's constantly chirping."
    
    menu juno_interactions_2:
        
        "Give her the toy.":
            $ juno_trust += 1
            jump give_juno_toy
        
        "Play with her!":
            $ juno_trust += 2
            jump play_with_juno


label give_juno_toy:

    "Given how much this cat has been defensive, I toss the ball in her direction."
    
    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    cat "Merp!"
    
    hide juno costume
    with moveoutleft

    scene bg carriage_1
    with dissolve

    "She leaps for it! Her paws barely miss it as it smacks an adjacent seat."
    play sound (renpy.random.choice(cat_collar_sounds)) volume vol_cat_collar
    queue sound (renpy.random.choice(cat_collar_sounds)) volume vol_cat_collar
    "It rolls down the isle. Her collar jingles wildy as she gives chase!"
    
    show juno costume at center, juno_scale_only
    with moveinleft
    
    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    cat "Mah!"
    
    hide juno costume
    with moveoutright
    
    "She makes a silly noise as you grabs it with her mouth."
    "She freezes before wiggling her head and throwing it in the air."
    "She ends up dropping her witch hat in the process. Guess it wasn't attached too well." # change to juno without the hat and with the toy
    "But seems like she knows how to makes her own fun."

    show remy default at left
    with slow_dissolve
    
    show juno default toy at right, juno_scale_only
    with moveinright

    "After a bit, she comes to me with the ball in her mouth before dropping it."

    show juno default at right, juno_scale_only
    with dissolve

    "She knows how to play fetch? Who programmed that?"
   
    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    cat "...meow." # Throw it again, peasant.
    remy "Ok, imma throw it again!"
    
    "And I do."
    
    hide juno default
    with moveoutleft
    
    "She bolts for it and comes right back."
    "We play fetch for a while until..."

    show juno default toy at center, juno_scale_only
    with moveinleft
    pause (1.0)

    show juno default toy at right, juno_scale_only
    with slow_move_1

    "...she slows down before laying on her side, exposing her belly." # switch to juno without the toy or hat

    show juno default at right, juno_scale_only
    with dissolve

    "The ball rolls down the carriage as she lets go of it."
  
    jump juno_interactions_3


label play_with_juno:

    $ play_with_cat = True

    scene bg carriage_1
    hide juno costume
    show remy default at left
    with slow_dissolve

    "I slowly walk over to her, leading with the ball."
    
    show juno costume at right, juno_scale_only
    with slow_dissolve

    "She lowers her body into a stronger pounce form and her fiberoptics light up."
    "And she wiggles. She's so ready to play."
        
    remy "Ha!"
    
    "I move the ball side to side quickly. She follows it intently, sinking lower and lower into the seat."
    "I kneel and lean in closer until-"
    "{size=+10}BAP!{/size}" with hpunch

    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    "She smacks it!"

    hide juno costume
    hide remy default
    with dissolve

    "I don't jump back. I keep waving the ball around her while she swipes at it."
    "Her exicted mews and name tag's jingles fill the silence of the train."
    "She sneaks in a couple bites in attempt to it from me."
    "But she's not getting it! It's mine!"

    remy "Hahaha! Tough little girlie, aren't ya?"
    
    "She answers with another paw swipe, phantom-smacking my hand in the process." with hpunch
    "And losing her witch hat. Guess it wasn't attached too well." # switch to Juno without the toy and without the hat
    "We keep playing without a care in the... underworld? Limbo? I'm not sure."
    "Anyways, we keep playing until..."
    "...she slows down before laying on her side, exposing her belly."

    show juno default at right, juno_scale_only
    show remy default at left
    with dissolve
    
    jump juno_interactions_3


menu juno_interactions_3:
    set juno_3_menuset
            
    "Let the cat rest.":
        $ juno_trust -= 1
        jump leave_juno_2
    
    "Belly rubs!":
        $ juno_trust += 2
        jump juno_belly_rubs
    
    "Look at the collar.":
        $ juno_trust += 1
        jump look_at_collar_2_split


label juno_belly_rubs:

    "I go right for her belly for pets!"
    "Even if it's synthetic, her belly fur is so soft."
    
    play sound (renpy.random.choice(cat_purr_sounds)) volume vol_cat_purr
    cat "{i}Purrrrrrr... purrrrrr.{/i}"
    
    "And oh my {i}god{/i} she'sacatthatlovesbellyrubs omigod."
    
    crow "Overwhelmed, are we?"
    remy "Yes, shut up. She's the softest kitty in the world."
    crow "'She's the softest kitty in the world,' HAHAHAHA!"
    
    "I ignore Crow and keep petting until-"
    
    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    cat "Myak!" with vpunch # Ok stop petting me! I'm good!
    
    "She feigns a bite. She's clearly done with the pets."
    
    crow "Not so soft now, is she? Ohohoho..."
    remy "..."
    
    jump juno_interactions_3


label look_at_collar_2_split: # Not sure if it's better to have a short if/else section so the coverging dialogue isn't duplicated in this section.

    if find_password == True: # (slightly different dialogue if Remy checked the name tag already)
        play sound (renpy.random.choice(cat_collar_sounds)) volume vol_cat_collar
        remy "Let's get a better look at your name tag. You don't seem like a 'Madge' to me."

        jump look_at_collar_2
    
    else:
        remy "What's your name anyways? Can't call you 'girlie,' 'kitty,' or 'drama queen' forever."

        jump look_at_collar_2


label look_at_collar_2:

    "The cat remains relaxed as I reach for the name tag."

    hide remy default
    hide juno default
    with slow_dissolve

    if find_password == False:
        $ find_password = True

        play sound (renpy.random.choice(cat_collar_sounds)) volume vol_cat_collar
        "'Madge' is facing up. There's a phone number with it."
        "Nothing I can do with the number."

        remy "{size=-5}Madge?{/size}"
        cat "..." # ...
        remy "{size=-5}Hmm. Maybe not...{/size}"

    else:
        pass
        
    "I flip it around to check for another name."
    play sound (renpy.random.choice(cat_collar_sounds)) volume vol_cat_collar
    "It reads {color=#16c75e}{i}Juno{/i}{/color}."

    show remy default at left
    show juno default at center, juno_scale_only
    with slow_dissolve
        
    remy "{size=-5}...Juno...{/size}"

    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    juno "Mrrrrrrreow?" # Did you say my name?
    
    "Juno tilts her head to look at me."
    
    if juno_trust >= 6:
        $ remembers_juno = True # used for Carriage #3
        
        "That's... my cat."
        "I look up to Juno's face."

        remy "You're... my cat..!"
    
        "Before I know it, tears are streaming down."
    
        remy "Juno!"

        play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
        juno "Mrrrreooow!" # Remyyyyyy!
        remy "Oh my GOD! Juno! {i}Juno{/i}!"
             
        "I swoop Juno up into my arms and smush our faces together {size=-5}(without hurting her){/size}." with vpunch
        "I hadn't even realized that I was physically interacting with her. Maybe remembering Juno allowed this?"
        "Hopefully I don't get ghost tears all over her. But..."

        remy "Juno! Juno! Juno!"

        "...can't help myself from repeating Juno's name. It feels like everything is coming back."

        hide remy default
        show juno default at center, juno_scale_only
        with slow_dissolve

        "She's always been a cat with confidence, so I gave her a name befitting a queen: Juno."

        if play_with_cat == True:
            "When I play with her like this, you wouldn't know she usually acts more regal and demanding."
            "Demanding pets, demanding playtime, demanding treats-"
            "-laying in her fancy pet bed regally, I could go on."

        else:
            "The way she demands to play fetch like I owe it to her..."
            "The way she meows with authority..."
            "{i}Queen{/i}."

        show remy default at left
        show juno default at center, juno_scale_only
        with slow_dissolve

        "I place her on my lap and scratch under her chin. It's her favorite spot."
        "Juno makes biscuits in the air and purrs with an electric zing."
        
        play sound (renpy.random.choice(cat_purr_sounds)) volume vol_cat_purr
        juno "{i}Purrrrrrrr... purrrrrrr.{/i}"
        
        "I could sit here forever."
        "I don't want to let her go, but..."
         
        jump leave_juno_3
        
    else:
        remy "Oh? So your name is Juno?"
        play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
        queue sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
        queue sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
        juno "Mrrrreow! Meow! Meow!" # Yes! Remy, it's me! It's Juno!
                
        "Juno leaps onto my lap and paws at me. She wants more pets."
        "So I give her more pets."
        "I scratch behind her ears. Plasteel on metal doesn't sound too bad."
            
        play sound (renpy.random.choice(cat_purr_sounds)) volume vol_cat_purr
        juno "{i}Purrrrrr....{/i}"
        
        "Juno purrs quietly. She's content."
        
        jump leave_juno_3


label leave_juno_1: # Note: leaves this carriage early

    scene bg carriage_1
    hide juno costume
    show remy default at left
    show crow default at right
    with slow_dissolve

    "I stand still."
    
    remy "I'm... gonna leave you be. I scared you enough already."

    crow "Giving up already? I thought you liked cats?"
    remy "Look I {i}do{/i}! I like cats enough to know when to leave them alone!"
    remy "What I {i}don't{/i} like is scaring them! Did you bring me here to scare it??"
    
    "Crow looks... offended?"
    
    crow "{i}Gasp!{/i} How dare you turn that around on me!"
    
    "Scratch that, Crow is pretending to be offended."
    
    remy "{size=+2}{i}Siiiiiigh.{/i}{/size}"
    crow "Look kiddo, I'm not your mommy, daddy, or stuffy grandmama! You're free to do whatever you like."
    remy "Then let's get a move on. This was a waste of time."
    
    "Crow shrugs. We walk to the gangway door, trying to walk as far as possible from the cat to prevent scaring her further."

    scene bg juno_closeup
    show juno costume at right, juno_scale_only
    hide remy default
    hide crow default
    with slow_dissolve
    
    play sound (renpy.random.choice(cat_growl_sounds)) volume vol_cat_growl
    cat "Grrrrrrr..." # "Yeah... walk away you cowards."
    remy "I'm sorry, girlie..."

    scene bg carriage_1
    hide juno costume
    show remy default at left
    show crow default at right
    with slow_dissolve
    
    "As Crow opens the next gangway door, I hear her ears move. It's a familiar sound of plasteel rubbing together."
    play sound audio.door_open_sound

    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    cat "Mrreow?" # "Wait... only they would call me that..."
    pause (1.0)

    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    cat "Mrrrrreow...?"
    pause (1.0)

    $ chosen_cat_sound = "<from 0.2>" + renpy.random.choice(cat_sounds)
    play sound chosen_cat_sound volume vol_cat_meow fadein 0.05
    cat "......eow?"
        
    "The cat's sad meows fade as we walk through the door."
    
    hide remy default
    hide crow default
    with slow_dissolve
    pause (2.0)
    
    jump carriage_1_end


label leave_juno_2: # Note: leaves this carriage before Remy learns Juno's name.

    "She looks so peaceful, tuckered out from that playtime."
    "Maybe I should leave her alone for now."

    hide juno default
    with dissolve
    
    remy "Sweet dreams."
 
    "As I straighten up and turn to Crow..."
    
    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    cat "..mrrrrow?" # ...huh? Are you leaving already?

    hide remy default
    show juno default at center, juno_scale_only
    with dissolve
    
    "...the tired cat looks up at me with a sad expression."
    
    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    cat "Mrrrrrrrrow..?" # Nooo you should.. stay..."
    
    "She can't keep her eyes open but she wants me to stay."
    
    remy "Sleep well. Don't worry about a stranger like me."
    
    "She makes an attempt to get up, but she ends up adjusting her position with a big yawn. She closes her eyes and falls sound asleep."
    
    hide juno default
    with slow_dissolve
    pause (2.0)

    show remy default at left
    show crow default at right
    with dissolve
    
    remy "{size=-5}Guess it's time to go now?{/size}"
    crow "{size=-5}Certainly seems that way.{/size}"
    crow "{size=-5}Unless you want to sing a lullaby?{/size}"
    remy "{i}Siiigh.{/i}"

    hide crow default
    with dissolve
    
    "With a quiet chuckle, Crow walks to the next gangway door."
        
    show remy default at center
    with move

    if play_with_cat == True:
        remy "Oh! Hang on a sec."
        "I put down the ball. It's hers, not mine."

    else:
        pass

    "As I follow, I hear her robotic snores. It's a familiar sound. But it's best to leave her be."

    play sound audio.door_open_sound
    "Crow opens the gangway door. It's time to go."
    "Her snores fade as we walk through the door."

    hide remy default
    with slow_dissolve
    pause (2.0)
       
    jump carriage_1_end


label leave_juno_3: # Note: Remy learned Juno's name and doesn't have more to do in the carriage

    hide juno default
    with slow_dissolve

    show crow default at right
    with slow_dissolve

    crow "Hey."

    "Crow kneels down to pet Juno's back."

    hide crow default
    with slow_dissolve
    
    show juno default at center, juno_scale_only
    with slow_dissolve

    play sound (renpy.random.choice(cat_purr_sounds)) volume vol_cat_purr
    juno "{i}Purrrrr.{/i}" # Two people petting me? This is the life."

    hide juno default
    with slow_dissolve

    show crow default at right
    with slow_dissolve

    crow "I know I know, pets are wonderful, but-"

    "Crow turns to me with a stern yet understanding expression."

    crow "-I believe it's time to go."
    remy "I can't stay here?"
    crow "Both you and Juno need to understand where you're at now. Giving her your last pets is a suitable goodbye, no?"
    remy "N-no I-"

    hide crow default
    with slow_dissolve

    show juno default at center, juno_scale_only
    with slow_dissolve

    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    juno "Mew?" # Hm?

    "I don't have an answer. Crow's right. I-"

    hide juno default
    with slow_dissolve

    show crow default at right
    with slow_dissolve

    crow "You can't stay petting Juno for all eternity."

    "It's almost like Crow read my mind."

    crow "Maybe in the event she passes, but not now. She's got more life to live."

    hide crow default
    with slow_move_2outright

    show juno default at center, juno_scale_only
    with slow_dissolve

    "I look down at Juno. She looks back at me before jumping off my lap."

    hide juno default
    with moveoutbottom
    
    "She returns to her seat, kneading what little cushion there is."

    scene bg juno_closeup
    show juno default at right, juno_scale_only
    hide remy default
    with slow_dissolve

    "She yawns and sits to look at me."

    "One more for the road."

    "I scratch her head for the last time."

    play sound (renpy.random.choice(cat_purr_sounds)) volume vol_cat_purr
    juno "{i}Purr.{/i}" # Purr.

    scene bg carriage_1
    hide juno default
    show remy default at left
    with slow_dissolve

    "She walks in a circle before curling into a tight loaf. She yawns once more and her eyes slowly blink to a close."

    if play_with_cat == False:
        "I grab her toy and leave the hat. She was never a fan of hats."
        "I lay it next to her."

    else:      
        "I lay her toy next to her."

    scene bg juno_closeup
    show juno default toy at right, juno_scale_only
    hide remy default
    with slow_dissolve
    
    remy "Sweet dreams, Juno."

    play sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    queue sound (renpy.random.choice(cat_sounds)) volume vol_cat_meow
    juno "...mrrr...mrr.." # ...thanks...Remy...

    scene bg carriage_1
    hide juno default toy
    show remy default at left
    with slow_dissolve

    "I stand up and look to Crow, who's already at the end of the carriage."
    "As Crow opens the next gangway door, I hear her robotic snores. It's a familiar sound."
    
    "Her snores fade as we walk through the door."

    hide remy default
    with slow_dissolve
    pause (2.0)

    jump carriage_1_end


label carriage_1_end: # This is a space for the player to stop the story (going right to the bad ending, ignoring any built trust scores) here or continue to Carriage #2.
    
    "In the gangway connection, Crow stops and turns to me."

    show remy default at left
    show crow default at right
    with slow_dissolve
    
    crow "I'm afraid that's all you have for that carriage."
    crow "I know leaving an adorable cat can be hard, but there's much more ahead."
    
    menu carriage_1_end_response:
        "I can keep going.":
            remy "I want to see what's ahead."
            crow "Alright then, follow me."
            remy "Ok."
            
            "I quietly follow Crow to the next carriage."
            play sound audio.door_open_sound
            
            hide crow default
            hide remy default
            with slow_dissolve

            jump carriage_2_start
        
        "I can't go on!":
            remy "This is just too much."
            remy "{size=+2}I can't take it.{/size}"
            remy "{b}{size=+5}Let me outta here!{/size}{/b}"
            
            "With a quiet look of disappointment, Crow ushers me toward another door that I've not noticed before."
            play sound audio.door_open_sound
            pause(1.0)

            "Hastily, I make my way through it without saying goodbye."
            play sound audio.door_close_sound
            
            hide remy default
            with moveoutleft

            jump bad_ending
    