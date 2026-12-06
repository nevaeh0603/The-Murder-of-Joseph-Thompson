# SUSPECT INTERVIEWS
default interviewed = []
default interview_topics = []
label interview_room:
    while True:
        scene black
        n "The interview room is quiet."
        n "Five individuals remain under suspicion."
        menu:
            "George Morgan — The Butler" if "George" not in interviewed:
                call interview_george

            "Revisit George Morgan" if "George" in interviewed:
                call followup_george

            "Florence Ward — The Cook" if "Florence" not in interviewed:
                call interview_florence

            "Revisit Florence Ward" if "Florence" in interviewed:
                call followup_florence

            "Edward Thompson — The Son" if "Edward" not in interviewed:
                call interview_edward

            "Revisit Edward Thompson" if "Edward" in interviewed:
                call followup_edward

            "Charlie Thompson — The Brother" if "Charlie" not in interviewed:
                call interview_charlie

            "Revisit Charlie Thompson" if "Charlie" in interviewed:
                call followup_charlie

            "Margaret Thompson — The Wife" if "Margaret" not in interviewed:
                call interview_margaret

            "Revisit Margaret Thompson" if "Margaret" in interviewed:
                call followup_margaret

            "Review my deductions":
                call deduction_board

            "Leave the interview room":
                return


#  GEORGE MORGAN
label interview_george:
    scene black
    n "The elderly butler sits opposite Detective Shaw."
    n "His hands are folded neatly upon his lap."
    n "He appears tired, though not particularly surprised to be questioned."
    a "Good evening."
    g "Good evening, sir."
    a "State your name and your relation to the deceased."
    g "George Morgan, sir. I have served the Thompson family as their butler since 1847."
    a "Thirty-five years. Quite a considerable length of service."
    g "Indeed, sir. I have seen this household through many years."
    a "And yet your employment was terminated on the very day of Mr. Thompson's death."
    g "Aye, sir. An unfortunate business."
    a "What happened?"
    g "I broke an ornament belonging to my master. He was most displeased."
    a "What sort of ornament?"
    g "A gold antique, sir. Brought from India many years ago. A rather magnificent piece."
    a "And you simply broke it?"
    g "It was an accident, Detective."
    n "George looks briefly towards the floor."
    a "I see."
    pause 0.5
    a "Where were you between ten o'clock and midnight?"
    g "In my quarters, packing my belongings. Mrs. Ward assisted me for much of the evening."
    a "You were dismissed, yet you remained in the house?"
    g "I had nowhere else to go that evening, sir."
    a "Did you observe anything unusual?"
    g "As a matter of fact, I did."
    a "Go on."
    g "At approximately twenty minutes past eleven, whilst fetching a glass of water from the kitchen, I observed a figure ascending the staircase."
    a "Could you identify the person?"
    g "No, sir. The individual wore a rather large coat."
    a "Did you recognise the clothing?"
    g "Not precisely. At first, I believed it to be Mr. Charlie. However, the individual appeared considerably shorter."
    a "How tall would you estimate this person to have been?"
    g "Perhaps five feet four inches, sir."
    a "And you are certain of the time?"
    g "Quite certain, Detective. I had just finished arranging my belongings."
    a "Did you follow this individual?"
    g "No, sir. I had no reason to."
    a "Very well. That shall be all for now."
    g "Of course, Detective."
    n "George rises slowly and adjusts his waistcoat."
    $ interviewed.append("George")
    return

# GEORGE - FOLLOW-UP
label followup_george:
    g "Detective Shaw. Have you discovered anything?"
    menu:
        "Ask about the antique":
            a "I have been thinking about the antique you broke."
            g "A most unfortunate incident, sir."
            a "You seem rather reluctant to discuss it."
            g "I would prefer not to speak of the matter."
            a "Were you attempting to sell it?"
            g "No! Certainly not for myself."
            pause 0.5
            g "My wife is gravely ill, Detective. She is presently in hospital."
            a "And the antique?"
            g "I had hoped to obtain some money for her treatment."
            n "George looks ashamed."
            g "I never intended to destroy it. I panicked when I heard someone approaching."
            a "So you were stealing it?"
            g "I suppose there is no use denying it now."
            $ interview_topics.append("george_theft")
            n "George's dishonesty is established, but does it make him a murderer?"
        
        "Ask about the figure on the staircase":
            a "You mentioned seeing a figure ascending the staircase."
            g "Yes, Detective."
            a "Why did you not mention this to the police immediately?"
            g "I did not think it particularly important at the time."
            a "And the coat? Was it a man's coat?"
            g "I could not say with certainty."
            a "Could the figure have been a woman?"
            g "Perhaps, sir. The coat concealed much of the person's appearance."
            n "George seems uncomfortable with the question."
            $ interview_topics.append("george_figure")
        
        "Ask why Florence was helping him":
            a "Mrs. Ward assisted you with your packing?"
            g "She did, sir."
            a "For how long?"
            g "Several hours, I should think."
            a "Could she verify where you were for the entire evening?"
            g "I would not wish to speak on her behalf."
            a "An interesting answer."
            g "I merely mean that Mrs. Ward had her duties to attend to."
        "Return":
            return
    jump followup_george

# 2. FLORENCE WARD
label interview_florence:
    scene black
    n "Florence Ward enters the room."
    n "She repeatedly adjusts her apron and avoids looking directly at the detective."
    a "Good evening, Mrs. Ward."
    f "G-Good evening, sir."
    a "Please, take a seat."
    f "Thank you, Detective."
    a "State your name and your relation to Mr. Thompson."
    f "Florence Ward, sir. I have been the cook at Thompson House for several years."
    a "Tell me about yesterday."
    f "I prepared breakfast as usual, sir. Then I spent much of the day assisting Mr. Morgan with his packing."
    a "And the evening?"
    f "I prepared dinner, as I always do."
    a "Did you observe anything unusual?"
    f "I... I would rather not cause any trouble, sir."
    a "You are not in trouble, Mrs. Ward. I simply require the truth."
    pause 0.5
    f "A few days ago, I overheard Mr. Thompson speaking with his solicitor."
    a "What was the nature of the conversation?"
    f "He intended to alter his will."
    a "And?"
    f "He spoke of leaving a considerable portion of his estate to another person."
    a "Did you hear the person's name?"
    f "No, sir. Unfortunately, I did not."
    a "Did you inform anyone?"
    f "I... I told Mrs. Thompson."
    a "Why?"
    f "I thought she ought to know, sir. She seemed terribly distressed afterwards."
    a "Did she say anything?"
    f "No, Detective. She simply thanked me and asked me to leave."
    a "Did you notice anything unusual about Mr. Thompson that evening?"
    f "He seemed rather occupied with his work."
    a "Very well. Thank you for your cooperation."
    f "Y-You're welcome, sir."
    n "Florence leaves the room in a hurry."
    $ interviewed.append("Florence")
    return

# FLORENCE - FOLLOW-UP

label followup_florence:
    f "Detective... is there something else?"
    menu:
        "Ask about the will":
            a "You mentioned Mr. Thompson's intention to change his will."
            f "Yes, sir."
            a "Why did the matter concern you so greatly?"
            f "I suppose I have always believed that a man's family ought to be treated fairly."
            a "Even those who are not legally recognised as family?"
            f "..."
            f "I do not know what you mean, sir."
            n "Florence looks visibly uncomfortable."
            $ interview_topics.append("florence_will")
        
        "Ask about Emma" if "will_motive" in deductions:
            a "Mrs. Ward, I have reason to believe this matter concerns someone named Emma."
            f "Where... where did you hear that name?"
            a "That is not important at present."
            pause 0.5
            f "Emma was my younger sister."
            a "Was?"
            f "She died eighteen years ago, Detective. During childbirth."
            a "And the child?"
            f "A little girl. She survived."
            a "Joseph Thompson was the father?"
            f "Yes."
            n "Florence struggles to compose herself."
            f "He abandoned my sister when she needed him most. Yet he continued to provide for the child."
            a "And you feared he intended to leave her his entire estate?"
            f "I feared he would forget my sister all over again."
            $ interview_topics.append("florence_emma")
            n "A hidden family connection has finally come to light."

        "Ask about Margaret's reaction":
            a "You said Mrs. Thompson was distressed after hearing about the will."
            f "Very distressed, sir."
            a "Did she seem angry?"
            f "She was... upset. I would not wish to describe her feelings."
            a "Did she speak of her husband?"
            f "Only that he had brought enough misery upon the household."
            $ interview_topics.append("florence_margaret")

        "Ask about George":
            a "You spent much of the day with Mr. Morgan?"
            f "Yes, Detective."
            a "Was he truly packing throughout the day?"
            f "For most of it, yes."
            a "For most of it?"
            f "He occasionally went elsewhere, sir. I cannot say precisely where."
        "Return":
            return
    jump followup_florence


# 3. EDWARD THOMPSON
label interview_edward:
    scene black
    n "Edward Thompson enters with an expression of irritation."
    n "He appears to have slept very little."
    a "Good evening, Mr. Thompson."
    e "Detective."
    a "State your name and relation to the deceased."
    e "Edward Thompson. Joseph Thompson was my father."
    a "You seem troubled."
    e "My father is dead, sir. I should think anyone would be troubled."
    a "Where were you yesterday evening?"
    e "At the King's Arms Club. Cards, cigars and a few drinks with acquaintances."
    a "When did you return home?"
    e "Around eleven o'clock."
    a "Witnesses have confirmed that your fingerprints were found upon your father's study locker."
    e "I..."
    pause 0.5
    e "I searched it several days ago."
    a "Why?"
    e "I was in need of money."
    a "How much money?"
    e "That is hardly relevant."
    a "Your father was a wealthy man. Surely he could have assisted you."
    e "My father refused. He was a miser when it came to his own family."
    a "Were you in considerable debt?"
    e "Yes, Detective. I am."
    a "Did you argue about it?"
    e "More times than I care to remember."
    a "One final question. Are you left-handed or right-handed?"
    e "Left-handed, sir. The same as my father."
    a "Thank you, Mr. Thompson."
    e "Is that all?"
    a "For now"
    $ interviewed.append("Edward")
    return

# EDWARD - FOLLOW-UP
label followup_edward:
    e "Detective. Have you come to accuse me of something?"
    menu:
        "Ask about the locker" if "missing_key" in clues_found:
            a "The key to your father's locker is missing."
            e "I see."
            a "You searched the locker several days before the murder. Did you take anything?"
            e "N...No.."
            a "You hesitated."
            e "Because I know how this sounds."
            a "Then explain."
            e "I searched for money. I found none. I left."
            a "Did you possess a key?"
            e "My father kept one in his desk. I knew where it was."
            a "And where is it now?"
            e "I have no idea."
            $ interview_topics.append("edward_locker")

        "Ask about the threatener" if "muddy_footprints" in clues_found:
            a "Did you arrange for anyone to visit your father?"
            e "What?"
            a "Think carefully before answering."
            pause 0.5
            e "I hired a man."
            a "For what purpose?"
            e "To frighten him. Nothing more."
            a "You hired someone to threaten your own father?"
            e "He would not listen to reason!"
            a "What was this man's name?"
            e "I never asked. I met him through an acquaintance."
            a "Did you see him on the night of the murder?"
            e "No."
            a "Are you certain he did not enter the house?"
            e "I cannot be certain of anything, Detective!"
            n "Edward's composure begins to crumble and he starts to cry..."
            e "I wanted my father to change his will. I did not want him dead."
            $ interview_topics.append("edward_threatener")

        "Ask about the will":
            a "Were you aware your father intended to change his will?"
            e "I had heard rumours."
            a "And how did you feel about that?"
            e "I am his son. What do you expect?"
            a "That is not an answer."
            e "I believed I was entitled to something."
            $ interview_topics.append("edward_inheritance")

        "Ask about his father's left-handedness":
            a "You mentioned that your father was also left-handed."
            e "Yes."
            a "Did he always use his left hand?"
            e "For writing, certainly. Why does that matter?"
            a "I am merely establishing the facts."
        "Return":
            return
    jump followup_edward

# 4. CHARLIE THOMPSON
label interview_charlie:
    scene black
    n "Charlie Thompson enters the room."
    n "He appears impatient, though his eyes are noticeably tired."
    a "Good evening, Mr. Thompson."
    c "Good evening, Detective."
    a "State your name and relation to the deceased."
    c "Charles Thompson. Charlie, if you prefer. Joseph was my younger brother."
    a "I understand you and your brother argued recently."
    c "We argued often. That does not make me a murderer."
    a "What was the nature of this disagreement?"
    c "Family business. Nothing more."
    a "That seems rather vague."
    c "My brother and I had disagreements. Surely that is not uncommon."
    a "Where were you between ten o'clock and midnight?"
    c "At my gentlemen's club. Drinking whisky and discussing politics."
    a "Can anyone confirm this?"
    c "Several gentlemen, I should imagine."
    a "When did you return home?"
    c "Half past midnight."
    a "And what did you find?"
    c "My brother's body. Lying upon the floor of his study."
    a "What else?"
    c "Muddy footprints near the window."
    a "Did you touch anything?"
    c "I went to check whether he was breathing."
    a "And then?"
    c "I contacted the authorities immediately."
    pause 0.5
    a "Despite your disagreements, you seem rather affected."
    c "He was still my little brother, Detective."
    a "I understand."
    c "Do you?"
    pause 0.5
    a "Thank you for your time, Mr. Thompson."
    $ interviewed.append("Charlie")
    return


# CHARLIE - FOLLOW-UP
label followup_charlie:
    c "Another interrogation, Detective? Very well."
    menu:
        "Ask about the forged documents":
            a "I have reason to believe you and Joseph had a disagreement over certain documents."
            c "Who told you that?"
            a "Does it matter?"
            c "It was a family business matter."
            a "Did you forge your brother's signature?"
            pause 0.5
            c "I made an unfortunate decision."
            a "That is not a denial."
            c "I had debts of my own. I needed the money."
            a "And Joseph discovered what you had done?"
            c "Yes. He threatened to report me."
            a "Did you threaten him in return?"
            c "I said things in anger. Nothing more."
            $ interview_topics.append("charlie_forgery")

        "Ask about the footprints" if "muddy_footprints" in clues_found:
            a "You mentioned muddy footprints near the window."
            c "Yes."
            a "Did you examine them?"
            c "I hardly had time to conduct an investigation, Detective."
            a "Did they appear to lead into the room or out of it?"
            c "I could not tell."
            a "And you are certain they were not yours?"
            c "I had come in through the front door!"
            n "Charlie appears irritated by the suggestion."

        "Ask about the club":
            a "Which gentlemen were present at the club?"
            c "Several acquaintances."
            a "Names, Mr. Thompson."
            c "Mr. William Harrington, Mr. Robert Ellis and a few others."
            a "Would they confirm your presence?"
            c "They should."
            a "And did you leave at any point?"
            c "No."
            $ interview_topics.append("charlie_alibi")

        "Ask about his relationship with Joseph":
            a "You said you argued often."
            c "We were brothers. Brothers quarrel."
            a "Did you love him?"
            pause 0.5
            c "He was an insufferable man."
            c "But yes, Detective. I did."
        "Return":
            return
    jump followup_charlie


# 5. MARGARET THOMPSON
label interview_margaret:
    scene black
    n "Margaret Thompson enters the room."
    n "Her eyes are red, and she carries a handkerchief."
    a "Mrs. Thompson."
    m "Detective Shaw..."
    a "You have my condolences."
    m "Thank you."
    n "Margaret wipes her eyes."
    a "State your name and your relation to Mr. Thompson."
    m "Margaret Thompson. Joseph's wife."
    a "How long were you married?"
    m "Twenty-two years."
    a "I understand this must be difficult."
    m "You cannot imagine, Detective."
    a "Where were you between eleven o'clock and midnight?"
    m "In my bedroom. Reading."
    a "Can anyone verify this?"
    m "No. I was alone."
    a "When did you last see your husband?"
    m "Shortly before eleven. He was working in his study."
    a "Did he appear distressed?"
    m "No more than usual."
    a "Did you speak to him?"
    m "Only briefly."
    a "What did you discuss?"
    m "Nothing of importance."
    a "One final question. Are you left-handed or right-handed?"
    m "Right-handed."
    a "Thank you for your time, Mrs. Thompson."
    pause 0.5
    m "I hope you find whoever did this."
    a "I intend to."
    n "Margaret rises and leaves the room."
    n "For a moment, her expression changes."
    n "Then the sadness returns."
    $ interviewed.append("Margaret")
    return

# MARGARET - FOLLOW-UP
label followup_margaret:
    m "Detective Shaw. Have you discovered anything?"
    menu:
        "Ask about the bloody letter" if "bloody_letter" in clues_found:
            a "I have some questions about the letter discovered in your husband's study."
            m "The letter?"
            a "It resembles a suicide note."
            m "I... I know nothing about it, Detective."
            a "You seem rather surprised."
            m "My husband never spoke of taking his own life."
            a "Did he ever write letters of this nature?"
            m "Not to my knowledge."
            a "And yet you claim to know nothing about it."
            m "I have already told you everything I know."
            n "Margaret's fingers tighten around her handkerchief."
            $ interview_topics.append("margaret_letter")

        "Ask about the Broken clock" if "broken_clock" in clues_found:
            a "I would like to ask about the clock in your husband's study."
            m "The clock?"
            a "Were you familiar with it?"
            m "It has stood upon his mantel for years."
            a "Did anyone ever move it?"
            m "Not that I recall."
            a "Did you use it on the evening of his death?"
            pause 0.5
            m "Certainly not, Detective."
            n "Her answer comes rather quickly."
            $ interview_topics.append("margaret_clock")

        "Ask about the will" if "will_motive" in deductions:
            a "I understand your husband intended to alter his will."
            m "Who told you that?"
            a "That is not relevant."
            m "It was a private family matter."
            a "Were you aware of whom he intended to name as beneficiary?"
            m "I knew he had been considering certain arrangements."
            a "And how did you feel about them?"
            pause 0.5
            m "I was his wife, Detective."
            a "That does not answer my question."
            m "I had spent twenty-two years with that man."
            m "I think I had earned the right to be upset."
            $ interview_topics.append("margaret_will")

        "Ask about the argument":
            a "You mentioned that you spoke to your husband shortly before eleven."
            m "Yes."
            a "Did you argue?"
            m "We disagreed about certain matters."
            a "What matters?"
            m "It was a private conversation."
            a "Your husband is dead, Mrs. Thompson. I would advise you to be more forthcoming."
            pause 0.5
            m "He was a difficult man."
            m "That is all I wish to say."
            $ interview_topics.append("margaret_argument")

        "Ask about her reading":
            a "What book were you reading that evening?"
            m "A novel."
            a "Which novel?"
            m "I do not remember the title."
            a "You do not remember what you were reading?"
            m "Detective, my husband had just died. Forgive me if the details escape me."
            n "Her response is sharp, almost rehearsed."

        "Return":
            return
    jump followup_margaret