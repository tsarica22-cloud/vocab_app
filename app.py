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
# 8. SINIF ÜNİTE KELİMELERİ (TÜM ÜNİTELER 50+ KELİME)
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
        ("Join", "Katılmak", "Come and join our study group."),
        ("Celebrate", "Kutlamak", "We celebrated her graduation."),
        ("Reunion", "Buluşma", "Our class reunion is on Sunday."),
        ("Gathering", "Toplantı, buluşma", "It was a small family gathering."),
        ("Event", "Etkinlik", "The school event starts at 2 p.m."),
        ("Beverage", "İçecek", "Would you like a hot beverage?"),
        ("Snack", "Atıştırmalık", "Let's grab a quick snack."),
        ("Dessert", "Tatlı", "Baklava is my favorite dessert."),
        ("Main course", "Ana yemek", "Grilled chicken is the main course."),
        ("Appetizer", "Meze, başlangıç", "We ordered soup as an appetizer."),
        ("Close friend", "Yakın arkadaş", "Ece is my close friend."),
        ("Have in common", "Ortak noktası olmak", "We have many hobbies in common."),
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
        ("Keen on", "Meraklı olmak", "He is keen on playing chess."),
        ("Into", "İlgili olmak", "I am into sci-fi movies."),
        ("Crazy about", "Delisi olmak", "Teens are crazy about concerts."),
        ("Interested in", "İlgilenmek", "Are you interested in photography?"),
        ("Hate", "Nefret etmek", "I hate waking up early."),
        ("Detest", "Hiç sevmemek", "She detests cold weather."),
        ("Dislike", "Hoşlanmamak", "I dislike waiting in long lines."),
        ("Prefer", "Tercih etmek", "I prefer tea to coffee."),
        ("Enjoy", "Keyif almak", "We enjoyed the weekend trip."),
        ("Hobby", "Hobi", "Reading is my favorite hobby."),
        ("Leisure time", "Boş zaman", "What do you do in your leisure time?"),
        ("Routine", "Rutin", "My morning routine takes 30 minutes."),
        ("Lifestyle", "Yaşam tarzı", "A healthy lifestyle keeps you fit."),
        ("Fashionable", "Modaya uygun", "That jacket is very fashionable."),
        ("Outdated", "Modası geçmiş", "This phone model is outdated."),
        ("Stylish", "Şık, tarz", "She has a stylish outfit."),
        ("Formal", "Resmi", "You need formal clothes for the ceremony."),
        ("Tight", "Dar", "These jeans are too tight."),
        ("Loose", "Bol", "I like loose T-shirts in summer."),
        ("Outfit", "Kıyafet, kombin", "Nice outfit for tonight!"),
        ("Concert", "Konser", "We have tickets for the rock concert."),
        ("Exhibition", "Sergi", "There is a new art exhibition downtown."),
        ("Theater", "Tiyatro", "Let's go to the theater on Friday."),
        ("Festival", "Festival", "The music festival lasts three days."),
        ("Camping", "Kamp yapma", "Camping by the lake is relaxing."),
        ("Trekking", "Doğa yürüyüşü", "We went trekking in the forest."),
        ("Cycling", "Bisiklet sürme", "Cycling is great for cardio."),
        ("Skateboarding", "Kaykay yapma", "He practices skateboarding in the park."),
        ("Gaming", "Oyun oynama", "Online gaming is popular among teens."),
        ("Genre", "Tür", "What is your favorite music genre?"),
        ("Harmonic", "Uyumlu, ahenkli", "The choir sang in harmonic voices."),
        ("Rhythmic", "Ritmik", "I love rhythmic drum beats."),
        ("Energetic", "Enerjik", "Pop songs are usually energetic."),
        ("Relaxing", "Rahatlatıcı", "Classical music is relaxing."),
        ("Boring", "Sıkıcı", "That movie was a bit boring."),
        ("Exciting", "Heyecan verici", "The match was really exciting."),
        ("Awesome", "Harika, müthiş", "Your project looks awesome!"),
        ("Terrific", "Harika, müthiş", "We had a terrific time."),
        ("Terrible", "Berbat, korkunç", "The weather was terrible yesterday."),
        ("Horrible", "Korkunç, berbat", "That noise is horrible."),
        ("Fascinating", "Büyüleyici", "Space documentaries are fascinating."),
        ("Snob", "Züppe, ukala", "Nobody likes a snob."),
        ("Schedule", "Program, takvim", "Check the bus schedule first."),
        ("Habit", "Alışkanlık", "Reading before sleep is a good habit."),
    ],
    "Unit 3: In the Kitchen": [
        ("Boil", "Haşlamak, kaynatmak", "Boil the eggs for eight minutes."),
        ("Chop", "Doğramak", "Chop the onions into small pieces."),
        ("Mix", "Karıştırmak", "Mix the flour, sugar, and milk."),
        ("Slice", "Dilimlemek", "Slice the bread thinly."),
        ("Ingredients", "Malzemeler", "What are the ingredients of this soup?"),
        ("Delicious", "Lezzetli", "This cake is really delicious!"),
        ("Salty", "Tuzlu", "The soup is too salty."),
        ("Sour", "Ekşi", "Lemons taste very sour."),
        ("Bake", "Fırında pişirmek", "Bake the cookies for 15 minutes."),
        ("Roast", "Kavurmak", "We roasted chestnuts on the stove."),
        ("Grill", "Izgara yapmak", "Let's grill the vegetables."),
        ("Fry", "Kızartmak", "Fry the potatoes in hot oil."),
        ("Steam", "Buharda pişirmek", "Steam the broccoli to keep vitamins."),
        ("Peel", "Soymak (kabuk)", "Peel the apples before slicing."),
        ("Grate", "Rendelemek", "Grate some cheese on the pasta."),
        ("Dice", "Küp küp doğramak", "Dice the tomatoes into small cubes."),
        ("Mince", "Kıymak", "Mince two cloves of garlic."),
        ("Crush", "Ezmek", "Crush the walnuts in a bowl."),
        ("Mash", "Püre yapmak", "Mash the potatoes with butter."),
        ("Stir", "Karıştırmak (kaşıkla)", "Stir the sauce gently."),
        ("Whisk", "Çırpmak", "Whisk the eggs in a large bowl."),
        ("Knead", "Yoğurmak", "Knead the dough for ten minutes."),
        ("Roll out", "Açmak (hamur)", "Roll out the dough with a pin."),
        ("Pour", "Dökmek", "Pour the milk into the glass."),
        ("Add", "Eklemek", "Add a pinch of salt."),
        ("Sprinkle", "Serpmek", "Sprinkle parsley on top."),
        ("Season", "Baharatlamak", "Season the chicken with pepper."),
        ("Marinate", "Marine etmek", "Marinate the meat overnight."),
        ("Melt", "Eritmek", "Melt the butter on low heat."),
        ("Freeze", "Dondurmak", "Freeze the leftovers in a box."),
        ("Defrost", "Buzunu çözmek", "Defrost the chicken in the fridge."),
        ("Serve", "Servis etmek", "Serve the soup hot."),
        ("Recipe", "Tarif", "Can you share your pancake recipe?"),
        ("Step", "Adım, aşama", "Follow each step carefully."),
        ("Saucepan", "Saplı tencere", "Heat the milk in a saucepan."),
        ("Pot", "Tencere", "Fill the pot with water."),
        ("Frying pan", "Tava", "Use a non-stick frying pan."),
        ("Oven", "Fırın", "Preheat the oven to 180 degrees."),
        ("Blender", "Blender", "Blend the fruits in a blender."),
        ("Grater", "Rende", "Where is the cheese grater?"),
        ("Peeler", "Soyacak", "Use the peeler for carrots."),
        ("Strainer", "Süzgeç", "Drain the pasta in a strainer."),
        ("Flour", "Un", "Sift two cups of flour."),
        ("Garlic", "Sarımsak", "Garlic adds great flavor."),
        ("Parsley", "Maydanoz", "Chop the fresh parsley."),
        ("Cumin", "Kimyon", "Add a teaspoon of cumin."),
        ("Cinnamon", "Tarçın", "Apple pie smells like cinnamon."),
        ("Dough", "Hamur", "Cover the dough with a cloth."),
        ("Spicy", "Acılı, baharatlı", "I love spicy chili peppers."),
        ("Bitter", "Acı (kahve/çikolata)", "Dark chocolate can taste bitter."),
        ("Greasy", "Yağlı", "Fast food is often greasy."),
        ("Crispy", "Çıtır, gevrek", "The crust is golden and crispy."),
    ],
    "Unit 4: On the Phone": [
        ("Hold on", "Beklemek (telefonda)", "Hold on a minute, I will call him."),
        ("Put through", "Bağlamak (telefonda)", "Can you put me through to the manager?"),
        ("Available", "Müsait", "Sorry, she isn't available right now."),
        ("Hang up", "Telefonu kapatmak", "Don't hang up before I finish."),
        ("Leave a message", "Mesaj bırakmak", "Would you like to leave a message?"),
        ("Engaged / Busy", "Meşgul (hat)", "The line is engaged at the moment."),
        ("Dial", "Numara çevirmek", "Dial 112 in case of an emergency."),
        ("Call back", "Geri aramak", "I will call you back in ten minutes."),
        ("Pick up", "Telefonu açmak", "Nobody picked up the phone."),
        ("Get back to", "Dönüş yapmak", "Please get back to me tomorrow."),
        ("Turn on", "Açmak (cihaz)", "Turn on your Wi-Fi connection."),
        ("Turn off", "Kapatmak (cihaz)", "Turn off your phone during the exam."),
        ("Switch off", "Kapatmak", "Switch off the tablet before sleeping."),
        ("Text message", "Kısa mesaj (SMS)", "Send me a text message when you arrive."),
        ("Voice mail", "Sesli mesaj", "I left a voice mail on her phone."),
        ("Extension", "Dâhili hat", "Dial extension 204 for support."),
        ("Operator", "Santral görevlisi", "Ask the operator for help."),
        ("Receiver", "Ahize, alıcı", "Pick up the receiver to answer."),
        ("Landline", "Sabit hat", "We still have a landline at home."),
        ("Smartphone", "Akıllı telefon", "My smartphone battery is low."),
        ("Caller", "Arayan kişi", "The caller did not leave a name."),
        ("Recipient", "Alıcı", "Check the recipient's email address."),
        ("Customer service", "Müşteri hizmetleri", "Call customer service for a refund."),
        ("Reservation", "Rezervasyon", "I made a hotel reservation."),
        ("Appointment", "Randevu", "I have a dentist appointment at 4."),
        ("Cancel", "İptal etmek", "We had to cancel the trip."),
        ("Postpone", "Ertelemek", "Let's postpone the meeting to Monday."),
        ("Confirm", "Onaylamak", "Please confirm your booking."),
        ("Remind", "Hatırlatmak", "Remind me to buy bread."),
        ("Communicate", "İletişim kurmak", "We communicate via messaging apps."),
        ("Contact", "İletişime geçmek", "Contact me if you need anything."),
        ("Reach", "Ulaşmak", "I couldn't reach him by phone."),
        ("Connect", "Bağlanmak", "The call finally connected."),
        ("Disconnect", "Bağlantıyı kesmek", "The line disconnected suddenly."),
        ("Missed call", "Cevapsız arama", "I have three missed calls."),
        ("Incoming call", "Gelen arama", "Answer the incoming call."),
        ("Outgoing call", "Giden arama", "Check your outgoing call log."),
        ("Silent mode", "Sessiz mod", "Put your phone on silent mode."),
        ("Vibrate", "Titreşim", "My phone is on vibrate."),
        ("Speakerphone", "Hoparlör", "Switch to speakerphone so everyone hears."),
        ("Headphones", "Kulaklık", "I use headphones on the bus."),
        ("Charger", "Şarj aleti", "Did you pack your charger?"),
        ("Battery", "Batarya, pil", "Charge the battery overnight."),
        ("Signal", "Sinyal", "There is no signal in the tunnel."),
        ("Wrong number", "Yanlış numara", "Sorry, I dialed the wrong number."),
        ("Memo", "Not, kısa mesaj", "Write a quick memo for the team."),
        ("Request", "Talep, rica etmek", "We received your support request."),
        ("Complaint", "Şikâyet", "File a complaint about the delay."),
        ("Urgent", "Acil", "This is an urgent message."),
        ("Repeat", "Tekrarlamak", "Could you repeat your name, please?"),
        ("Spell", "Harf harf kodlamak", "Can you spell your surname?"),
        ("Keep in touch", "İletişimde kalmak", "Let's keep in touch after graduation."),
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
        ("Log in / Sign in", "Giriş yapmak", "Log in with your student account."),
        ("Log out / Sign out", "Çıkış yapmak", "Always log out on shared computers."),
        ("Account", "Hesap", "Create a new account to save progress."),
        ("Profile", "Profil", "Update your profile picture."),
        ("Username", "Kullanıcı adı", "Choose a unique username."),
        ("Privacy", "Gizlilik", "Check your privacy settings regularly."),
        ("Security", "Güvenlik", "Two-factor security protects your data."),
        ("Safe / Secure", "Güvenli", "Use a secure HTTPS website."),
        ("Unsafe / Risky", "Güvensiz, riskli", "Clicking unknown links is risky."),
        ("Virus", "Virüs", "A virus can slow down your PC."),
        ("Malware", "Zararlı yazılım", "Block malware with trusted tools."),
        ("Antivirus", "Antivirüs", "Run an antivirus scan weekly."),
        ("Firewall", "Güvenlik duvarı", "The firewall blocks unauthorized access."),
        ("Hacker", "Bilgisayar korsanı", "Strong passwords stop hackers."),
        ("Cyberbullying", "Siber zorbalık", "Report cyberbullying immediately."),
        ("Scam / Fraud", "Dolandırıcılık", "Be careful of online scams."),
        ("Phishing", "Oltalama (kimlik avı)", "Phishing emails ask for your PIN."),
        ("Spam", "İstenmeyen posta", "Mark junk messages as spam."),
        ("Link / URL", "Bağlantı, adres", "Copy the link and paste it here."),
        ("Website", "Web sitesi", "This website has great practice tests."),
        ("Homepage", "Ana sayfa", "Set this page as your homepage."),
        ("Bookmark", "Yer imi", "Bookmark the dictionary site."),
        ("History", "Geçmiş", "Clear your browser history."),
        ("Cookie", "Çerez", "Accept or reject site cookies."),
        ("Tab", "Sekme", "Open the article in a new tab."),
        ("Refresh / Reload", "Yenilemek", "Reload the page if it freezes."),
        ("Scroll", "Kaydırmak", "Scroll down to see the results."),
        ("Click", "Tıklamak", "Click the submit button."),
        ("Save", "Kaydetmek", "Save your work before closing."),
        ("Share", "Paylaşmak", "Share the quiz link with your class."),
        ("Post", "Paylaşım, göndermek", "She posted a photo from the trip."),
        ("Follow", "Takip etmek", "Follow educational channels."),
        ("Unfollow", "Takibi bırakmak", "Unfollow accounts that spam."),
        ("Subscribe", "Abone olmak", "Subscribe to get new video alerts."),
        ("Notification", "Bildirim", "Mute notifications during study time."),
        ("Update", "Güncellemek, güncelleme", "Install the latest app update."),
        ("Install", "Yüklemek, kurmak", "Install the extension from the store."),
        ("Cloud storage", "Bulut depolama", "Keep backups in cloud storage."),
        ("Backup", "Yedeklemek, yedek", "Make a backup of your files."),
    ],
}

# ======================
# VERİTABANI (SQLite)
# ======================
DB_NAME = "mylexibox.db"


def get_conn():
    return sqlite3.connect(DB_NAME, check_same_thread=False)


def init_db():
    conn = get_conn()
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS users (nickname TEXT PRIMARY KEY, score INTEGER DEFAULT 0)")
    c.execute(
        """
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
        """
    )
    conn.commit()
    conn.close()


init_db()


def get_or_create_user(nickname):
    clean = nickname.strip()
    conn = get_conn()
    c = conn.cursor()
    c.execute("INSERT OR IGNORE INTO users (nickname, score) VALUES (?, 0)", (clean,))
    c.execute("SELECT score FROM users WHERE nickname=?", (clean,))
    row = c.fetchone()
    conn.commit()
    conn.close()
    return row[0] if row else 0


def add_score(nickname, points):
    conn = get_conn()
    c = conn.cursor()
    c.execute("UPDATE users SET score = score + ? WHERE nickname=?", (points, nickname))
    conn.commit()
    conn.close()


def get_leaderboard():
    conn = get_conn()
    c = conn.cursor()
    c.execute("SELECT nickname, score FROM users ORDER BY score DESC LIMIT 15")
    rows = c.fetchall()
    conn.close()
    return rows


def add_custom_word(nickname, word, meaning, example=""):
    conn = get_conn()
    c = conn.cursor()
    c.execute(
        """
        INSERT INTO user_vocab (nickname, word, meaning, example)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(nickname, word) DO UPDATE SET
            meaning = excluded.meaning,
            example = excluded.example
        """,
        (nickname, word.strip(), meaning.strip(), example.strip()),
    )
    conn.commit()
    conn.close()


def get_custom_words(nickname):
    conn = get_conn()
    c = conn.cursor()
    c.execute(
        "SELECT word, meaning, example, level, wrong_count FROM user_vocab WHERE nickname=? ORDER BY id DESC",
        (nickname,),
    )
    rows = c.fetchall()
    conn.close()
    return rows


def delete_custom_word(nickname, word):
    conn = get_conn()
    c = conn.cursor()
    c.execute("DELETE FROM user_vocab WHERE nickname=? AND word=?", (nickname, word))
    conn.commit()
    conn.close()


def update_custom_word_stats(nickname, word, correct):
    conn = get_conn()
    c = conn.cursor()
    col = "level = level + 1" if correct else "wrong_count = wrong_count + 1"
    c.execute(f"UPDATE user_vocab SET {col} WHERE nickname=? AND word=?", (nickname, word))
    conn.commit()
    conn.close()


def normalize_entries(entries):
    normalized = []
    for item in entries:
        word = str(item[0]).strip()
        meaning = str(item[1]).strip()
        example = str(item[2]).strip() if len(item) > 2 and item[2] else ""
        if word and meaning:
            normalized.append((word, meaning, example))
    return normalized


# ======================
# SESSION STATE
# ======================
defaults = {
    "nickname": None,
    "active_tab": "ÜNİTE",
    "selected_unit": list(UNIT_VOCAB.keys())[0],
    "card_index": 0,
    "card_flipped": False,
    "quiz": None,
    "answered": False,
    "quiz_source": None,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ======================
# GİRİŞ EKRANI
# ======================
if st.session_state.nickname is None:
    st.markdown(
        """
        <div class="mlx-header" style="justify-content:center; flex-direction:column; padding:32px;">
            <div class="mlx-brand" style="font-size:2.5rem;">
                <span class="mlx-icon">📦</span> MyLexiBox
            </div>
            <div style="color:#e0e7ff; font-size:1.05rem;">8. Sınıf İngilizce Oyunlaştırılmış Kelime Platformu</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    _, mid, _ = st.columns([1, 2, 1])
    with mid:
        nick_input = st.text_input("Takma Adını (Nickname) Gir:", placeholder="Örn: Tolga_8A, Ece_Pro...")
        if st.button("🚀 OYUNA BAŞLA", use_container_width=True):
            if len(nick_input.strip()) >= 2:
                st.session_state.nickname = nick_input.strip()
                get_or_create_user(st.session_state.nickname)
                st.rerun()
            else:
                st.warning("En az 2 karakterli bir takma ad gir!")
    st.stop()

# ======================
# ÜST BAR & MENÜ
# ======================
current_score = get_or_create_user(st.session_state.nickname)

st.markdown(
    f"""
    <div class="mlx-header">
        <div class="mlx-brand"><span class="mlx-icon">📦</span> MyLexiBox</div>
        <div class="mlx-badges">
            <div class="mlx-user">👤 {st.session_state.nickname}</div>
            <div class="mlx-score">💎 {current_score} PUAN</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

tabs = ["ÜNİTE", "KARTLAR", "KELİMELERİM", "QUIZ", "LİDERLİK"]
icons = {"ÜNİTE": "📚", "KARTLAR": "🃏", "KELİMELERİM": "✍️", "QUIZ": "🚀", "LİDERLİK": "🏆"}
cols = st.columns([1, 1, 1, 1, 1, 0.7])
for idx, tab in enumerate(tabs):
    prefix = "▸ " if st.session_state.active_tab == tab else ""
    if cols[idx].button(f"{prefix}{icons[tab]} {tab}", key=f"nav_{tab}", use_container_width=True):
        st.session_state.active_tab = tab
        st.rerun()
if cols[5].button("🚪 Çıkış", key="nav_exit", use_container_width=True):
    st.session_state.nickname = None
    st.session_state.quiz = None
    st.session_state.answered = False
    st.rerun()

st.write("")

# ======================
# 1. ÜNİTE LİSTESİ
# ======================
if st.session_state.active_tab == "ÜNİTE
