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
# 8. SINIF ÜNİTE KELİMELERİ (HER ÜNİTEDE 50+ KELİME)
# ======================
UNIT_VOCAB = {
    "Unit 1: Friendship": [
        ("Buddy / Mate", "Kanka, yakın arkadaş", "He is my best buddy at school."),
        ("Count on", "Güvenmek", "I always count on my best friend."),
        ("Back up", "Desteklemek", "True friends always back each other up."),
        ("Get on well with", "İyi anlaşmak", "I get on well with all my classmates."),
        ("Laid-back", "Rahat, umursamaz", "He is a very laid-back person."),
        ("Selfish", "Bencil", "Don't be selfish, share your notes."),
        ("Stubborn", "İnatçı", "My brother is stubborn; he never changes his mind."),
        ("Slumber party", "Pijama partisi", "We are having a slumber party tonight."),
        ("Accept", "Kabul etmek", "I accept your invitation with pleasure."),
        ("Refuse", "Reddetmek", "She refused the offer because she was busy."),
        ("Reliable", "Güvenilir", "Ali is a reliable friend."),
        ("Honest", "Dürüst", ""),
        ("Loyal", "Sadık, vefalı", ""),
        ("Generous", "Cömert", ""),
        ("Supportive", "Destekleyici", ""),
        ("Understanding", "Anlayışlı", ""),
        ("Helpful", "Yardımsever", ""),
        ("Careful", "Dikkatli", ""),
        ("Thoughtful", "Düşünceli", ""),
        ("Kind", "Nazik, kibar", ""),
        ("Polite", "Kibar, saygılı", ""),
        ("Rude", "Kaba", ""),
        ("Jealous", "Kıskanç", ""),
        ("Arrogant", "Kibirli", ""),
        ("Mean", "Kötü niyetli, cimri", ""),
        ("Sneaky", "Sinsi", ""),
        ("Dishonest", "Dürüst olmayan", ""),
        ("Moody", "Huysuz, karamsar", ""),
        ("Bad-tempered", "Asabi", ""),
        ("Tactless", "Patavatsız", ""),
        ("Trust", "Güvenmek", ""),
        ("Share", "Paylaşmak", ""),
        ("Secret", "Sır", ""),
        ("Keep a secret", "Sır saklamak", ""),
        ("Argue", "Tartışmak", ""),
        ("Apologize", "Özür dilemek", ""),
        ("Forgive", "Affetmek", ""),
        ("Invite", "Davet etmek", ""),
        ("Invitation", "Davetiye, davet", ""),
        ("Attend", "Katılmak", ""),
        ("Join", "Katılmak", ""),
        ("Celebrate", "Kutlamak", ""),
        ("Reunion", "Buluşma", ""),
        ("Gathering", "Toplantı, buluşma", ""),
        ("Event", "Etkinlik", ""),
        ("Beverage", "İçecek", ""),
        ("Snack", "Atıştırmalık", ""),
        ("Dessert", "Tatlı", ""),
        ("Main course", "Ana yemek", ""),
        ("Appetizer", "Meze, başlangıç", ""),
        ("Close friend", "Yakın arkadaş", ""),
        ("Have in common", "Ortak noktası olmak", ""),
    ],
    "Unit 2: Teen Life": [
        ("Fond of", "Düşkün olmak", "I am fond of listening to rock music."),
        ("Can't stand", "Katlanamamak", "I can't stand loud noises."),
        ("Ridiculous", "Saçma, gülünç", "That idea sounds ridiculous to me."),
        ("Unbearable", "Dayanılmaz", "The traffic in the city is unbearable."),
        ("Trendy", "Modaya uygun", "She always wears trendy clothes."),
        ("Impressive", "Etkileyici", "The concert was really impressive."),
        ("Serious", "Ciddi", "Our teacher looks serious, but he is kind."),
        ("Casual", "Günlük (kıyafet)", "I prefer casual clothes like jeans."),
        ("Keen on", "Meraklı olmak", ""),
        ("Into", "İlgili olmak", ""),
        ("Crazy about", "Delisi olmak", ""),
        ("Interested in", "İlgilenmek", ""),
        ("Hate", "Nefret etmek", ""),
        ("Detest", "Hiç sevmemek", ""),
        ("Dislike", "Hoşlanmamak", ""),
        ("Prefer", "Tercih etmek", ""),
        ("Enjoy", "Keyif almak", ""),
        ("Hobby", "Hobi", ""),
        ("Leisure time", "Boş zaman", ""),
        ("Routine", "Rutin", ""),
        ("Lifestyle", "Yaşam tarzı", ""),
        ("Fashionable", "Modaya uygun", ""),
        ("Outdated", "Modası geçmiş", ""),
        ("Stylish", "Şık, tarz", ""),
        ("Formal", "Resmi", ""),
        ("Tight", "Dar", ""),
        ("Loose", "Bol", ""),
        ("Outfit", "Kıyafet, kombin", ""),
        ("Concert", "Konser", ""),
        ("Exhibition", "Sergi", ""),
        ("Theater", "Tiyatro", ""),
        ("Festival", "Festival", ""),
        ("Camping", "Kamp yapma", ""),
        ("Trekking", "Doğa yürüyüşü", ""),
        ("Cycling", "Bisiklet sürme", ""),
        ("Skateboarding", "Kaykay yapma", ""),
        ("Gaming", "Oyun oynama", ""),
        ("Genre", "Tür", ""),
        ("Harmonic", "Uyumlu, ahenkli", ""),
        ("Rhythmic", "Ritmik", ""),
        ("Energetic", "Enerjik", ""),
        ("Relaxing", "Rahatlatıcı", ""),
        ("Boring", "Sıkıcı", ""),
        ("Exciting", "Heyecan verici", ""),
        ("Awesome", "Harika, müthiş", ""),
        ("Terrific", "Harika, müthiş", ""),
        ("Terrible", "Berbat, korkunç", ""),
        ("Horrible", "Korkunç, berbat", ""),
        ("Fascinating", "Büyüleyici", ""),
        ("Snob", "Züppe, ukala", ""),
        ("Schedule", "Program, takvim", ""),
        ("Habit", "Alışkanlık", ""),
    ],
    "Unit 3: In the Kitchen": [
        ("Boil", "Haşlamak, kaynatmak", "Boil the eggs for 8 minutes."),
        ("Chop", "Doğramak", "Chop the onions into small pieces."),
        ("Mix", "Karıştırmak", "Mix the flour, sugar, and milk."),
        ("Slice", "Dilimlemek", "Slice the bread thinly."),
        ("Ingredients", "Malzemeler", "What are the ingredients of this soup?"),
        ("Delicious", "Lezzetli", "This cake is really delicious!"),
        ("Salty", "Tuzlu", "The soup is too salty."),
        ("Sour", "Ekşi", "Lemons taste very sour."),
        ("Bake", "Fırında pişirmek", ""),
        ("Roast", "Kavurmak", ""),
        ("Grill", "Izgara yapmak", ""),
        ("Fry", "Kızartmak", ""),
        ("Steam", "Buharda pişirmek", ""),
        ("Peel", "Soymak (kabuk)", ""),
        ("Grate", "Rendelemek", ""),
        ("Dice", "Küp küp doğramak", ""),
        ("Mince", "Kıymak", ""),
        ("Crush", "Ezmek", ""),
        ("Mash", "Püre yapmak", ""),
        ("Stir", "Karıştırmak (kaşıkla)", ""),
        ("Whisk", "Çırpmak", ""),
        ("Knead", "Yoğurmak", ""),
        ("Roll out", "Açmak (hamur)", ""),
        ("Pour", "Dökmek", ""),
        ("Add", "Eklemek", ""),
        ("Sprinkle", "Serpmek", ""),
        ("Season", "Baharatlamak", ""),
        ("Marinate", "Marine etmek", ""),
        ("Melt", "Eritmek", ""),
        ("Freeze",
