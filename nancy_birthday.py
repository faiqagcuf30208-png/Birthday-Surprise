
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Nancy Birthday Surprise 🎀",
    page_icon="🎀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- SESSION ----------------

if "page" not in st.session_state:
    st.session_state.page = 0

if "wish" not in st.session_state:
    st.session_state.wish = False

# ---------------- BACKGROUND ----------------

background = (
    "https://images.unsplash.com/photo-1490750967868-88aa4486c946"
    "?auto=format&fit=crop&w=1800&q=85"
)

# ---------------- CSS ----------------

st.markdown(f"""
<style>

@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Noto+Nastaliq+Urdu:wght@400;600&display=swap');

* {{
    box-sizing: border-box;
}}

html, body {{
    margin: 0;
    padding: 0;
}}

.stApp {{
    background:
    linear-gradient(rgba(255,239,248,.86),rgba(255,224,239,.90)),
    url("{background}") center center / cover fixed;
}}

[data-testid="stHeader"] {{
    background: transparent;
}}

[data-testid="stSidebar"] {{
    display: none;
}}

.block-container {{
    max-width: 760px;
    padding: 20px 16px 35px 16px;
}}

/* CARDS */

.hero, .card {{
    background: rgba(255,255,255,.97);
    border: 2px solid #e9a5c7;
    border-radius: 25px;
    padding: 28px 22px;
    text-align: center;
    margin-bottom: 20px;
    box-shadow: 0 8px 25px #c76d9b30;
}}

/* HEADINGS */

h1, h2, h3 {{
    color: #851447 !important;
    -webkit-text-fill-color: #851447 !important;
    font-family: 'Playfair Display', serif;
    font-weight: 800 !important;
}}

.title {{
    font-family: 'Playfair Display', serif;
    font-size: 58px;
    color: #851447 !important;
    -webkit-text-fill-color: #851447 !important;
    font-weight: bold;
    line-height: 1.15;
    margin: 15px 0;
}}

/* ENGLISH MESSAGES - DARK WINE */

.subtitle,
p.subtitle,
.card p,
.hero p {{
    color: #581735 !important;
    -webkit-text-fill-color: #581735 !important;
    font-size: 17px !important;
    font-weight: 800 !important;
    line-height: 1.9 !important;
    opacity: 1 !important;
    text-shadow: none !important;
}}

/* URDU POETRY - DEEP PLUM */

.urdu {{
    direction: rtl;
    font-family: 'Noto Nastaliq Urdu', serif;
    text-align: center;
    font-size: 23px;
    line-height: 2.4;
    color: #68143F !important;
    -webkit-text-fill-color: #68143F !important;
    font-weight: 700 !important;
    padding: 15px 5px;
    opacity: 1 !important;
}}

/* RIBBON */

.ribbon {{
    display: inline-block;
    background: #f9d5e7;
    padding: 9px 18px;
    border-radius: 30px;
    color: #72123F !important;
    -webkit-text-fill-color: #72123F !important;
    font-weight: bold;
    font-size: 13px;
}}

.decoration {{
    font-size: 28px;
    margin: 12px;
}}

/* BUTTONS */

div.stButton > button {{
    width: 100%;
    min-height: 48px;
    border: none;
    border-radius: 30px;
    color: white !important;
    font-weight: bold;
    font-size: 15px;
    background: linear-gradient(90deg,#d95798,#a52c68);
    box-shadow: 0 5px 15px #c76d9b40;
}}

div.stButton > button:hover {{
    color: white !important;
    border: none;
    background: linear-gradient(90deg,#c94385,#861d54);
}}

/* CAKE */

.cake-area {{
    background: linear-gradient(140deg,#ffe1f0,#fff4d7,#e9dcff);
    padding: 35px 10px;
    border-radius: 24px;
    margin: 20px 0;
    overflow: hidden;
}}

.candles {{
    display: flex;
    justify-content: center;
    gap: 22px;
}}

.candle {{
    height: 48px;
    width: 13px;
    border-radius: 5px;
    background: repeating-linear-gradient(
        45deg,white 0 7px,#ee87b6 7px 14px
    );
    position: relative;
}}

.candle:nth-child(2) {{
    background: repeating-linear-gradient(
        45deg,white 0 7px,#8acfe1 7px 14px
    );
}}

.candle:nth-child(3) {{
    background: repeating-linear-gradient(
        45deg,white 0 7px,#f6c45f 7px 14px
    );
}}

.candle:nth-child(4) {{
    background: repeating-linear-gradient(
        45deg,white 0 7px,#b99be9 7px 14px
    );
}}

.flame {{
    position: absolute;
    top: -21px;
    left: 0;
    height: 19px;
    width: 13px;
    border-radius: 50%;
    background: orange;
    box-shadow: 0 0 13px orange;
    animation: flame 0.6s infinite alternate;
}}

@keyframes flame {{
    from {{transform: scale(.8) rotate(-8deg);}}
    to {{transform: scale(1.1) rotate(8deg);}}
}}

.cake-top {{
    width: 220px;
    height: 45px;
    margin: 0 auto -15px;
    background: #fff1f8;
    border: 5px solid #f3a4c9;
    border-radius: 50%;
    position: relative;
    z-index: 2;
}}

.cake-middle {{
    width: 240px;
    height: 65px;
    margin: auto;
    border-radius: 15px;
    border: 5px solid white;
    background: linear-gradient(
        90deg,#fa85b6,#ffd36b,#88d6cb,#bba1f0
    );
}}

.cake-bottom {{
    width: 275px;
    height: 55px;
    margin: auto;
    border: 5px solid white;
    border-radius: 15px 15px 28px 28px;
    background: linear-gradient(
        90deg,#ffb0d1,#f9d88e,#a9dce8,#d1b5f1
    );
}}

/* FOOTER */

.small {{
    color: #68143F !important;
    -webkit-text-fill-color: #68143F !important;
    text-align: center;
    font-size: 13px;
    font-weight: 700;
}}

/* MOBILE RESPONSIVE */

@media (max-width: 600px) {{

    .block-container {{
        padding: 10px 10px 25px 10px !important;
        max-width: 100% !important;
    }}

    .hero, .card {{
        padding: 19px 13px !important;
        border-radius: 20px !important;
        margin-bottom: 13px !important;
    }}

    .title {{
        font-size: clamp(34px, 10vw, 43px) !important;
        color: #851447 !important;
        -webkit-text-fill-color: #851447 !important;
    }}

    h1 {{
        font-size: 27px !important;
        color: #851447 !important;
        -webkit-text-fill-color: #851447 !important;
    }}

    h2 {{
        font-size: 23px !important;
        color: #851447 !important;
        -webkit-text-fill-color: #851447 !important;
    }}

    /* MOBILE ENGLISH TEXT */

    .subtitle,
    p.subtitle,
    .card p,
    .hero p {{
        color: #581735 !important;
        -webkit-text-fill-color: #581735 !important;
        font-size: 16px !important;
        font-weight: 800 !important;
        line-height: 2 !important;
        opacity: 1 !important;
    }}

    /* MOBILE URDU TEXT */

    .urdu {{
        color: #68143F !important;
        -webkit-text-fill-color: #68143F !important;
        font-size: 20px !important;
        font-weight: 700 !important;
        line-height: 2.5 !important;
        padding: 10px 2px !important;
    }}

    .cake-area {{
        padding: 28px 4px !important;
    }}

    .cake-middle {{
        width: 205px !important;
        height: 57px !important;
    }}

    .cake-bottom {{
        width: 235px !important;
        height: 48px !important;
    }}

    .cake-top {{
        width: 190px !important;
    }}

    .candles {{
        gap: 17px !important;
    }}

    div.stButton > button {{
        min-height: 46px !important;
        font-size: 13px !important;
    }}

}}

</style>
""", unsafe_allow_html=True)


# ---------------- PAGE 1 ----------------

if st.session_state.page == 0:

    st.markdown("""
    <div class="hero">

    <div class="decoration">🦋 ✨ 🌸 ✨ 🦋</div>

    <div class="ribbon">
    2 DECEMBER · PINK PRINCESS DAY
    </div>

    <div class="title">
    Happy Birthday<br>Nancy!
    </div>

    <p class="subtitle">
    Today is your special day! 💗<br>
    A beautiful day for the most adorable girl.<br>
    May your life always shine with happiness.
    </p>

    <div class="decoration">
    🎀 🌷 🎂 🌷 🎀
    </div>

    <div class="urdu">
    تمہاری زندگی خوشیوں سے سجی رہے،<br>
    تمہاری ہر صبح خوبصورت اور ہر شام حسین رہے۔
    </div>

    </div>
    """, unsafe_allow_html=True)

    if st.button("Open Your Special Surprise 💌"):
        st.session_state.page = 1
        st.rerun()


# ---------------- PAGE 2 ----------------

elif st.session_state.page == 1:

    st.markdown("""
    <div class="card">

    <h1>Dear Nancy 💗</h1>

    <p class="subtitle">

    Happy Birthday to my sweetest bestie! 🥹

    <br><br>

    Some people enter our lives and make everything
    more beautiful. You are one of those special people.

    <br><br>

    Thank you for your friendship, your beautiful smile,
    your laughter and all those little moments that
    become unforgettable memories.

    <br><br>

    I pray that your life is always filled with happiness,
    love, success and countless beautiful surprises.

    <br><br>

    Never stop smiling and never forget how special you are.
    You deserve all the happiness in this world!

    </p>

    <h2>Love you, Nancy! 🎀</h2>

    </div>

    <div class="card">

    <h2>🌸 دوستی کے نام 🌸</h2>

    <div class="urdu">

    کچھ دوست دل کے بہت قریب ہوتے ہیں،<br>
    کچھ رشتے قسمت کی خوبصورت تحریر ہوتے ہیں۔<br>
    دور رہ کر بھی جو دل میں رہتے ہیں،<br>
    وہ دوست زندگی کا حسین تحفہ ہوتے ہیں۔<br><br>

    تیری ہنسی ہمیشہ سلامت رہے،<br>
    تیری زندگی خوشیوں سے آباد رہے۔<br>
    ہر خواب تیرا حقیقت بن جائے،<br>
    اور ہر دن تیرے لیے خاص بن جائے۔ 💗

    </div>

    </div>
    """, unsafe_allow_html=True)

    if st.button("Next Surprise: Birthday Cake 🎂"):
        st.session_state.page = 2
        st.rerun()


# ---------------- PAGE 3 ----------------

elif st.session_state.page == 2:

    st.markdown("""
    <div class="hero">

    <h1>Make A Wish Nancy! 🎂</h1>

    <p class="subtitle">
    A colourful birthday cake made specially for you!
    </p>

    <div class="cake-area">

    <div class="decoration">✨ 🌸 💗 🌸 ✨</div>

    <div class="candles">

    <div class="candle"><div class="flame"></div></div>
    <div class="candle"><div class="flame"></div></div>
    <div class="candle"><div class="flame"></div></div>
    <div class="candle"><div class="flame"></div></div>

    </div>

    <div class="cake-top"></div>
    <div class="cake-middle"></div>
    <div class="cake-bottom"></div>

    <div class="decoration">🍓 🍬 🌈 🍒</div>

    <h2>Happy Birthday Nancy!</h2>

    </div>

    <div class="urdu">
    اللہ تمہیں ہمیشہ خوش رکھے،<br>
    تمہاری زندگی محبت سے بھر دے،<br>
    اور تمہاری ہر دعا قبول ہو۔ آمین 💗
    </div>

    </div>
    """, unsafe_allow_html=True)

    if st.button("I Made My Wish! ✨"):
        st.session_state.wish = True
        st.balloons()

    if st.session_state.wish:
        st.success("Your beautiful wish is on its way, Nancy! 💗")

    if st.button("See Your Final Surprise 💝"):
        st.session_state.page = 3
        st.rerun()


# ---------------- PAGE 4 ----------------

elif st.session_state.page == 3:

    st.markdown("""
    <div class="hero">

    <div class="decoration">✨ 🦋 ✨</div>

    <div class="title">
    Stay Magical,<br>Nancy! 💗
    </div>

    <p class="subtitle">

    May your smile never fade.<br>
    May your dreams become reality.<br>
    May your heart always find happiness.

    <br><br>

    Thank you for being my bestest girl.
    Here's to more friendship, laughter,
    memories and beautiful moments together!

    </p>

    <div class="urdu">

    ہماری دوستی ہمیشہ یونہی مسکراتی رہے،<br>
    زندگی کے ہر موڑ پر خوشیاں ساتھ نبھاتی رہیں۔<br>
    تم ہمیشہ خوش رہو، یہی میری دعا ہے،<br>
    کیونکہ تم جیسی دوست بہت خاص ہوتی ہے۔ 💕

    </div>

    <div class="decoration">
    🌷 💗 🦋 🎀 🎉
    </div>

    <h1>Happy Birthday Nancy!</h1>

    <div class="ribbon">
    2 DECEMBER 🎀
    </div>

    <p class="subtitle">
    With lots of love and friendship! ♡
    </p>

    </div>
    """, unsafe_allow_html=True)

    if st.button("Read Friendship Poetry Again 💌"):
        st.session_state.page = 1
        st.rerun()


# ---------------- FOOTER ----------------

st.markdown("""
<p class="small">
♡ A little pink world made especially for Nancy ♡
</p>
""", unsafe_allow_html=True)
