import streamlit as st
import os

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Happy Sweet 16 Samaira",
    page_icon="🎂",
    layout="wide"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>

.stApp{
    background-color:#ffd6e8;
    background-image:
        radial-gradient(circle, white 8px, transparent 8px);
    background-size:50px 50px;
}

h1{
    text-align:center;
    color:#ff1493;
}

.message{
    background:white;
    padding:25px;
    border-radius:20px;
    font-size:22px;
    text-align:center;
    box-shadow:0px 0px 20px pink;
    margin-top:20px;
}

.heart{
    position:fixed;
    bottom:-50px;
    left:50%;
    font-size:35px;
    animation:float 8s linear infinite;
}

@keyframes float{

0%{
transform:translateY(0);
opacity:0;
}

100%{
transform:translateY(-120vh);
opacity:1;
}

}

</style>

<div class="heart">💖</div>

""", unsafe_allow_html=True)

# -----------------------------
# Landing Page
# -----------------------------
if "opened" not in st.session_state:
    st.session_state.opened = False

if not st.session_state.opened:

    st.markdown(
        "<h1>🎀 A Special Surprise for Samaira 🎀</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<h3 style='text-align:center;'>Click below to open your birthday surprise ❤️</h3>",
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns([1,2,1])

    with col2:
        if st.button("💖 Open Your Surprise 💖"):
            st.session_state.opened = True
            st.rerun()

# -----------------------------
# Birthday Page
# -----------------------------
else:

    st.balloons()

    # Audio
    audio_path = "assets/birthday_song.mp3"

    if os.path.exists(audio_path):
        with open(audio_path, "rb") as f:
            st.audio(f.read(), format="audio/mp3")
    else:
        st.warning("Birthday song not found.")

    # Title
    st.markdown(
        "<h1>🎂 Happy Sweet 16 Samaira 💕</h1>",
        unsafe_allow_html=True
    )

    # Center Image
    col1, col2, col3 = st.columns([1,2,1])

    with col2:
        st.image(
            "assets/samaira.jpg",
            width=350
        )

    # Birthday Message
    st.markdown("""
<div class="message">

🌸 Happy 16th Birthday, Samaira! 🌸

Today is all about celebrating the amazing, kind,
beautiful and wonderful person you have become.

May your Sweet Sixteen bring endless happiness,
countless adventures, beautiful memories,
and dreams that come true.

Keep smiling.
Keep shining.
Keep believing in yourself.

No matter how much you grow,
you'll always be my little sister.

💕 I Love You So Much 💕

🎂 Happy Sweet 16! 🎂

</div>
""", unsafe_allow_html=True)

    st.success("🎉 Happy Birthday Samaira! 🎉")