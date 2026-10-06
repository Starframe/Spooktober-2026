init offset = -2

#-----------------------------------------------------------------------------------------------------------------------------------
# AUDIO ZONE
#-----------------------------------------------------------------------------------------------------------------------------------
# Music catgroy volumes
define vol_c0 = 1.0
define vol_c1 = 0.125
define vol_c2 = 0.125
define vol_c3 = 0.4

define carriage_3_full_mix_volume = 1.0

# SFX category volumes
default vol_cat_meow = 2.0
default vol_cat_growl = 2.0
default vol_cat_collar = 3.0
default vol_cat_purr = 2.0
default vol_snore = 2.0
default vol_door = 5.0
default vol_phone = 1.0
default vol_ui_stinger = 1.0
default vol_ghostly_laughter = 1.8
default vol_cello_stinger = 0.125

define audio.hover_sound = "<volume 0.4>audio/ui_hover.ogg"
define audio.activate_sound = "<volume 1.0>audio/ui_select_generic.ogg"
define audio.game_start_sound = "<volume 1.0>audio/ui_select_start.ogg"
define audio.dialogue_advance_sound = "<volume 0.125>audio/ui_dialogue_popup.ogg"
define audio.dialogue_box_sound = "<volume 0.125>audio/ui_dialogue_popup.ogg"

define carriage_3_full_mix = "audio/c3_full_mix.ogg"
define audio.door_open_sound = "<volume 1.0>audio/sfx_door_open.ogg"
define audio.door_close_sound = "<volume 1.0>audio/sfx_door_close.ogg"

define carriage_3_music_tiers = [
    (0, "audio/c3_music_l0.ogg", vol_c3),
    (6, "audio/c3_music_l1.ogg", vol_c3), #the 6 is the twins trust value to set to
]

define carriage_3_switch_beats = 1     # 1 = switch on the next beat, 4 = on the next bar
define carriage_3_switch_lead = 0.0 

init python:
    class Carriage():
        def __init__(self, number, bpm, music_loop, music_transition, transition_fade_in_duration, transition_fade_out_duration, loop_volume=1.0, transition_volume=1.0):
            self.number = number
            self.bpm = bpm
            self.music_loop = music_loop
            self.music_transition = music_transition
            self.transition_fade_in_duration = transition_fade_in_duration
            self.transition_fade_out_duration = transition_fade_out_duration
            self.loop_volume = loop_volume
            self.transition_volume = transition_volume

define carriage_0 = Carriage(0, 85, "audio/c0_music.ogg", "audio/transition1_c0-c1.ogg", 0.01, 0.01, loop_volume=vol_c0, transition_volume=1.0)
define carriage_1 = Carriage(1, 85, "audio/c1_music.ogg", "audio/transition2_c1-c2.ogg", 0.01, 0.01, loop_volume=vol_c1, transition_volume=1.0)
define carriage_2 = Carriage(2, 100, "audio/c2_music.ogg", "audio/transition3_c2-c3.ogg", 0.01, 0.01, loop_volume=vol_c2, transition_volume=1.0)
define carriage_3 = Carriage(3, 125, "audio/c3_music_l0.ogg", "audio/transition3_c2-c3.ogg", 0.01, 0.01, loop_volume=vol_c3, transition_volume=1.0)

#overriding the main menu music by manually defining it in the screens page
#define config.main_menu_music = "<volume %.2f>%s" % (carriage_0.loop_volume, carriage_0.music_loop)

init python:
    class EndingMusic():
        def __init__(self, bpm, loop, transition, volume=1.0):
            self.bpm = bpm
            self.loop = loop
            self.transition = transition
            self.volume = volume

define ending_bad_from_c1           = EndingMusic(85,  "audio/end_c1_bad_looped.ogg",  "audio/transition4_c1-end_bad.ogg")
define ending_bad_from_c2           = EndingMusic(100, "audio/end_c2_bad_looped.ogg", "audio/transition4_c2-end_bad.ogg")
define ending_bad_from_c3           = EndingMusic(125, "audio/end_c3_bad_looped.ogg", "audio/transition4_c3-end_bad.ogg")
define ending_neutral_from_c3       = EndingMusic(125, "audio/end_c3_neutral_looped.ogg", "audio/transition4_c3-end_neutral_5sec.ogg")
define ending_good                  = EndingMusic(125, "audio/transition4_c3-end_good_5sec.ogg", "audio/end_trans_good.ogg")

default current_carriage_num = 0
default came_from_ending = False
default ending = None

#used specifically for adding a low pass filter and a phone category to allow filtering on that
init python:
    renpy.music.register_channel(name="phone", mixer="sfx", loop=True)
    
    af = renpy.audio.filter

#-----------------------------------------------------------------------------------------------------------------------------------
# VISUALS ZONE
#-----------------------------------------------------------------------------------------------------------------------------------

# Transition between carriages management
define transition_fade_in_time = 1
define transition_hold_time = 3
define transition_fade_out_time = 1
define transition_bg_color = '#000000'

image splash spooktober:
    "splash_spooktober.png"

image splash logo:
    "splash_game_logo.png"

image grey:
    "#2B2B2B"

image logo_menu_turning:
    "gui/logo_main_menu_turning.png"
    anchor (0.5,0.5)
    subpixel True
    rotate 0
    linear 10 rotate 360*4 
    pause 1.0
    linear 10 rotate -360*4
    pause 1.0
    repeat

image logo_menu_turning_tape_left:
    "gui/logo_main_menu_turning_tape.png"
    anchor (0.5,0.5)
    subpixel True
    rotate 0
    parallel:
        linear 10 rotate 360*2 
        pause 1.0
        linear 10 rotate -360*2
        pause 1.0

    parallel:
        linear 10 zoom .5
        pause 1.0
        linear 10 zoom 1.0
        pause 1.0
    repeat

image logo_menu_turning_tape_right:
    "gui/logo_main_menu_turning_tape.png"
    anchor (0.5,0.5)
    subpixel True
    rotate 0
    zoom 0.5
    parallel:
        linear 10 rotate -360*2
        pause 1.0
        linear 5 rotate 360*2
        pause 1.0

    parallel:
        linear 10 zoom 1.0
        pause 1.0
        linear 10 zoom 0.5
        pause 1.0
    repeat

image logo_menu_animated:
    
    contains:
        "logo_menu_turning_tape_left"
        pos (147,129)
    contains:
        "logo_menu_turning_tape_right"
        pos (361,129)
    contains:
        "gui/logo_main_menu_base.png" 
        pos (0,0)

    contains:
        "logo_menu_turning" 
        pos (147,129)
    
    contains:
        "logo_menu_turning" 
        pos (361,129)

define logo_menu = "logo_menu_animated" #Image("gui/logo_main_menu.png")



# track, what carriage we are in
## set to file name to use
define level_index = "save_file"
#-----------------------------------------------------------------------------------------------------------------------------------
# CHARACTER ZONE
#-----------------------------------------------------------------------------------------------------------------------------------

# Remy (Player)
define remy = Character("Remy")
define thoughts = Character("Remy (thinking)")
define remy_message = Character("Remy (Message)")

image remy default:
    "remy_default.png"

image remy glitch:
    "remy_glitch.png"

image remy face:
    "remy_face.png"

image remy face fullbody:
    "remy_face_fullbody.png"

# Crow
define crow = Character("Crow")

image crow default:
    "crow_default.png"

# Juno
define juno = Character("Juno")

image juno default: # no costume, no toy
    "juno_default.png"

image juno default toy: # no costume, with toy
    "juno_toy.png"

image juno costume: # with costume, no toy
    "juno_costume.png"

image juno costume toy: # with costume, with toy
    "juno_costume_toy.png"

# Madge
define madge = Character("Aunt Madge")
define madge_message = Character("Aunt Madge (Message)")

image madge default:
    "madge_default.png"

image madge costume:
    "madge_costume.png"

image madge icon:
    "madge_icon.png"

# Ambrose
define ambrose = Character("Ambrose")

image ambrose default:
    "ambrose_default.png"

image ambrose costume:
    "ambrose_costume.png"

# Alana
define alana = Character("Alana")

image alana default:
    "alana_default.png"
image alana costume:
    "alana_costume.png"

# One-off / Secondary
define cat = Character("Cat")
define unknown_message = Character("Unknown (Message)")
define sleeping_woman = Character("Sleeping Woman")


# Define where character sprites show up on screen. left is only used by player
transform right:
    xalign 0.75
    yalign 1.0

transform left:
    xalign 0.0
    yalign 1.0

transform juno_reveal:
    xalign 0.95
    yalign 1.0
    zoom 0.7

transform juno_scale_only:
    zoom 0.7

#-----------------------------------------------------------------------------------------------------------------------------------
# GAMEPLAY ZONE
#-----------------------------------------------------------------------------------------------------------------------------------

# UNIVERSAL

## Character trust levels
default juno_trust = 0
default madge_trust = 0
default twins_trust = 0

## Memory unlocks
default remembers_juno = False
default remembers_madge = False
default remembers_ambrose = False
default remembers_alana = False

## Ending point thresholds
# maybe a sum of madge and twins to then factor against these thresholds
define ending_threshold_neutral = 11
define ending_threshold_good = 21

# INTRO
default crow_intro_1_menuset = set()
default crow_intro_2_menuset = set()

default intro_memory_question = 0

image bg train_start = "images/train.png"


# CARRIAGE 1
image bg carriage_1 = "images/carriage_1.png"

image bg juno_closeup = "images/carriage_1_juno_closeup.png"

default juno_1_menuset = set()
default juno_3_menuset = set()

default play_with_cat = False
default find_password = False

# CARRIAGE 2
image bg carriage_2 = "images/carriage_2.png"

image bg phone_locked_closeup = "images/carriage_2_phone_locked_closeup.png"
image bg phone_locked_mid = "images/carriage_2_phone_locked_mid.png"
image bg phone_ringing_closeup = "images/carriage_2_phone_ringing_closeup.png"
image bg phone_ringing_mid = "images/carriage_2_phone_ringing_mid.png"
image bg phone_wide = "images/carriage_2_phone_wide.png"

default carriage_2_menuset = set()
default carriage_2_actions_taken = 0

default phone_pass = ""
default phone_no_response = 0


# CARRIAGE 3
image bg carriage_3 = "images/carriage_3.png"

default carriage_3_menuset = set()
default carriage_3_actions_taken = 0

default visited_keyboard = False
default holds_lucky_object = False


default alana_angry = False
default alana_shocked = False
default alana_stage = 0
default alana_heard_mix = False
default ambrose_angry = False
default ambrose_shock_dx_done = False
default ambrose_drop_done = False
default couch_reward_done = False
default reach_through_done = False
default carriage_3_actions_since_alana_denial = 0


# ENDINGS
image bg train_end = "images/train.png"