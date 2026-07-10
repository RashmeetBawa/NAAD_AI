import streamlit as st

st.set_page_config(page_title="Companion Discovery", page_icon="🤝")

# -----------------------------
# Session State
# -----------------------------

defaults = {
    "inspiration": "",
    "why_special": "",
    "combine_people": "",
    "ideal_moment": "",
    "never_do": "",
    "superpower": "",
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# -----------------------------
# Page
# -----------------------------

st.title("🤝 Companion Discovery")

st.markdown("""
Let's not build an AI.

Let's build someone you would genuinely enjoy having beside you.

There are no right or wrong answers.
""")

st.divider()

# -------------------------------------------------

inspiration = st.text_input(

    "1️⃣ Tell me about someone you admire, trust, or simply feel comfortable with.",

    value=st.session_state.inspiration,

    placeholder="Example: Kakashi, My Grandmother, Doraemon, My Future Self..."

)

why_special = st.text_area(

    "2️⃣ What makes this person (or character) special to you?",

    value=st.session_state.why_special,

    placeholder="Don't describe who they are. Tell me how they make you feel."

)

combine_people = st.text_area(

    "3️⃣ If you could combine multiple people into one perfect companion, who would they be?",

    value=st.session_state.combine_people,

    placeholder="""Example:

• Kakashi's wisdom

• Doraemon's kindness

• My grandfather's patience

• Iron Man's humour"""

)

ideal_moment = st.text_area(

    "4️⃣ Imagine you've had the worst day of your life.\nWhat would you want your companion to do first?",

    value=st.session_state.ideal_moment,

    placeholder="Listen? Hug you? Make you laugh? Sit quietly? Give advice?"

)

superpower = st.text_area(

    "5️⃣ If your companion could have ONE superpower, what would it be?",

    value=st.session_state.superpower,

    placeholder="Example: Always notice when I'm not okay."

)

never_do = st.text_area(

    "6️⃣ What's one thing your companion should NEVER do?",

    value=st.session_state.never_do,

    placeholder="Judge me. Interrupt me. Force advice. Break my trust..."

)

st.divider()

if st.button("Continue ➜", use_container_width=True):

    st.session_state.inspiration = inspiration
    st.session_state.why_special = why_special
    st.session_state.combine_people = combine_people
    st.session_state.ideal_moment = ideal_moment
    st.session_state.superpower = superpower
    st.session_state.never_do = never_do

    st.success("Your companion is beginning to take shape.")

    st.info("👉 Open **4_Build** from the sidebar.")