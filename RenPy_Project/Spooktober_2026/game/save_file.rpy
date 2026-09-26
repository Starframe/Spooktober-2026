#-----------------------------------------------------------------------------------------------------------------------------------
# MUSIC ZONE
#-----------------------------------------------------------------------------------------------------------------------------------
init python:
    class Carriage():
        def __init__(self, number, bpm, music_loop, music_transition, transition_fade_in_duration, transition_fade_out_duration):
            self.number = number
            self.bpm = bpm
            self.music_loop = music_loop
            self.music_transition = music_transition
            self.transition_fade_in_duration = transition_fade_in_duration
            self.transition_fade_out_duration = transition_fade_out_duration


define carriage_0 = Carriage(0, 85, "audio/c0_loop.ogg", "audio/c0_transition.ogg", 0.01, 0.01) #main menu/intro
define carriage_1 = Carriage(1, 85, "audio/c1_loop.ogg", "audio/c1_transition.ogg", 0.01, 0.01)
define carriage_2 = Carriage(2, 100, "audio/c2_loop.ogg", "audio/c2_transition.ogg", 0.01, 0.01)
define carriage_3 = Carriage(3, 125, "audio/studio_bed_loop.ogg", "audio/c3_transition.ogg", 0.01, 0.01)


#-----------------------------------------------------------------------------------------------------------------------------------
# VISUALS ZONE
#-----------------------------------------------------------------------------------------------------------------------------------

# Transition between carriages management
define transition_fade_in_time = 1
define transition_hold_time = 5
define transition_fade_out_time = 1
define transition_bg_color = '#000000'

# Slow move transitions
init python:
    define.move_transitions("slow_move_1", 1.0)
    define.move_transitions("slow_move_2", 2.0)

define slow_enter_left = MoveTransition(3.0, enter=offscreenleft, enter_time_warp=_warper.easein)
define slow_exit_right = MoveTransition(3.0, leave=offscreenright, leave_time_warp=_warper.easeout)

define slow_dissolve = Dissolve(1.0)

image splash spooktober:
    "splash_spooktober.png"

#-----------------------------------------------------------------------------------------------------------------------------------
# CHARACTER ZONE
#-----------------------------------------------------------------------------------------------------------------------------------

# Remy (Player)
define remy = Character("Remy")
define thoughts = Character("Remy (thinking)")
define remy_message = Character("Remy (Message)")

image remy default:
    "pc_placeholder"

# Crow
define crow = Character("Crow")

image crow default:
    "pc_default"

# Juno
define juno = Character("Juno")

image juno default:
    "pc_default"

# Madge
define madge = Character("Aunt Madge")
define madge_message = Character("Aunt Madge (Message)")

image madge default:
    "pc_default"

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

# Cat
define cat = Character("Cat")

# One-off / Secondary
define unknown_message = Character("Unknown (Message)")
define sleeping_woman = Character("Sleeping Woman")


# Define where character sprites show up on screen. left is only used by player
transform right:
    xalign 0.75
    yalign 1.0

transform left:
    xalign 0.0
    yalign 1.0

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
define ending_threshold_neutral = 3
define ending_threshold_good = 5

# INTRO
default crow_intro_1_menuset = set()
default crow_intro_2_menuset = set()

default intro_memory_question = 0

image bg train_start = "images/train.png"


# CARRIAGE 1
image bg carriage_1 = "images/carriage_1.png"

default juno_1_menuset = set()
default juno_3_menuset = set()

default try_to_pet = False
default find_password = False

# CARRIAGE 2
image bg carriage_2 = "images/carriage_2.png"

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

#Below ensures scaling musical thresholds based on how we tune the neutral and good endings
define carriage_3_music_tiers = [
    (0, "audio/studio_bed_loop.ogg"),
    (2, "audio/studio_with_drums.ogg"),
    # (6, "audio/studio_third_layer.ogg"),
]
define carriage_3_full_mix = "audio/studio_full_mix.ogg"
define carriage_3_switch_beats = 1     # 1 = switch on the next beat, 4 = on the next bar
define carriage_3_switch_lead = 0.0 

# ENDINGS
## TBA

# Placeholder variables