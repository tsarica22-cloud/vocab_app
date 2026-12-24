import random
import sqlite3
import streamlit as st

# ======================
# SAYFA AYARLARI & CSS
# ======================
st.set_page_config(
    page_title="MyLexiBox — 8. Sınıf Kelime Atölyesi",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        .stApp {
            background: #0f172a;
            color: #f8fafc;
        }
        @keyframes pulseGlow {
            0% { box-shadow: 0 0 0 0 rgba(34, 211, 238, 0.55); }
            70% { box-shadow: 0 0 0 10px rgba(34, 211, 238, 0); }
            100% { box-shadow: 0 0 0 0 rgba(34, 211, 238, 0); }
        }
        @keyframes floatIcon {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-4px); }
        }
        .mlx-header {
            background: linear-gradient(90deg, #5b21b6 0%, #7c3aed 55%, #4f46e5 100%);
            padding: 16px 24px;
            border-radius: 18px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 12px;
            margin-bottom: 16px;
            box-shadow: 0 10px 25px rgba(124, 58, 237, 0.35);
        }
        .mlx-brand {
            font-size: 1.9rem;
            font-weight: 900;
            color: #ffffff;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .mlx-icon {
            display: inline-block;
            animation: floatIcon 2.4s ease-in-out infinite;
        }
        .mlx-badges {
            display: flex;
            gap: 10px;
            align-items: center;
        }
        .mlx-user {
            background: rgba(255, 255, 255, 0.16);
            border: 1px solid rgba(255, 255, 255, 0.3);
            padding: 8px 16px;
            border-radius: 999px;
            color: #ffffff;
            font-weight: 700;
        }
        .mlx-score {
            background: linear-gradient(135deg, #06b6d4, #22d3ee);
            color: #082f49;
            padding: 8px 16px;
            border-radius: 999px;
            font-weight: 800;
            animation: pulseGlow 2.5s infinite;
        }
        .mlx-row {
            background: #1e293b;
            border: 1px solid #334155;
            border-left: 4px solid #22d3ee;
            padding: 12px 16px;
            border-radius: 12px;
            margin-bottom: 10px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            transition: all 0.2s ease;
        }
        .mlx-row:hover {
            transform: translateX(4px);
            border-color: #38bdf8;
            background: #243247;
        }
        .mlx-en {
            color: #22d3ee;
            font-weight: 800;
            font-size: 1.05rem;
        }
        .mlx-tr {
            color: #e2e8f0;
            font-weight: 500;
            text-align: right;
        }
        .mlx-card-front {
            background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
            color: #ffffff;
            padding: 56px 24px;
            border-radius: 24px;
            text-align: center;
            border: 2px solid #a78bfa;
            box-shadow: 0 18px 35px rgba(124, 58, 237, 0.35);
            margin: 16px 0 22px 0;
        }
        .mlx-card-back {
            background: linear-gradient(135deg, #0d9488 0%, #06b6d4 100%);
            color: #ffffff;
            padding: 56px 24px;
            border-radius: 24px;
            text-align: center;
            border: 2px solid #67e8f9;
            box-shadow: 0 18px 35px rgba(6, 182, 212, 0.35);
            margin: 16px 0 22px 0;
        }
        .mlx-word {
            font-size: 2.5rem;
            font-weight: 900;
            margin-bottom: 10px;
        }
        .mlx-sub {
            font-size: 1.08rem;
            opacity: 0.92;
            font-style: italic;
        }
        div.stButton > button {
            border-radius: 14px;
            font-weight: 700;
            border: 1px solid #334155;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ======================
# 8. SINIF ÜNİTE KELİMELERİ (ÜNİTE 1–10, HER BİRİ 50+ KELİME)
# ======================
UNIT_VOCAB = {
    "Unit 1: Friendship": [
        ("Buddy / Mate", "Kanka, yakın arkadaş", "He is my best buddy at school."),
        ("Count on", "Güvenmek", "I always count on my best friend."),
        ("Back up", "Desteklemek", "True friends always back each other up."),
        ("Get on well with", "İyi anlaşmak", "I get on well with all my classmates."),
        ("Laid-back", "Rahat, umursamaz", "He is a very laid-back person."),
        ("Selfish", "Bencil", "Don't be selfish and share your notes."),
        ("Stubborn", "İnatçı", "My brother is stubborn and never changes his mind."),
        ("Slumber party", "Pijama partisi", "We are having a slumber party tonight."),
        ("Accept", "Kabul etmek", "I accept your invitation with pleasure."),
        ("Refuse", "Reddetmek", "She refused the offer because she was busy."),
        ("Reliable", "Güvenilir", "Ali is a reliable friend."),
        ("Honest", "Dürüst", "An honest friend always tells the truth."),
        ("Loyal", "Sadık, vefalı", "Dogs are loyal companions."),
        ("Generous", "Cömert", "She is generous with her time and money."),
        ("Supportive", "Destekleyici", "My parents are very supportive."),
        ("Understanding", "Anlayışlı", "Our teacher is kind and understanding."),
        ("Helpful", "Yardımsever", "Thank you for being so helpful."),
        ("Careful", "Dikkatli", "Be careful when you cross the street."),
        ("Thoughtful", "Düşünceli", "That was a thoughtful gift."),
        ("Kind", "Nazik, kibar", "Be kind to everyone at school."),
        ("Polite", "Kibar, saygılı", "It is polite to say thank you."),
        ("Rude", "Kaba", "Interrupting people is rude."),
        ("Jealous", "Kıskanç", "Don't be jealous of your friend's success."),
        ("Arrogant", "Kibirli", "Nobody likes arrogant behavior."),
        ("Mean", "Kötü niyetli, cimri", "Don't be mean to younger students."),
        ("Sneaky", "Sinsi", "I don't trust sneaky people."),
        ("Dishonest", "Dürüst olmayan", "Dishonest acts break trust."),
        ("Moody", "Huysuz, karamsar", "He gets moody when he is tired."),
        ("Bad-tempered", "Asabi", "My uncle can be bad-tempered in the morning."),
        ("Tactless", "Patavatsız", "Her comment was a bit tactless."),
        ("Trust", "Güvenmek", "You can trust me with your secret."),
        ("Share", "Paylaşmak", "Good friends share their problems."),
        ("Secret", "Sır", "Can you keep a secret?"),
        ("Keep a secret", "Sır saklamak", "A true friend keeps a secret."),
        ("Argue", "Tartışmak", "We rarely argue about anything."),
        ("Apologize", "Özür dilemek", "He apologized for being late."),
        ("Forgive", "Affetmek", "Please forgive my mistake."),
        ("Invite", "Davet etmek", "Did you invite Leyla to the party?"),
        ("Invitation", "Davetiye, davet", "I received a wedding invitation."),
        ("Attend", "Katılmak", "Will you attend the meeting?"),
        ("Join", "Katılmak", "Come and join our study
