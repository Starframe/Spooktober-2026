## This file contains options that can be changed to customize your game.
##
## Lines beginning with two '#' marks are comments, and you shouldn't uncomment
## them. Lines beginning with a single '#' mark are commented-out code, and you
## may want to uncomment them when appropriate.


## Basics ######################################################################

## A human-readable name of the game. This is used to set the default window
## title, and shows up in the interface and error reports.
##
## The _() surrounding the string marks it as eligible for translation.

define config.name = _("Lost_Tracks")

## Storage and screenshots

init python:
    import os
    import renpy.exports as renpy
    # Ermittelt den Ordner, in dem die .exe des PC-Builds liegt
    pc_screenshot_dir = os.path.join(renpy.config.gamedir, "..", "Screenshots").replace("\\", "/")
    
    config.screenshot_pattern = pc_screenshot_dir + "/screenshot%04d.png"

    def web_screenshot_download():
        # Only execute this behavior if the game is running on the Web/HTML5 platform
        if renpy.emscripten:
            
            png_bytes = renpy.screenshot_to_bytes(None)
            
            if png_bytes:
                import base64
                # Encode to base64, so JavaScript can process it
                b64_data = base64.b64encode(png_bytes).decode('utf-8')
                
                # Use js for creating hidden download link and click it
                renpy.emscripten.run_script("""
                    var link = document.createElement('a');
                    link.download = 'screenshot.png';
                    link.href = 'data:image/png;base64,{}';
                    document.body.appendChild(link);
                    link.click();
                    document.body.removeChild(link);
                """.format(b64_data))
        else:
            # Fallback for desktop versions so they still take a standard screenshot
            ## Storage and screenshots    
            renpy.run(Screenshot())

    # Create a Ren'Py Action out of it so it can be assigned to buttons/keys
    DownloadScreenshot = Function(web_screenshot_download)

    # Overwrite the default "S" key behavior
    config.keymap['screenshot'] = [] # Clear default desktop screenshot
    # pass the function directly to the keymap
    config.underlay.append(renpy.Keymap(s=web_screenshot_download))
    
## Controls
define config.rollback_enabled = False
define config.allow_skipping = False
screen _accessibility():
    # Leaving this blank replaces the original menu with an empty, non-functional screen
    pass


## Determines if the title given above is shown on the main menu screen. Set
## this to False to hide the title.

define gui.show_name = True


## The version of the game.

define config.version = "2026.10.06.01"


## Text that is placed on the game's about screen. Place the text between the
## triple-quotes, and leave a blank line between paragraphs.

define gui.about = _p("""
{vspace=20}

{color=#36CDD4}Credits{/color}

{color=#36CDD4}Nathania Wong{/color} {vspace=5} {space=33} Production {vspace=5} {space=33} Narrative {vspace=5} {space=33} Programming Support

{color=#36CDD4}Anita Hackstuhl{/color} {vspace=5} {space=33} Programming {vspace=5} {space=33} Tech Art (Pipeline, VFX) {vspace=5} {space=33} UI/UX {vspace=5} {space=33} Graphic Design {vspace=5} {space=33} 3D Art

{color=#36CDD4}Clara{/color} {vspace=5} {space=33} Production {vspace=5} {space=33} Audio {vspace=5} {space=33} Narrative

{color=#36CDD4}Catmily23{/color} {vspace=5} {space=33} Game Design {vspace=5} {space=33} Narrative

{color=#36CDD4}Amy{/color} {vspace=5} {space=33} 2D Art {vspace=5} {space=33} Concept Art {vspace=5} {space=33} Logotype

{color=#36CDD4}Chameleighon{/color} {vspace=5} {space=33} 2D Art {vspace=5} {space=33} Concept Art

{color=#36CDD4}Jillana{/color} {vspace=5} {space=33} Audio

{vspace=20}
""") 


## A short name for the game used for executables and directories in the built
## distribution. This must be ASCII-only, and must not contain spaces, colons,
## or semicolons.

define build.name = "Lost_Tracks"

## Web config. Disables/Enables browser specific input window
## If False, Ren Py will use the custom input box defined by you, if true it will use browser functions to display an input window instead.
define config.web_input = False



## Sounds and music ############################################################

## These three variables control, among other things, which mixers are shown
## to the player by default. Setting one of these to False will hide the
## appropriate mixer.

define config.has_sound = True
define config.has_music = True
define config.has_voice = False
default preferences.force_mono = False
default preferences.high_contrast_text = False


## To allow the user to play a test sound on the sound or voice channel,
## uncomment a line below and use it to set a sample sound to play.

# define config.sample_sound = "sample-sound.ogg"
# define config.sample_voice = "sample-voice.ogg"


## Uncomment the following line to set an audio file that will be played while
## the player is at the main menu. This file will continue playing into the
## game, until it is stopped or another file is played.

#define config.main_menu_music = "audio/main_menu.ogg" #oved to save_file.py


## Transitions #################################################################
##
## These variables set transitions that are used when certain events occur.
## Each variable should be set to a transition, or None to indicate that no
## transition should be used.

define teleport = ImageDissolve("imagedissolve teleport.png", 0.5,1)
define slow_teleport_1 = ImageDissolve("imagedissolve teleport.png", 1,2)
define slow_teleport_2 = ImageDissolve("imagedissolve teleport.png", 2,3)


## Entering or exiting the game menu.

define config.enter_transition = pixellate
define config.exit_transition = pixellate


# A transition that is used when returning to the main menu from the game menu.
define config.game_main_transition = pixellate


## Between screens of the game menu.

define config.intra_transition = teleport


## A transition that is used after a game has been loaded.

define config.after_load_transition = None


## Used when entering the main menu after the game has ended.

define config.end_game_transition = pixellate

# Slow move transitions
init python:
    define.move_transitions("slow_move_1", 1.0)
    define.move_transitions("slow_move_2", 2.0)

define slow_enter_left = MoveTransition(3.0, enter=offscreenleft, enter_time_warp=_warper.easein)
define slow_exit_right = MoveTransition(3.0, leave=offscreenright, leave_time_warp=_warper.easeout)

define slow_dissolve = Dissolve(1.0)

# Fade and flash transitions
define fadehold = Fade(0.5, 1.0, 0.5)
define flash = Fade(0.1, 0.0, 0.5, color="#fff")
define blinking_light = MultipleTransition([False, flash, False, flash, False])

## A variable to set the transition used when the game starts does not exist.
## Instead, use a with statement after showing the initial scene.


## Window management ###########################################################
##
## This controls when the dialogue window is displayed. If "show", it is always
## displayed. If "hide", it is only displayed when dialogue is present. If
## "auto", the window is hidden before scene statements and shown again once
## dialogue is displayed.
##
## After the game has started, this can be changed with the "window show",
## "window hide", and "window auto" statements.

define config.window = "auto"


## Transitions used to show and hide the dialogue window

define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)

## Transitions to hide the splash screen
define config.end_splash_transition = pixellate

## Preference defaults #########################################################

## Controls the default text speed. The default, 0, is infinite, while any other
## number is the number of characters per second to type out.

default preferences.text_cps = 0


## The default auto-forward delay. Larger numbers lead to longer waits, with 0
## to 30 being the valid range.

default preferences.afm_time = 15


## Save directory ##############################################################
##
## Controls the platform-specific place Ren'Py will place the save files for
## this game. The save files will be placed in:
##
## Windows: %APPDATA\RenPy\<config.save_directory>
##
## Macintosh: $HOME/Library/RenPy/<config.save_directory>
##
## Linux: $HOME/.renpy/<config.save_directory>
##
## This generally should not be changed, and if it is, should always be a
## literal string, not an expression.

define config.save_directory = "LostTracks_1788733234"


## Icon ########################################################################
##
## The icon displayed on the taskbar or dock.

define config.window_icon = "gui/window_icon.png"


## Build configuration #########################################################
##
## This section controls how Ren'Py turns your project into distribution files.

init python:

    ## The following functions take file patterns. File patterns are case-
    ## insensitive, and matched against the path relative to the base directory,
    ## with and without a leading /. If multiple patterns match, the first is
    ## used.
    ##
    ## In a pattern:
    ##
    ## / is the directory separator.
    ##
    ## * matches all characters, except the directory separator.
    ##
    ## ** matches all characters, including the directory separator.
    ##
    ## For example, "*.txt" matches txt files in the base directory, "game/
    ## **.ogg" matches ogg files in the game directory or any of its
    ## subdirectories, and "**.psd" matches psd files anywhere in the project.

    ## Classify files as None to exclude them from the built distributions.

    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)

    ## To archive files, classify them as 'archive'.

    # build.classify('game/**.png', 'archive')
    # build.classify('game/**.jpg', 'archive')

    ## Files matching documentation patterns are duplicated in a mac app build,
    ## so they appear in both the app and the zip file.

    build.documentation('*.html')
    build.documentation('*.txt')


## A Google Play license key is required to perform in-app purchases. It can be
## found in the Google Play developer console, under "Monetize" > "Monetization
## Setup" > "Licensing".

# define build.google_play_key = "..."


## The username and project name associated with an itch.io project, separated
## by a slash.

# define build.itch_project = "renpytom/test-project"
