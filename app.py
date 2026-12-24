import random
import sqlite3
import streamlit as st

# ======================
# SAYFA AYARLARI VE ELTQUIZ TARZI NEON CSS
# ======================
st.set_page_config(
    page_title="MyLexiBox — 8. Sınıf İngilizce Kelime Atölyesi",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
    /* Genel Koyu Oyun Teması */
    .stApp {
        background: #0f172a;
        color: #f8fafc;
        font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    }

    /* Hareketli Animasyonlar */
    @keyframes pulseGlow {
        0% { box-shadow: 0 0 0 0 rgba(34, 211, 238, 0.55); }
        70% { box-shadow: 0 0 0 10px rgba(34, 211, 238, 0); }
        100% { box-shadow: 0 0 0 0 rgba(34, 211, 238, 0); }
    }
    @keyframes floatIcon {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-4px); }
    }

    /* Neon Mor Üst Başlık (Header) */
    .top-header {
        background: linear-gradient(90deg, #5b21b6 0%, #7c3aed 55%, #4f46e5 100%);
        padding: 16px 24px;
        border-radius: 18px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 18px;
        box-shadow: 0 10px 25px rgba(124, 58, 237, 0.35);
    }
    .brand-title {
        font-size: 1.9rem;
        font-weight: 900;
        color: #ffffff;
        letter-spacing: 0.5px;
        display: flex;
        align-items: center;
        gap: 10px;
    }
    .brand-icon {
        display: inline-block;
        animation: floatIcon 2.4s ease-in-out infinite;
    }
    .user-pill {
        background: rgba(255, 255, 255, 0.16);
        backdrop-filter: blur(8px);
        border: 1px solid rgba(255, 255, 255, 0.3);
        padding: 8px 16px;
        border-radius: 999px;
        color: #ffffff;
        font-weight: 700;
        font-size: 0.95rem;
    }
    .score-pill {
        background: linear-gradient(135deg, #06b6d4, #22d3ee);
        color: #082f49;
        padding: 8px 16px;
        border-radius: 999px;
        font-weight: 800;
        font-size: 0.95rem;
        animation: pulseGlow 2.5s infinite;
    }

    /* 2 Sütunlu eltquiz Tarzı Kelime Kartı */
    .word-row {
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
    .word-row:hover {
        transform: translateX(4px);
        border-color: #38bdf8;
        background: #243247;
    }
    .word-en {
        color: #22d3ee;
        font-weight: 800;
        font-size: 1.05rem;
    }
    .word-tr {
        color: #e2e8f0;
        font-weight: 500;
        font-size: 0.98rem;
        text-align: right;
    }

    /* Flashcard Ön ve Arka Yüz */
    .flashcard-front {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
        color: white;
        padding: 60px 25px;
        border-radius: 24px;
        text-align: center;
        border: 2px solid #a78bfa;
        box-shadow: 0 18px 35px rgba(124, 58, 237, 0.35);
        margin: 18px 0 24px 0;
    }
    .flashcard-back {
        background: linear-gradient(135deg, #0d9488 0%, #06b6d4 100%);
        color: white;
        padding: 60px 25px;
        border-radius: 24px;
        text-align: center;
        border: 2px solid #67e8f9;
        box-shadow: 0 18px 35px rgba(6, 182, 212, 0.35);
        margin: 18px 0 24px 0;
    }
    .card-word {
        font-size: 2.6rem;
        font-weight: 900;
        margin-bottom: 10px;
    }
    .card-sub {
        font-size: 1.1rem;
        opacity: 0.92;
        font-style: italic;
    }

    /* Butonları Yuvarlak & Canlı Yap */
    div.stButton > button {
        border-radius: 14px;
        font-weight: 700;
        border: 1px solid #334155;
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        transform: translateY(-2px);
        border-color: #22d3ee;
    }
</style>
""", unsafe_allow_html=True)

# ======================
# 8. SINIF HAZIR ÜNİTE KELİMELERİ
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
        ("Concert", "Konser", ""),
        ("Exhibition", "Sergi", ""),
        ("Theater", "Tiyatro", ""),
        ("Camping", "Kamp yapma", ""),
        ("Trekking", "Doğa yürüyüşü", ""),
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
        ("Mash", "Püre yapmak", ""),
        ("Stir", "Karıştırmak (kaşıkla)", ""),
        ("Whisk", "Çırpmak", ""),
        ("Knead", "Yoğurmak", ""),
        ("Pour", "Dökmek", ""),
        ("Sprinkle", "Serpmek", ""),
        ("Recipe", "Tarif", ""),
        ("Saucepan", "Saplı tencere", ""),
        ("Frying pan", "Tava", ""),
    ],
    "Unit 4: On the Phone": [
        ("Hold on", "Beklemek (telefonda)", "Hold on a minute, I'll call him."),
        ("Put through", "Bağlamak (telefonda)", "Can you put me through to the manager?"),
        ("Available", "Müsait", "Sorry, she isn't available right now."),
        ("Hang up", "Telefonu kapatmak", "Don't hang up before I finish."),
        ("Leave a message", "Mesaj bırakmak", "Would you like to leave a message?"),
        ("Engaged / Busy", "Meşgul (hat)", "The line is engaged at the moment."),
        ("Dial", "Numara çevirmek", "Dial 112 in case of an emergency."),
        ("Call back", "Geri aramak", ""),
        ("Pick up", "Telefonu açmak", ""),
        ("Text message", "Kısa mesaj (SMS)", ""),
        ("Voice mail", "Sesli mesaj", ""),
        ("Extension", "Dâhili hat", ""),
        ("Customer service", "Müşteri hizmetleri", ""),
        ("Reservation", "Rezervasyon", ""),
        ("Appointment", "Randevu", ""),
        ("Cancel", "İptal etmek", ""),
        ("Confirm", "Onaylamak", ""),
        ("Communicate", "İletişim kurmak", ""),
        ("Missed call", "Cevapsız arama", ""),
        ("Keep in touch", "İletişimde kalmak", ""),
    ],
    "Unit 5: The Internet": [
        ("Attachment", "Ek dosya (e-posta)", "Don't forget to add the attachment."),
        ("Browse", "Göz atmak, gezinmek", "I browse social media in the evenings."),
        ("Comment", "Yorum yapmak", "She left a nice comment under my photo."),
        ("Confirm", "Onaylamak, doğrulamak", "Please confirm your email address."),
        ("Connection", "Bağlantı", "We have a slow internet connection today."),
        ("Delete / Remove", "Silmek, kaldırmak", "He deleted his old account last week."),
        ("Download", "İndirmek", "I downloaded the study guide as a PDF."),
        ("Upload", "Yüklemek", "They uploaded the video to the channel."),
        ("Password", "Şifre", "Never share your password with anyone."),
        ("Register / Sign up", "Kayıt olmak", "You need to sign up before joining."),
        ("Search engine", "Arama motoru", "Which search engine do you use?"),
        ("Social media", "Sosyal medya", "Students use social media for projects."),
        ("Web browser", "İnternet tarayıcısı", "Open the file in your web browser."),
        ("Log in / Sign in", "Giriş yapmak", ""),
        ("Log out / Sign out", "Çıkış yapmak", ""),
        ("Account", "Hesap", ""),
        ("Privacy", "Gizlilik", ""),
        ("Security", "Güvenlik", ""),
        ("Cyberbullying", "Siber zorbalık", ""),
        ("Safe / Secure", "Güvenli", ""),
    ],
}

# ======================
# VERİTABANI (SQLite)
# ======================
DB_NAME = "mylexibox.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS users (nickname TEXT PRIMARY KEY, score INTEGER DEFAULT 0)")
    c.execute("""
    CREATE TABLE IF NOT EXISTS user_vocab (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nickname TEXT,
        word TEXT,
        meaning TEXT,
        example TEXT DEFAULT '',
        level INTEGER DEFAULT 0,
        wrong_count INTEGER DEFAULT 0,
        UNIQUE(nickname, word)
    )
    """)
    conn.commit()
    conn.close()

init_db()

def get_or_create_user(nickname):
    clean_nick = nickname.strip()
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT OR IGNORE INTO users (nickname, score) VALUES (?, 0)", (clean_nick,))
    c.execute("SELECT score FROM users WHERE nickname=?", (clean_nick,))
    score = c.fetchone()[0]
    conn.commit()
    conn.close()
    return score

def add_score(nickname, points):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("UPDATE users SET score = score + ? WHERE nickname=?", (points, nickname))
    conn.commit()
    conn.close()

def get_user_score(nickname):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT score FROM users WHERE nickname=?", (nickname,))
    res = c.fetchone()
    conn.close()
    return res[0] if res else 0

def get_leaderboard():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT nickname, score FROM users ORDER BY score DESC LIMIT 15")
    rows = c.fetchall()
    conn.close()
    return rows

def add_custom_word(nickname, word, meaning, example=""):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO user_vocab (nickname, word, meaning, example) VALUES (?, ?, ?, ?)",
              (nickname, word.strip(), meaning.strip(), example.strip()))
    conn.commit()
    conn.close()

def get_custom_words(nickname):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT word, meaning, example, level, wrong_count FROM user_vocab WHERE nickname=?", (nickname,))
    data = c.fetchall()
    conn.close()
    return data

def delete_custom_word(nickname, word):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("DELETE FROM user_vocab WHERE nickname=? AND word=?", (nickname, word))
    conn.commit()
    conn.close()

def update_custom_word_stats(nickname, word, correct):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    if correct:
        c.execute("UPDATE user_vocab SET level = level + 1 WHERE nickname=? AND word=?", (nickname, word))
    else:
        c.execute("UPDATE user_vocab SET wrong_count = wrong_count + 1 WHERE nickname=? AND word=?", (nickname, word))
    conn.commit()
    conn.close()

# ======================
# SESSION STATE
# ======================
if "nickname" not in st.session_state:
    st.session_state
