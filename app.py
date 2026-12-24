import random
import sqlite3
import streamlit as st

# ======================
# SAYFA AYARLARI VE ÖZEL CSS
# ======================
st.set_page_config(
    page_title="MyLexiBox — 8. Sınıf İngilizce Kelime Atölyesi",
    page_icon="📦",
    layout="centered",
)

st.markdown("""
<style>
    /* İnteraktif Flashcard Tasarımı */
    .flashcard {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
        color: white;
        padding: 45px 25px;
        border-radius: 20px;
        text-align: center;
        box-shadow: 0 12px 24px rgba(79, 70, 229, 0.25);
        margin: 15px 0 25px 0;
        transition: transform 0.2s ease;
    }
    .flashcard-back {
        background: linear-gradient(135deg, #059669 0%, #10b981 100%);
        color: white;
        padding: 40px 25px;
        border-radius: 20px;
        text-align: center;
        box-shadow: 0 12px 24px rgba(16, 185, 129, 0.25);
        margin: 15px 0 25px 0;
    }
    .card-word {
        font-size: 2.3rem;
        font-weight: 800;
        letter-spacing: 0.5px;
        margin-bottom: 8px;
    }
    .card-sub {
        font-size: 1.05rem;
        opacity: 0.9;
        font-style: italic;
    }
    .score-badge {
        background-color: #fef3c7;
        color: #92400e;
        padding: 8px 16px;
        border-radius: 12px;
        font-weight: 700;
        display: inline-block;
        border: 1px solid #fcd34d;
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
    ],
    "Unit 2: Teen Life": [
        ("Fond of", "Düşkün olmak, çok sevmek", "I am fond of listening to rock music."),
        ("Can't stand", "Katlanamamak", "I can't stand loud noises."),
        ("Ridiculous", "Saçma, gülünç", "That idea sounds ridiculous to me."),
        ("Unbearable", "Dayanılmaz", "The traffic in the city is unbearable."),
        ("Trendy", "Modaya uygun", "She always wears trendy clothes."),
        ("Impressive", "Etkileyici", "The concert was really impressive."),
        ("Serious", "Ciddi", "Our teacher looks serious, but he is kind."),
        ("Casual", "Günlük (kıyafet)", "I prefer casual clothes like jeans."),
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
    ],
    "Unit 4: On the Phone": [
        ("Hold on", "Beklemek (telefonda)", "Hold on a minute, I'll call him."),
        ("Put through", "Bağlamak (telefonda)", "Can you put me through to the manager?"),
        ("Available", "Müsait", "Sorry, she isn't available right now."),
        ("Hang up", "Telefonu kapatmak", "Don't hang up before I finish."),
        ("Leave a message", "Mesaj bırakmak", "Would you like to leave a message?"),
        ("Engaged / Busy", "Meşgul (hat)", "The line is engaged at the moment."),
        ("Dial", "Numara çevirmek", "Dial 112 in case of an emergency."),
    ],
    "Unit 5: The Internet": [
        ("Attachment", "Ek dosya (e-posta)", "Don't forget to add the attachment before sending the email."),
        ("Browse", "Göz atmak, gezinmek", "I usually browse social media in the evenings."),
        ("Comment", "Yorum yapmak", "She left a nice comment under my photo."),
        ("Confirm", "Onaylamak, doğrulamak", "Please confirm your email address to activate your account."),
        ("Connection", "Bağlantı", "We have a slow internet connection today."),
        ("Delete / Remove", "Silmek, kaldırmak", "He deleted his old account last week."),
        ("Download", "İndirmek", "I downloaded the study guide as a PDF."),
        ("Upload", "Yüklemek", "They uploaded the video to the class channel."),
        ("Password", "Şifre", "Never share your password with anyone."),
        ("Register / Sign up", "Kayıt olmak", "You need to sign up before joining the quiz."),
        ("Search engine", "Arama motoru", "Which search engine do you use for research?"),
        ("Social media", "Sosyal medya", "Students use social media to share projects."),
        ("Web browser", "İnternet tarayıcısı", "Open the file in your web browser."),
    ],
}

# ======================
# VERİTABANI (SQLite)
# ======================
DB_NAME = "mylexibox.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    # Kullanıcılar tablosu (Nickname + Puan)
    c.execute("""
    CREATE TABLE IF NOT EXISTS users (
        nickname TEXT PRIMARY KEY,
        score INTEGER DEFAULT 0
    )
    """)
    # Öğrencilerin kendi eklediği kelimeler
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
    c.execute("""
        INSERT OR REPLACE INTO user_vocab (nickname, word, meaning, example)
        VALUES (?, ?, ?, ?)
    """, (nickname, word.strip(), meaning.strip(), example.strip()))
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
# SESSION STATE BAŞLATMA
# ======================
if "nickname" not in st.session_state:
    st.session_state.nickname = None
if "card_index" not in st.session_state:
    st.session_state.card_index = 0
if "card_flipped" not in st.session_state:
    st.session_state.card_flipped = False
if "quiz" not in st.session_state:
    st.session_state.quiz = None
if "answered" not in st.session_state:
    st.session_state.answered = False
if "quiz_source" not in st.session_state:
    st.session_state.quiz_source = None

# ======================
# GİRİŞ EKRANI
# ======================
if st.session_state.nickname is None:
    st.title("📦 MyLexiBox")
    st.caption("8. Sınıf İngilizce Kelime Atölyesi")
    st.write("Ünite kelimelerini kartlarla öğren, kendi kelimelerini ekle, quizleri çöz ve puanları topla!")

    with st.container(border=True):
        nick_input = st.text_input("Takma Adını (Nickname) Gir:", placeholder="Örn: Ege_8A, Zeynep2026...")
        if st.button("MyLexiBox'a Gir 🎮", use_container_width=True, type="primary"):
            if len(nick_input.strip()) >= 2:
                st.session_state.nickname = nick_input.strip()
                get_or_create_user(st.session_state.nickname)
                st.rerun()
            else:
                st.warning("Lütfen en az 2 karakterli bir takma ad gir!")
    st.stop()

# ======================
# ÜST BAR VE MENÜ
# ======================
current_score = get_user_score(st.session_state.nickname)

with st.sidebar:
    st.markdown("## 📦 MyLexiBox")
    st.markdown(f"### 👋 Selam, **{st.session_state.nickname}**")
    st.markdown(f'<div class="score-badge">⭐ Toplam Puan: {current_score}</div>', unsafe_allow_html=True)
    st.divider()
    menu = st.radio(
        "Menü",
        [
            "🃏 Ünite Kartları",
            "➕ Kendi Kelimelerim",
            "🧠 Quiz Zamanı",
            "🏆 Liderlik Tablosu"
        ]
    )
    st.divider()
    if st.button("Çıkış Yap", use_container_width=True):
        st.session_state.nickname = None
        st.session_state.quiz = None
        st.session_state.answered = False
        st.rerun()

# ======================
# 1. MODÜL: ÜNİTE KARTLARI (FLASHCARDS)
# ======================
if menu == "🃏 Ünite Kartları":
    st.subheader("🃏 MyLexiBox Ünite Kartları")
    selected_unit = st.selectbox("Ünite Seç:", list(UNIT_VOCAB.keys()))
    cards = UNIT_VOCAB[selected_unit]

    if st.session_state.card_index >= len(cards):
        st.session_state.card_index = 0
        st.session_state.card_flipped = False

    word, meaning, example = cards[st.session_state.card_index]

    st.progress(
        (st.session_state.card_index + 1) / len(cards),
        text=f"Kart {st.session_state.card_index + 1} / {len(cards)}"
    )

    if not st.session_state.card_flipped:
        st.markdown(f"""
        <div class="flashcard">
            <div style="font-size: 0.9rem; opacity: 0.8; margin-bottom: 10px;">İNGİLİZCE</div>
            <div class="card-word">{word}</div>
            <div class="card-sub">Anlamını görmek için kartı çevir!</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="flashcard-back">
            <div style="font-size: 0.9rem; opacity: 0.8; margin-bottom: 10px;">TÜRKÇE ANLAMI</div>
            <div class="card-word">{meaning}</div>
            <div class="card-sub">“{example}”</div>
        </div>
        """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("⬅️ Önceki", use_container_width=True):
            st.session_state.card_index = (st.session_state.card_index - 1) % len(cards)
            st.session_state.card_flipped = False
            st.rerun()
    with c2:
        flip_label = "🔄 Ön Yüzü Gör" if st.session_state.card_flipped else "🔄 Kartı Çevir"
        if st.button(flip_label, use_container_width=True, type="primary"):
            st.session_state.card_flipped = not st.session_state.card_flipped
            st.rerun()
    with c3:
        if st.button("Sonraki ➡️", use_container_width=True):
            st.session_state.card_index = (st.session_state.card_index + 1) % len(cards)
            st.session_state.card_flipped = False
            st.rerun()

    st.write("")
    col_know, col_repeat = st.columns(2)
    with col_know:
        if st.button("✅ Biliyorum! (+10 Puan)", use_container_width=True):
            add_score(st.session_state.nickname, 10)
            st.toast("Harika! +10 Puan kazandın 🎉")
            st.session_state.card_index = (st.session_state.card_index + 1) % len(cards)
            st.session_state.card_flipped = False
            st.rerun()
    with col_repeat:
        if st.button("🔁 Tekrar Etmeliyim", use_container_width=True):
            st.toast("Sorun değil, sonraki kartla devam et ve tekrar dene!")
            st.session_state.card_index = (st.session_state.card_index + 1) % len(cards)
            st.session_state.card_flipped = False
            st.rerun()

# ======================
# 2. MODÜL: KENDİ KELİMELERİM
# ======================
elif menu == "➕ Kendi Kelimelerim":
    st.subheader("➕ Kendi Kelime Kutum")
    st.write("Bilmediğin kelimeleri buraya ekle, **Quiz Zamanı** bölümünde sadece kendi kelimelerinden test çöz!")

    with st.form("add_word_form", clear_on_submit=True):
        w = st.text_input("İngilizce Kelime:", placeholder="Örn: reliable")
        m = st.text_input("Türkçe Anlamı:", placeholder="Örn: güvenilir")
        ex = st.text_input("Örnek Cümle (İsteğe Bağlı):", placeholder="Örn: Ali is a reliable friend.")
        submitted = st.form_submit_button("Kelimeyi Ekle ➕", type="primary", use_container_width=True)
        if submitted:
            if w and m:
                add_custom_word(st.session_state.nickname, w, m, ex)
                st.success(f"**{w}** kelimen başarıyla eklendi! ✔")
                st.rerun()
            else:
                st.warning("Lütfen hem kelimeyi hem de Türkçe anlamını yaz.")

    st.divider()
    st.markdown("### 📖 Eklediğin Kelimeler")
    my_words = get_custom_words(st.session_state.nickname)
    if my_words:
        for row in my_words:
            word, meaning, example, level, wrongs = row
            with st.container(border=True):
                col_txt, col_del = st.columns([5, 1])
                with col_txt:
                    st.markdown(
                        f"**{word}** → {meaning}  \n"
                        f"<small>Doğru: {level} | Yanlış: {wrongs}</small>",
                        unsafe_allow_html=True
                    )
                    if example:
                        st.caption(f"Örnek: {example}")
                with col_del:
                    if st.button("🗑️", key=f"del_{word}"):
                        delete_custom_word(st.session_state.nickname, word)
                        st.rerun()
    else:
        st.info("Henüz kendi kelimeni eklemedin. En az 4 kelime eklersen kendi quizini oluşturabilirsin!")

# ======================
# 3. MODÜL: QUIZ ZAMANI
# ======================
elif menu == "🧠 Quiz Zamanı":
    st.subheader("🧠 MyLexiBox Quiz Zamanı")

    source_options = ["Kendi Kelimelerim"] + list(UNIT_VOCAB.keys())
    selected_source = st.selectbox("Nereden Quiz Çözmek İstersin?", source_options)

    if st.session_state.quiz_source != selected_source:
        st.session_state.quiz = None
        st.session_state.answered = False
        st.session_state.quiz_source = selected_source

    if selected_source == "Kendi Kelimelerim":
        raw_words = get_custom_words(st.session_state.nickname)
        word_pool = [(r[0], r[1]) for r in raw_words]
        is_custom = True
    else:
        word_pool = [(w, m) for w, m, _ in UNIT_VOCAB[selected_source]]
        is_custom = False

    if len(word_pool) < 4:
        st.warning("Quiz başlatmak için bu havuzda en az **4 kelime** olmalı. 'Kendi Kelimelerim' sekmesinden kelime ekleyebilirsin!")
    else:
        if st.session_state.quiz is None:
            q = random.choice(word_pool)
            correct_meaning = q[1]
            all_meanings = list(set([item[1] for item in word_pool]))
            wrong_options = [m for m in all_meanings if m != correct_meaning]
            sampled_wrongs = random.sample(wrong_options, min(3, len(wrong_options)))
            options = [correct_meaning] + sampled_wrongs
            random.shuffle(options)

            st.session_state.quiz = {
                "word": q[0],
                "correct": correct_meaning,
                "options": options
            }
            st.session_state.answered = False

        quiz = st.session_state.quiz

        with st.container(border=True):
            st.write("Bu kelimenin Türkçe anlamı nedir?")
            st.markdown(f"## 👉 **{quiz['word']}**")

            user_choice = st.radio(
                "Doğru şıkkı seç:",
                quiz["options"],
                index=None,
                disabled=st.session_state.answered
            )

            col1, col2 = st.columns(2)
            with col1:
                if st.button(
                    "Cevabı Kontrol Et ✅",
                    disabled=st.session_state.answered,
                    use_container_width=True,
                    type="primary"
                ):
                    if user_choice is None:
                        st.warning("Önce bir şık seçmelisin!")
                    else:
                        st.session_state.answered = True
                        if user_choice == quiz["correct"]:
                            add_score(st.session_state.nickname, 15)
                            st.success("Tebrikler! Doğru cevap 🎉 (+15 Puan)")
                            st.balloons()
                            if is_custom:
                                update_custom_word_stats(st.session_state.nickname, quiz["word"], True)
                        else:
                            st.error(f"Olmadı 😢 Doğru cevap: **{quiz['correct']}**")
                            if is_custom:
                                update_custom_word_stats(st.session_state.nickname, quiz["word"], False)
            with col2:
                if st.button("Sonraki Soru ➡️", use_container_width=True):
                    st.session_state.quiz = None
                    st.session_state.answered = False
                    st.rerun()

# ======================
# 4. MODÜL: LİDERLİK TABLOSU
# ======================
elif menu == "🏆 Liderlik Tablosu":
    st.subheader("🏆 MyLexiBox Liderlik Tablosu")
    leaders = get_leaderboard()
    if leaders:
        for rank, (nick, score) in enumerate(leaders, start=1):
            medal = "🥇" if rank == 1 else "🥈" if rank == 2 else "🥉" if rank == 3 else f"#{rank}"
            highlight = " (Sen)" if nick == st.session_state.nickname else ""
            with st.container(border=True):
                c_left, c_right = st.columns([4, 1])
                c_left.markdown(f"**{medal} {nick}{highlight}**")
                c_right.markdown(f"**{score} Puan**")
    else:
        st.info("Henüz puan kazanan yok. İlk sırayı sen kap!")
