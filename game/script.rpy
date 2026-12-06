# MAIN GAME SCRIPT
label start:
    # Chapter 1: Introduction
    call opening

    # Chapter 2: Crime scene
    call explore_study

    # Chapter 3: Suspect interviews
    call interview_room

    # Chapter 4: Review evidence
    call open_notebook

    # Chapter 5: Form theories
    call deduction_board

    n "Detective Shaw closes his notebook."
    n "There is still much to uncover."
    n "The investigation has only just begun."
    return
