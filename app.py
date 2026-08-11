import streamlit as st
import time

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="YOGAMIND",
    page_icon="🌿",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

.main {
    background-color: #f7faf7;
}

.block-container {
    max-width: 900px;
    padding-top: 2rem;
}

.hero {
    padding: 35px;
    border-radius: 25px;
    background: linear-gradient(135deg, #dff5e1, #eef8ee);
    text-align: center;
    margin-bottom: 30px;
}

.hero-title {
    font-size: 48px;
    font-weight: 800;
    color: #245c35;
}

.hero-subtitle {
    font-size: 20px;
    color: #496451;
}

.card {
    padding: 22px;
    border-radius: 18px;
    background-color: #ffffff;
    color: #245c35;
    border: 1px solid #dce8dd;
    margin: 10px 0px;
}

.card b {
    color: #245c35;
    font-size: 20px;
}

.card p {
    color: #496451;
}

.score {
    font-size: 50px;
    font-weight: 800;
    text-align: center;
    color: #2d7040;
}

.small-text {
    text-align: center;
    color: #617064;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------
if "history" not in st.session_state:
    st.session_state.history = []

if "analyzed" not in st.session_state:
    st.session_state.analyzed = False

if "score" not in st.session_state:
    st.session_state.score = 0


# ---------------- HEADER ----------------
st.markdown("""
<div class="hero">
    <div class="hero-title">🌿 YOGAMIND</div>
    <div class="hero-subtitle">
        Personalized Yoga & Mental Wellness Companion
    </div>
    <p>
        Understand your daily wellness state and receive an adaptive
        yoga, breathing and mindfulness routine.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------- CHECK-IN ----------------
st.header("🧘 Daily Wellness Check-in")

st.write(
    "Tell us how you feel today. Your responses help the system "
    "create a personalized wellness routine."
)

mood = st.selectbox(
    "😊 How are you feeling today?",
    ["Happy", "Calm", "Neutral", "Tired", "Stressed", "Low"]
)

stress = st.slider(
    "🧠 Current stress level",
    1, 10, 5
)

sleep = st.selectbox(
    "😴 How was your sleep?",
    [
        "Less than 5 hours",
        "5–7 hours",
        "7–9 hours",
        "More than 9 hours"
    ]
)

energy = st.selectbox(
    "⚡ Energy level",
    ["Low", "Medium", "High"]
)

focus = st.slider(
    "🎯 How focused do you feel?",
    1, 10, 5
)

st.write("")


# ---------------- ANALYSIS ----------------
if st.button(
    "🌿 ANALYZE MY WELLNESS",
    use_container_width=True
):

    score = 100

    # Stress contribution
    score -= stress * 4

    # Sleep contribution
    if sleep == "Less than 5 hours":
        score -= 15
    elif sleep == "5–7 hours":
        score -= 7

    # Energy contribution
    if energy == "Low":
        score -= 10
    elif energy == "Medium":
        score -= 5

    # Focus contribution
    score -= (10 - focus) * 2

    # Mood contribution
    if mood in ["Stressed", "Low"]:
        score -= 8
    elif mood == "Tired":
        score -= 5
    elif mood in ["Happy", "Calm"]:
        score += 5

    score = max(0, min(100, score))

    st.session_state.score = score
    st.session_state.history.append(score)
    st.session_state.analyzed = True


# ---------------- RESULTS ----------------
if st.session_state.analyzed:

    score = st.session_state.score

    st.divider()

    st.header("📊 Your Wellness Insight")

    st.markdown(
        f"""
        <div class="card">
            <div class="score">{score}/100</div>
            <div class="small-text">
                Daily Wellness Indicator
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Score interpretation
    if score >= 75:
        status = "Balanced 🌿"
        message = "Your current wellness indicators appear relatively balanced."
    elif score >= 50:
        status = "Needs Attention 🌱"
        message = "A short wellness routine may help you reset and recharge."
    else:
        status = "Recovery Focus 🌙"
        message = "Consider taking a calm break and focusing on relaxation."

    st.subheader(status)
    st.info(message)

    # ---------------- INDICATORS ----------------
    st.subheader("🔎 Wellness Indicators")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Stress", f"{stress}/10")

    with col2:
        st.metric("Focus", f"{focus}/10")

    with col3:
        st.metric("Energy", energy)


    # ---------------- PERSONALIZATION ----------------
    st.divider()

    st.header("🧠 Your Personalized Recommendation")

    # High stress
    if stress >= 7:

        routine_name = "Calm & De-Stress Routine"

        st.success(
            "Your routine prioritizes relaxation because your "
            "reported stress level is high."
        )

        activities = [
            ("🌬️ Nadi Shodhana", "3 minutes"),
            ("🧘 Balasana", "2 minutes"),
            ("🌬️ Slow Breathing", "3 minutes"),
            ("🧠 Mindful Relaxation", "2 minutes")
        ]

    # Low energy
    elif energy == "Low":

        routine_name = "Gentle Energy Boost"

        st.success(
            "Your routine focuses on gentle movement because "
            "your energy level is currently low."
        )

        activities = [
            ("🧘 Tadasana", "2 minutes"),
            ("🤸 Gentle Stretching", "3 minutes"),
            ("☀️ Surya Namaskar", "3 minutes"),
            ("🌬️ Deep Breathing", "2 minutes")
        ]

    # Poor sleep
    elif sleep == "Less than 5 hours":

        routine_name = "Sleep Recovery & Relaxation"

        st.success(
            "Your routine emphasizes relaxation because your "
            "reported sleep duration was low."
        )

        activities = [
            ("🧘 Sukhasana", "3 minutes"),
            ("🧘 Balasana", "3 minutes"),
            ("🌬️ Slow Breathing", "2 minutes"),
            ("🧠 Mindfulness", "2 minutes")
        ]

    # Low focus
    elif focus <= 4:

        routine_name = "Focus & Mindfulness Routine"

        st.success(
            "Your routine emphasizes breathing and mindfulness "
            "because your reported focus is low."
        )

        activities = [
            ("🧘 Sukhasana", "3 minutes"),
            ("🌬️ Nadi Shodhana", "3 minutes"),
            ("🧠 Mindfulness", "2 minutes"),
            ("🌿 Relaxation", "2 minutes")
        ]

    # Balanced
    else:

        routine_name = "Balanced Wellness Routine"

        st.success(
            "Your indicators are relatively balanced, so a "
            "general wellness routine is recommended."
        )

        activities = [
            ("🧘 Tadasana", "2 minutes"),
            ("🧘 Sukhasana", "3 minutes"),
            ("🌬️ Deep Breathing", "2 minutes"),
            ("🧠 Mindfulness", "3 minutes")
        ]
        st.markdown(
    f"""
    <div class="card">
        <b>🧠 Why this routine?</b>
        <p>
        YOGAMIND analyzed your mood, stress, sleep, energy and focus
        and selected this routine based on your current wellness pattern.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

    st.subheader(f"🌿 {routine_name}")

    for activity, duration in activities:

        st.markdown(
            f"""
            <div class="card">
                <b>{activity}</b>
                <br>
                ⏱️ {duration}
            </div>
            """,
            unsafe_allow_html=True
        )


    # ---------------- GUIDED SESSION ----------------
  # ---------------- GUIDED SESSION ----------------
st.divider()

st.header("⏱️ Guided Wellness Session")

st.write(
    "Try a 30-second guided breathing preview before "
    "starting the complete routine."
)
if st.button(
    "🌬️ START GUIDED BREATHING",
    use_container_width=True
):
    timer_placeholder = st.empty()

    for remaining in range(30, 0, -1):

        if remaining % 8 in [7, 6, 5, 4]:
            instruction = "🌬️ Breathe In"
        else:
            instruction = "🍃 Breathe Out"

        timer_placeholder.markdown(
            f"""
            <div class="card" style="text-align:center; padding:35px;">
                <h1 style="font-size:60px;">{remaining}</h1>
                <h2>{instruction}</h2>
                <p>Follow the rhythm and stay comfortable.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        time.sleep(1)

    timer_placeholder.success(
        "✨ Guided breathing session completed!"
    )



    # ---------------- PROGRESS ----------------
    st.divider()

    st.header("📈 Wellness Progress")

    if len(st.session_state.history) >= 1:

        st.write("Your wellness scores recorded during this session:")

        st.line_chart(
            st.session_state.history
        )

        st.metric(
            "Latest Wellness Score",
            f"{score}/100"
        )

    else:

        st.write(
            "Complete your first wellness check-in to start "
            "tracking your progress."
        )


# ---------------- FOOTER ----------------
st.divider()

st.caption(
    "🌿 YOGAMIND is a wellness-support prototype. "
    "It provides general yoga and mindfulness suggestions "
    "and does not diagnose or treat medical conditions."
)