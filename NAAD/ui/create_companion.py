import streamlit as st

from engines.companion_understanding_engine import CompanionUnderstandingEngine

st.set_page_config(
    page_title="Create Companion",
    page_icon="💙",
    layout="wide"
)

st.title("💙 Create Your Companion")

st.write("""
Describe the companion you've always wished you had.

There are no right or wrong answers.

Just describe them naturally.
""")

st.divider()

name = st.text_input(
    "Companion Name",
    placeholder="Example: Alex"
)

relationship = st.text_input(
    "Relationship",
    placeholder="Brother, Sister, Friend, Mentor, Parent, Favourite Anime Character..."
)

st.subheader("🎤 Describe Your Companion")

description = st.text_area(
    "Describe your ideal companion",
    height=250,
    placeholder="""
Example:

I want someone like an elder brother.

He should be funny most of the time.

When I'm stressed he should become calm.

He shouldn't judge me.

He should motivate me without forcing me.

He should remember important things about me.

He should know when I simply need someone to listen.
"""
)

if st.button("💙 Create Companion", use_container_width=True):

    engine = CompanionUnderstandingEngine()

    companion = engine.analyse(
        relationship,
        description
    )

    st.success("Your companion has been created successfully!")

    st.divider()

    st.header(f"Meet {name}")

    st.write(f"**Relationship:** {relationship}")

    if companion["traits"]:

        st.subheader("🌟 Personality")

        st.write(", ".join(companion["traits"]))

    if companion["communication_style"]:

        st.subheader("🗣 Communication Style")

        st.write(companion["communication_style"])

    if companion["expectations"]:

        st.subheader("💙 What They'll Do")

        for item in companion["expectations"]:

            st.write(f"✅ {item}")

    st.success(
        "This companion has been saved and will be used in future conversations."
    )