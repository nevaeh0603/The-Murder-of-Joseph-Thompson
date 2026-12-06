#4 clues
default clues_found=[]
init python:
    CLUE_INFO={
        "bloody_letter":{
            "title": "Bloody Letter",
            "description: ": "I can no longer bear the burden of my mistakes. Forgive me."
        },

        "broken_clock":{
            "title": "The Broken Clock",
            "description: ":"Time was stopped at 10:17 PM."
                            "Was it time of struggle?"
        },

        "muddy_footprints":{
            "title": "Muddy Footprints",
            "description: ":"Footprints appear near the study window."
                            " They seem to stop without matching trail outside."
        },

        "missing_key":{
            "title": "Missing Locker Key",
            "description: ":"The key to Joseph's study locker is missing."
        }
    }

    def discover_clue(clue_id):
        if clue_id not in store.clues_found:
            store.clues_found.append(clue_id)
            title= CLUE_INFO[clue_id]["title"]
            renpy.notify("Evidence discovered: "+title)