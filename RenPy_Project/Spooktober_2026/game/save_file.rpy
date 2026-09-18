# Universal
define remy = Character("Remy")
define crow = Character("Crow")

define madge = Character("Aunt Madge")
define ambrose = Character("Ambrose")
define alana = Character("Alana")

default madge_trust = 0
default twins_trust = 0


# Intro
default crow_intro_1_menuset = set()
default crow_intro_2_menuset = set()

default intro_memory_question = 0


# Carriage 1
# Placeholder variable


# Carriage 2
define sleeping_woman = Character("Sleeping Woman")

define remy_message = Character("Remy [Message]")
define unknown_message = Character("Unknown [Message]")
define madge_message = Character("Aunt Madge [Message]")

default carriage_2_menuset = set()
default carriage_2_actions_taken = 0

default phone_pass = ""
default phone_no_response = 0

default remembers_madge = False # Move to Universal if used in Endings


# Carriage 3
default carriage_3_menuset = set()
default carriage_3_actions_taken = 0

default remembers_ambrose = False
default remembers_alana = False
default remembers_music_past = False # Move to Universal if used in Endings
default remembers_ambrose = False # Move to Universal if used in Endings
default remembers_alana = False # Move to Universal if used in Endings

default visited_keyboard = False
default visited_couch = False

default holds_lucky_object = False

default alana_angry = False
default alana_shocked = False
default alana_available_moods_a = ["shock", "denial"]
default alana_available_denial_moods = ["bargaining", "crow"]
default alana_available_denial_moods_b = ["ignore", "ambrose"]
default ambrose_angry = False

default ambrose_shock_dx_done = False


# Endings
# Placeholder variable