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
define carriage_3 = Carriage(3, 125, "audio/c3_loop.ogg", "audio/c3_transition.ogg", 0.01, 0.01)


# Universal
define remy = Character("Remy")
define crow = Character("Crow")

define juno = Character("Juno")
define madge = Character("Aunt Madge")
define ambrose = Character("Ambrose")
define alana = Character("Alana")

default juno_trust = 0
default madge_trust = 0
default twins_trust = 0

default remembers_juno = False
default remembers_madge = False
default remembers_ambrose = False
default remembers_alana = False

#used to tweak ending threshold without having to dive into the carriage files
# maybe a sum of madge and twins to then factor against these thresholds
define ending_threshold_neutral = 3
define ending_threshold_good = 5

#Transition between carriages management
define transition_fade_in_time = 1
define transition_hold_time = 5
define transition_fade_out_time = 1
define transition_bg_color = '#000000'


# Intro
default crow_intro_1_menuset = set()
default crow_intro_2_menuset = set()

default intro_memory_question = 0


# Carriage 1
image bg carriage_1 = "images/carriage_1.png"
define cat = Character("Cat")

default juno_1_menuset = set()
default juno_3_menuset = set()

default try_to_pet = False
default find_password = False




# Carriage 2
image bg carriage_2 = "images/carriage_2.png"
define sleeping_woman = Character("Sleeping Woman")

define remy_message = Character("Remy [Message]")
define unknown_message = Character("Unknown [Message]")
define madge_message = Character("Aunt Madge [Message]")

default carriage_2_menuset = set()
default carriage_2_actions_taken = 0

default phone_pass = ""
default phone_no_response = 0


# Carriage 3
image bg carriage_3 = "images/carriage_3.png"
default carriage_3_menuset = set()
default carriage_3_actions_taken = 0

default visited_keyboard = False
default holds_lucky_object = False


default alana_angry = False
default alana_shocked = False
default alana_available_moods = ["shock", "denial"]
default alana_available_denial_moods = ["bargaining", "crow"]
default alana_available_denial_moods_b = ["ignore", "ambrose"]
default ambrose_angry = False

default ambrose_shock_dx_done = False

#Below ensures scaling musical thresholds based on how we tune the neutral and good endings
init offset = 1
python:

    store.carriage_3_music_trust_threshold_max = store.ending_threshold_good - 1
    
    store.carriage_3_music_trust_threshold_med = store.ending_threshold_neutral - 1 
    
    store.carriage_3_music_trust_threshold_low = 0



# Endings
# Placeholder variable