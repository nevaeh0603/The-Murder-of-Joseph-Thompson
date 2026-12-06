#investigation room
image study = im.Scale("images/study.png", 1920, 1080)
label explore_study:
    scene study
    n "You enter Joseph Thompson's study."
    n "The room is quiet. Rain strikes the windows."
    n "Several objects catch your attention."
    while True:
        call screen study_screen
        if _return == "leave":
            return
        $ discover_clue(_return)

screen study_screen():
    modal True
    frame:
        xalign 0.5
        yalign 0.5
        padding (35, 30)

        vbox:
            spacing 20

            text "JOSEPH'S STUDY"

            textbutton "Inspect the bloody letter":
                action Return("bloody_letter")

            textbutton "Examine the broken clock":
                action Return("broken_clock")

            textbutton "Inspect the muddy footprints":
                action Return("muddy_footprints")

            textbutton "Search for the locker key":
                action Return("missing_key")

            textbutton "Leave the study":
                action Return("leave")