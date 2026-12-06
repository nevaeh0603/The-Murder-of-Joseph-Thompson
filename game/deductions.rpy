# DETECTIVE'S DEDUCTION SYSTEM
default deductions = []
# DEDUCTION BOARD
label deduction_board:
    while True:
        scene black
        n "Detective Shaw sits at his desk."
        n "He reviews the evidence gathered so far."
        n "What conclusion shall he consider?"
        menu:
            # THEORY 1: STAGED SUICIDE
            "The suicide letter may have been staged." if (
                "bloody_letter" in clues_found
                and "false_suicide" not in deductions
            ):
                $ deductions.append("false_suicide")
                n "The letter appears suspicious."
                a "Why would a man leave an unsigned letter?"
                a "And why is only a portion of it stained with blood?"
                n "Perhaps the letter was intended to mislead the authorities."
                n "But who would benefit from making the death appear to be suicide?"
                $ renpy.notify("New deduction recorded.")

            # THEORY 2: INHERITANCE
            "The inheritance may have provided a motive." if (
                "Florence" in interviewed
                and "Margaret" in interviewed
                and "will_motive" not in deductions
            ):
                $ deductions.append("will_motive")
                n "Joseph intended to alter his will."
                n "Florence informed Margaret of this decision."
                a "An inheritance can make even the closest family members desperate."
                a "But who stood to lose the most?"
                n "The identity of the intended beneficiary remains unknown."
                $ renpy.notify("New deduction recorded.")

            # THEORY 3: THE UNKNOWN FIGURE
            "The unidentified figure may be connected to the footprints." if (
                "George" in interviewed
                and "muddy_footprints" in clues_found
                and "unknown_figure" not in deductions
            ):
                $ deductions.append("unknown_figure")
                n "George observed a short figure ascending the staircase."
                n "Charlie discovered muddy footprints near the window."
                a "Could these observations be connected?"
                a "Or is someone attempting to make me believe they are?"
                n "The identity of the figure remains uncertain."
                $ renpy.notify("New deduction recorded.")

            # THEORY 4: THE LOCKER

            "Someone may have wanted the locker contents concealed." if (
                "missing_key" in clues_found
                and "Edward" in interviewed
                and "locker_secret" not in deductions
            ):
                $ deductions.append("locker_secret")
                n "Edward admitted searching his father's locker."
                n "The key is now missing."
                a "There may be something inside that someone desperately wishes to hide."
                n "Edward's fingerprints establish that he accessed the locker."
                n "They do not establish that he killed his father."
                $ renpy.notify("New deduction recorded.")

            # THEORY 5: THE BROKEN CLOCK

            "The damaged broken clock deserves closer examination." if (
                "broken_clock" in clues_found
                and "clock_suspicion" not in deductions
            ):
                $ deductions.append("clock_suspicion")
                n "The clock appears to have sustained damage."
                a "Why would an ordinary household object be in such a condition?"
                a "Was it damaged accidentally, or was it involved in something far more sinister?"
                n "The clock's significance is not yet established."
                $ renpy.notify("New deduction recorded.")

            # THEORY 6: EDWARD'S SECRET
            "Edward may be concealing something about the evening." if (
                "edward_threatener" in interview_topics
                and "edward_secret" not in deductions
            ):
                $ deductions.append("edward_secret")
                n "Edward admitted hiring a man to threaten his father."
                a "He claims the intention was intimidation, not murder."
                a "But can his account be trusted?"
                n "The hired man's identity remains unknown."
                $ renpy.notify("New deduction recorded.")

            # REVIEW THEORIES
            "Review my existing deductions":
                call review_deductions
            # EXIT
            "Return to investigation":
                return

# REVIEW DEDUCTIONS
label review_deductions:
    scene black
    n "Detective Shaw reviews his written theories."
    if len(deductions) == 0:
        n "No deductions have been recorded."
        n "More investigation is required."
    else:
        if "false_suicide" in deductions:
            n "THEORY: The suicide letter may have been staged."

        if "will_motive" in deductions:
            n "THEORY: The inheritance may have provided a motive."

        if "unknown_figure" in deductions:
            n "THEORY: The unidentified figure may be connected to the footprints."

        if "locker_secret" in deductions:
            n "THEORY: Someone may have wanted the locker contents concealed."

        if "clock_suspicion" in deductions:
            n "THEORY: The damaged mantel clock may be significant."

        if "edward_secret" in deductions:
            n "THEORY: Edward may be concealing information about the hired man."
    return