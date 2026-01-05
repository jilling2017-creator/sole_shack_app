import streamlit as st

# --- Basic page setup ---
st.set_page_config(
    page_title="The Sole Shack",
    page_icon="🏋️‍♂️",
    layout="centered"
)

# --- Header / Hero section ---
st.title("The Sole Shack")
st.subheader("Midlife transformation • Strength • Confidence • Calm")

st.write(
    "Welcome to **The Sole Shack**, a space for rebuilding strength, "
    "confidence, and connection to your body through movement, breath, "
    "and holistic coaching."
)

st.markdown("---")

# --- Navigation (very simple) ---
page = st.sidebar.radio(
    "Navigate",
    ["Home", "Personal Training", "Classes", "Check-in"]
)

# --- Home page ---
if page == "Home":
    st.header("Start where you are")
    st.write(
        "Whether you're a complete beginner, starting again after a long break, "
        "or wanting to feel stronger and more grounded, you're in the right place."
    )

    st.markdown("### What The Sole Shack offers:")
    st.markdown("- Personal training (Leeds, in-person)  \n"
                "- Box & Burn style sessions  \n"
                "- Power & Flow inspired strength & mobility  \n"
                "- Holistic coaching: breath, mindset, and everyday rituals")

# --- Personal Training page ---
elif page == "Personal Training":
    st.header("Personal Training – Leeds")
    st.write("**£25/hr | Level 3 Qualified | Beginners & Under‑18s Welcome**")

    st.write(
        "Looking to get fitter, stronger, or more confident? "
        "I offer friendly, supportive 1‑to‑1 coaching tailored to your goals — "
        "whether you’re brand new to fitness or starting again."
    )

    st.markdown("**What you get:**")
    st.markdown("- Personalised, goal‑driven workouts  \n"
                "- Weight‑loss & strength support  \n"
                "- Safe, age‑appropriate training for under‑18s  \n"
                "- Warm, encouraging, judgment‑free coaching")

    st.markdown("**Location & price:**  \n"
                "📍 Leeds  \n"
                "💷 £25 per hour")

    st.markdown("---")
    st.subheader("Register your interest")

    name = st.text_input("Name")
    email = st.text_input("Email")
    goal = st.text_area("What would you most like to work on?")

    if st.button("Send enquiry"):
        if name and email and goal:
            st.success(
                "Thanks, {0}! Your interest has been recorded. "
                "James will get back to you soon.".format(name)
            )
            # Later: save this to a database or send an email
        else:
            st.warning("Please fill in your name, email, and goal.")

# --- Classes page (placeholder for now) ---
elif page == "Classes":
    st.header("Classes")
    st.write(
        "Coming soon: Box & Burn, Power & Flow, and more Sole Shack sessions."
    )
    st.info("This section will evolve as you define your class timetable and pricing.")

# --- Check-in page (simple client reflection) ---
elif page == "Check-in":
    st.header("Sole Shack Weekly Check-in")

    mood = st.selectbox(
        "How are you feeling in yourself this week?",
        ["Low", "Okay", "Good", "Strong", "On fire"]
    )

    energy = st.slider("Energy levels", min_value=1, max_value=10, value=5)
    body = st.text_area("What is your body telling you today?")
    win = st.text_input("What's one small win from this week?")
    focus = st.text_input("What would you like to focus on next week?")

    if st.button("Save check-in"):
        if body and win and focus:
            st.success("Check-in saved (locally for now). Great work staying present.")
            # Later: save to a file or database
        else:
            st.warning("Try to fill in all the fields so you get the most from this check-in.")