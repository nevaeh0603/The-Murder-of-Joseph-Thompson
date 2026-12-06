#The Murder of Joseph Thompson
image street = im.Scale("images/street.jpg", 1920, 1080)
image mansion = im.Scale("images/mansion.jpg", 1920, 1080)
image det = im.Scale("images/detective.jpg", 1920, 1080)

label opening:
    scene street
    n "Clarence Street, London"
    n "1882"
    pause 1.0

    n "The rain had not stopped for three hours."
    n "A wealthy buisnessman found dead in his study"
    n "JOSEPH THOMPSON."
    n "The police thinks it's SUICIDE"
    n "But something about the scene did not seem right."
    scene mansion

    n "One letter."
    n "One broken clock."
    n "FIVE SUSPECTS."
    pause 1.0

    n "And a murderer hiding among them."
    scene det
    a "My name is Arthur Shaw."
    a "And I intend to discover the truth."
    return