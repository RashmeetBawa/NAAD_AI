import streamlit as st

st.set_page_config(page_title="Your Identity", page_icon="👋")

# Initialize session state
if "user_name" not in st.session_state:
    st.session_state.user_name = ""

if "nickname" not in st.session_state:
    st.session_state.nickname = ""

st.title("👋 Let's Get to Know You")

st.markdown("""
I don't want to know everything about you.

I just want to know enough to be a good companion.
""")

st.divider()

# ----------------------------
# Name
# ----------------------------

name = st.text_input(
    "What should I call you?",
    value=st.session_state.user_name,
    placeholder="Example: Bipasha"
)

nickname = st.text_input(
    "Do you have a nickname? (Optional)",
    value=st.session_state.nickname,
    placeholder="Example: Bips"
)

st.divider()

st.subheader("One more thing...")

purpose = st.text_area(
    "Why are you here today?",
    placeholder="""
Example:

• I want someone to talk to.

• I feel lonely sometimes.

• I want a companion who understands me.

• I'm just curious.
"""
)

st.divider()

col1, col2 = st.columns(2)

with col2:

    if st.button("Continue ➜", use_container_width=True):

        st.session_state.user_name = name
        st.session_state.nickname = nickname
        st.session_state.purpose = purpose

        st.success("Saved!")

        st.info("👉 Open **3_Companion** from the sidebar.")