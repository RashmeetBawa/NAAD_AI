import streamlit as st
import time

from brain.naad_brain import NAADBrain

#brain = NAADBrain()
#====================================================
# PAGE SETTINGS
#====================================================

if "brain" not in st.session_state:

    st.session_state.brain = NAADBrain()


brain = st.session_state.brain

st.set_page_config(

    page_title="NAAD",
    page_icon="🌸",
    layout="wide"

)


brain = NAADBrain()


#====================================================
# SIDEBAR
#====================================================


with st.sidebar:

    st.image(

        "assets/logo.png",
        width=250

    )

    st.title("NAAD")

    st.caption(

        "Emotionally Intelligent AI Companion"

    )

    st.write("---")

    st.success(

        "SYSTEM ONLINE"

    )



#====================================================
# TITLE
#====================================================


st.title(

    "🌸 NAAD"

)

st.caption(

    "Emotionally Intelligent Multimodal Companion"

)


st.write("---")



#====================================================
# START BUTTON
#====================================================


st.subheader(

    "Talk With NAAD"

)


# start = st.button(

#     "🌸 I'M HERE"

# )

user_message = st.text_input(

    "Tell NAAD how you are feeling..."

)


start = st.button(

    "Talk to NAAD"

)


#====================================================
# RUN BRAIN
#====================================================


if start:


    progress = st.empty()


    progress.info(

        "Listening....."

    )

    time.sleep(1)


    progress.info(

        "Analysing Voice....."

    )

    time.sleep(1)


    progress.info(

        "Observing Expressions....."

    )

    time.sleep(1)


    progress.info(

        "Understanding Emotions....."

    )

    time.sleep(1)


    progress.info(

        "Learning....."

    )

    time.sleep(1)


    progress.info(

        "Reasoning....."

    )

    time.sleep(1)


    progress.info(

        "Preparing Response....."

    )


    # results = brain.process(user_message)

    if user_message == "":

        st.warning(

            "Please tell NAAD something first."

        )

        st.stop()


    results = brain.process(

        user_message

    )


    progress.success(

        "NAAD is speaking....."

    )


    st.write("---")


#====================================================
# CURRENT HUMAN STATE
#====================================================


    conversation = results[
        "conversation_understanding"
    ]


    st.subheader(

        "Current Human State"

    )


    col1,col2,col3,col4 = st.columns(4)


    with col1:

        st.metric(

            "Emotion",

            conversation["emotion"]

        )


    with col2:

        st.metric(

            "Energy",

            conversation["energy"]

        )


    with col3:

        st.metric(

            "Need",

            conversation["need"]

        )


    with col4:

        st.metric(

            "Topic",

            conversation["topic"]

        )


    st.write("---")



#====================================================
# MULTI MODAL ANALYSIS
#====================================================


    voice = results["voice"]

    vision = results["vision"]


    st.subheader(

        "Live Multi Modal Analysis"

    )


    col1,col2 = st.columns(2)


    with col1:


        st.info(

f"""

### Voice Analysis

Energy : {voice["energy"]}

Average Volume : {voice["average_volume"]}

Silence Ratio : {voice["silence_ratio"]}

"""

        )


    with col2:


        observation = vision.get(

            "observation",
            {}

        )


        st.info(

f"""

### Vision Analysis

Eye Contact : {observation.get("eye_contact","Unknown")}

Fatigue : {observation.get("fatigue","Unknown")}

Smile : {observation.get("smile","Unknown")}

"""

        )


    st.write("---")


#====================================================
# UNDERSTANDING
#====================================================


    understanding = results[
        "understanding"
    ]


    st.subheader(

        "Human Understanding"

    )


    text = ""


    for item in understanding[

        "understanding"

    ]:


        text += f"- {item}\n"


    st.warning(

        text

    )


    st.write("---")



#====================================================
# REASONING
#====================================================


    reasoning = results[

        "reasoning"

    ]


    st.subheader(

        "Reasoning Engine"

    )


    reasoning_text = ""


    for item in reasoning[

        "reasoning"

    ]:


        reasoning_text += f"- {item}\n"



    st.info(

f"""

Priority : {reasoning["priority"]}


Conversation Style :

{reasoning["conversation_style"]}


Response Mode :

{reasoning["response_mode"]}

Reasoning :


{reasoning_text}


"""

    )


    st.write("---")



#====================================================
# RELATIONSHIP
#====================================================


    relationship = results[

        "relationship"

    ]


    st.subheader(

        "Relationship Model"

    )


    c1,c2,c3,c4 = st.columns(4)


    with c1:

        st.metric(

            "Trust",

            relationship["trust"]

        )


    with c2:

        st.metric(

            "Comfort",

            relationship["comfort"]

        )


    with c3:

        st.metric(

            "Familiarity",

            relationship["familiarity"]

        )


    with c4:

        st.metric(

            "Interactions",

            relationship["interaction_count"]

        )


    st.write("---")



#====================================================
# LEARNING
#====================================================


    learning = results[

        "learning"

    ]


    st.subheader(

        "Learning"

    )


    learnings = ""


    for item in learning[

        "new_learnings"

    ]:


        learnings += f"- {item}\n"



    st.success(

        learnings

    )


    st.write("---")



#====================================================
# MEMORY
#====================================================


    memory = results[

        "memory"

    ]


    st.subheader(

        "Memory"

    )


    c1,c2,c3 = st.columns(3)


    with c1:

        st.metric(

            "Recent Memories",

            memory["recent_memories"]

        )


    with c2:

        st.metric(

            "Long Term",

            memory["long_term_memories"]

        )


    with c3:

        st.metric(

            "Conversations",

            memory["conversation_count"]

        )


    st.write("---")



#====================================================
# RESPONSE
#====================================================


    response = results[

        "reply"

    ]


    st.subheader(

        "NAAD's Response"

    )


    # st.success(

    #     response

    # )

    st.success(

        results["reply"]

    )


    st.write("---")


#====================================================
# SYSTEM STATUS
#====================================================


    st.subheader(

        "Current Session"

    )


    st.success(

"""

Voice -------- ACTIVE


Vision ------- ACTIVE


Reasoning ---- ACTIVE


Learning ----- ACTIVE


Memory ------- ACTIVE


Relationship -- ACTIVE


NAAD --------- ACTIVE


"""

    )