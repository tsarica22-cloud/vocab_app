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
# 8. SINIF HAZIR ÜNİTE KELİMELERİ (HER ÜNİTEDE 100+ KELİME)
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
        ("Dishonest", "Sahtekâr, dürüst olmayan", ""),
        ("Moody", "Huysuz, karamsar", ""),
        ("Bad-tempered", "Asabi, çabuk sinirlenen", ""),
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
        ("Reunion", "Buluşma, yeniden bir araya gelme", ""),
        ("Gathering", "Toplantı, buluşma", ""),
        ("Event", "Etkinlik, olay", ""),
        ("Beverage", "İçecek", ""),
        ("Snack", "Atıştırmalık", ""),
        ("Dessert", "Tatlı", ""),
        ("Main course", "Ana yemek", ""),
        ("Appetizer", "Meze, başlangıç", ""),
        ("Excuse", "Bahane, mazeret", ""),
        ("Reason", "Sebep, neden", ""),
        ("Promise", "Söz vermek", ""),
        ("Lie", "Yalan söylemek", ""),
        ("Betray", "İhanet etmek", ""),
        ("Respect", "Saygı duymak", ""),
        ("Care about", "Önemsemek, değer vermek", ""),
        ("Hang out", "Takılmak, vakit geçirmek", ""),
        ("Come over", "Uğramak, eve gelmek", ""),
        ("Have something in common", "Ortak noktası olmak", ""),
        ("Close friend", "Yakın arkadaş", ""),
        ("Bestie", "En yakın arkadaş", ""),
        ("Classmate", "Sınıf arkadaşı", ""),
        ("Neighbor", "Komşu", ""),
        ("Acquaintance", "Tanıdık", ""),
        ("Friendship", "Arkadaşlık", ""),
        ("Bond", "Bağ", ""),
        ("Conflict", "Çatışma, anlaşmazlık", ""),
        ("Agreement", "Anlaşma, uzlaşma", ""),
        ("Advice", "Tavsiye, öğüt", ""),
        ("Suggest", "Önermek", ""),
        ("Offer", "Teklif etmek", ""),
        ("Appreciate", "Takdir etmek", ""),
        ("Admire", "Hayran olmak", ""),
        ("Envy", "Kıskanmak, imrenmek", ""),
        ("Complain", "Şikâyet etmek", ""),
        ("Gossip", "Dedikodu yapmak", ""),
        ("Cheer up", "Neşelendirmek", ""),
        ("Calm down", "Sakinleşmek", ""),
        ("Miss", "Özlemek", ""),
        ("Separate", "Ayrılmak", ""),
        ("Warm", "Sıcakkanlı", ""),
        ("Sincere", "Samimi", ""),
        ("Patient", "Sabırlı", ""),
        ("Fair", "Adil", ""),
        ("Brave", "Cesur", ""),
        ("Confident", "Kendine güvenli", ""),
        ("Shy", "Utangaç", ""),
        ("Sociable", "Sosyal, girişken", ""),
        ("Outgoing", "Dışa dönük", ""),
        ("Easy-going", "Uyumlu, rahat", ""),
        ("Amusing", "Eğlenceli", ""),
        ("Funny", "Komik", ""),
        ("Charming", "Çekici, hoş", ""),
        ("Dependable", "Güvenilir", ""),
        ("Faithful", "Sadık", ""),
        ("Empathetic", "Empatik", ""),
        ("Encouraging", "Cesaretlendirici", ""),
        ("Forgiving", "Affedici", ""),
        ("True friend", "Gerçek arkadaş", ""),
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
        ("Keen on", "Meraklı olmak, düşkün olmak", ""),
        ("Into", "İlgili olmak, düşkün olmak", ""),
        ("Crazy about", "Delisi olmak, çok sevmek", ""),
        ("Interested in", "İlgilenmek", ""),
        ("Hate", "Nefret etmek", ""),
        ("Detest", "İğrenmek, hiç sevmemek", ""),
        ("Dislike", "Hoşlanmamak", ""),
        ("Prefer", "Tercih etmek", ""),
        ("Enjoy", "Keyif almak", ""),
        ("Hobby", "Hobi", ""),
        ("Leisure time", "Boş zaman", ""),
        ("Routine", "Rutin, alışkanlık", ""),
        ("Lifestyle", "Yaşam tarzı", ""),
        ("Fashionable", "Modaya uygun", ""),
        ("Outdated", "Modası geçmiş", ""),
        ("Stylish", "Şık, tarz", ""),
        ("Formal", "Resmi", ""),
        ("Tight", "Dar", ""),
        ("Loose", "Bol", ""),
        ("Accessory", "Aksesuar", ""),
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
        ("Reading", "Okuma", ""),
        ("Drawing", "Çizim yapma", ""),
        ("Cooking", "Yemek yapma", ""),
        ("Gardening", "Bahçe işleri", ""),
        ("Travel", "Seyahat etmek", ""),
        ("Genre", "Tür (müzik/film)", ""),
        ("Rock music", "Rock müzik", ""),
        ("Pop music", "Pop müzik", ""),
        ("Jazz", "Caz", ""),
        ("Classical music", "Klasik müzik", ""),
        ("Rap / Hip-hop", "Rap / Hip-hop", ""),
        ("Folk music", "Halk müziği", ""),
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
        ("Advice", "Tavsiye", ""),
        ("Opinion", "Fikir, görüş", ""),
        ("Criticism", "Eleştiri", ""),
        ("Review", "İnceleme, değerlendirme", ""),
        ("Ticket", "Bilet", ""),
        ("Audience", "Seyirci", ""),
        ("Stage", "Sahne", ""),
        ("Performance", "Performans", ""),
        ("Album", "Albüm", ""),
        ("Song", "Şarkı", ""),
        ("Lyrics", "Şarkı sözleri", ""),
        ("Instrument", "Enstrüman", ""),
        ("Guitarist", "Gitarist", ""),
        ("Drummer", "Davulcu", ""),
        ("Band", "Müzik grubu", ""),
        ("Schedule", "Program, takvim", ""),
        ("Deadline", "Son teslim tarihi", ""),
        ("Assignment", "Ödev, görev", ""),
        ("Exam", "Sınav", ""),
        ("Success", "Başarı", ""),
        ("Effort", "Çaba, gayret", ""),
        ("Improve", "Geliştirmek", ""),
        ("Practice", "Pratik yapmak", ""),
        ("Habit", "Alışkanlık", ""),
        ("Teenager", "Genç, ergen", ""),
        ("Youth", "Gençlik", ""),
        ("Generation", "Nesil, kuşak", ""),
        ("Culture", "Kültür", ""),
        ("Tradition", "Gelenek", ""),
        ("Modern", "Modern", ""),
        ("Traditional", "Geleneksel", ""),
        ("Local", "Yerel", ""),
        ("Global", "Küresel", ""),
        ("Independent", "Bağımsız", ""),
        ("Responsible", "Sorumlu", ""),
        ("Busy", "Meşgul, yoğun", ""),
        ("Free", "Boş, serbest", ""),
        ("Often", "Sık sık", ""),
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
        ("Roast", "Kavurmak, kızartmak", ""),
        ("Grill", "Izgara yapmak", ""),
        ("Fry", "Kızartmak", ""),
        ("Steam", "Buharda pişirmek", ""),
        ("Peel", "Soymak (kabuk)", ""),
        ("Grate", "Rendelemek", ""),
        ("Dice", "Küp küp doğramak", ""),
        ("Mince", "Kıymak, ince doğramak", ""),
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
        ("Freeze", "Dondurmak", ""),
        ("Defrost / Thaw", "Buzunu çözmek", ""),
        ("Serve", "Servis etmek", ""),
        ("Taste", "Tatmak, lezzet", ""),
        ("Recipe", "Tarif", ""),
        ("Step", "Adım, aşama", ""),
        ("Process", "Süreç, işlem", ""),
        ("Kitchen tool", "Mutfak aleti", ""),
        ("Saucepan", "Saplı tencere", ""),
        ("Pot", "Tencere", ""),
        ("Frying pan", "Tava", ""),
        ("Oven", "Fırın", ""),
        ("Microwave", "Mikrodalga", ""),
        ("Blender", "Blender", ""),
        ("Toaster", "Ekmek kızartma makinesi", ""),
        ("Kettle", "Su ısıtıcısı", ""),
        ("Knife", "Bıçak", ""),
        ("Fork", "Çatal", ""),
        ("Spoon", "Kaşık", ""),
        ("Teaspoon", "Çay kaşığı", ""),
        ("Tablespoon", "Yemek kaşığı", ""),
        ("Bowl", "Kâse", ""),
        ("Plate", "Tabak", ""),
        ("Tray", "Tepsi", ""),
        ("Cutting board", "Kesme tahtası", ""),
        ("Grater", "Rende", ""),
        ("Peeler", "Soyacak", ""),
        ("Strainer", "Süzgeç", ""),
        ("Rolling pin", "Merdane, oklava", ""),
        ("Flour", "Un", ""),
        ("Sugar", "Şeker", ""),
        ("Salt", "Tuz", ""),
        ("Pepper", "Karabiber", ""),
        ("Olive oil", "Zeytinyağı", ""),
        ("Butter", "Tereyağı", ""),
        ("Garlic", "Sarımsak", ""),
        ("Onion", "Soğan", ""),
        ("Parsley", "Maydanoz", ""),
        ("Mint", "Nane", ""),
        ("Basil", "Fesleğen", ""),
        ("Cumin", "Kimyon", ""),
        ("Cinnamon", "Tarçın", ""),
        ("Ginger", "Zencefil", ""),
        ("Vinegar", "Sirke", ""),
        ("Lemon juice", "Limon suyu", ""),
        ("Yeast", "Maya", ""),
        ("Baking powder", "Kabartma tozu", ""),
        ("Dough", "Hamur", ""),
        ("Batter", "Kek/krep hamuru", ""),
        ("Spicy", "Acılı, baharatlı", ""),
        ("Bitter", "Acı (kahve/çikolata)", ""),
        ("Sweet", "Tatlı", ""),
        ("Greasy / Oily", "Yağlı", ""),
        ("Juicy", "Sulu, etli", ""),
        ("Crispy", "Çıtır, gevrek", ""),
        ("Tender", "Yumuşak (et)", ""),
        ("Raw", "Çiğ", ""),
        ("Cooked", "Pişmiş", ""),
        ("Healthy", "Sağlıklı", ""),
        ("Nutritious", "Besleyici", ""),
        ("Traditional dish", "Geleneksel yemek", ""),
        ("Starter", "Başlangıç yemeği", ""),
        ("Side dish", "Garnitür, yan yemek", ""),
        ("Leftover", "Artan yemek", ""),
        ("Portion", "Porsiyon", ""),
        ("Cracker", "Kraker", ""),
        ("Toast", "Tost, kızarmış ekmek", ""),
        ("Soup", "Çorba", ""),
        ("Stew", "Yahni, güveç", ""),
        ("Pastry", "Hamur işi", ""),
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
        ("Get back to", "Dönüş yapmak", ""),
        ("Turn on", "Açmak (cihaz)", ""),
        ("Turn off", "Kapatmak (cihaz)", ""),
        ("Switch off", "Kapatmak", ""),
        ("Text message", "Kısa mesaj (SMS)", ""),
        ("Voice mail", "Sesli mesaj", ""),
        ("Voicemail box", "Sesli mesaj kutusu", ""),
        ("Extension", "Dâhili hat", ""),
        ("Operator", "Santral görevlisi", ""),
        ("Receiver", "Ahize, alıcı", ""),
        ("Landline", "Sabit hat", ""),
        ("Smartphone", "Akıllı telefon", ""),
        ("Caller", "Arayan kişi", ""),
        ("Recipient", "Alıcı", ""),
        ("Customer service", "Müşteri hizmetleri", ""),
        ("Reservation", "Rezervasyon", ""),
        ("Booking", "Rezervasyon, kayıt", ""),
        ("Appointment", "Randevu", ""),
        ("Cancel", "İptal etmek", ""),
        ("Postpone / Delay", "Ertelemek", ""),
        ("Confirm", "Onaylamak", ""),
        ("Remind", "Hatırlatmak", ""),
        ("Reminder", "Hatırlatıcı", ""),
        ("Communicate", "İletişim kurmak", ""),
        ("Communication", "İletişim", ""),
        ("Contact", "İletişime geçmek, kişi", ""),
        ("Reach", "Ulaşmak", ""),
        ("Connect", "Bağlanmak", ""),
        ("Disconnect", "Bağlantıyı kesmek", ""),
        ("Ring", "Çalmak (telefon)", ""),
        ("Missed call", "Cevapsız arama", ""),
        ("Incoming call", "Gelen arama", ""),
        ("Outgoing call", "Giden arama", ""),
        ("Silent mode", "Sessiz mod", ""),
        ("Vibrate", "Titreşim", ""),
        ("Speakerphone", "Hoparlör", ""),
        ("Headphones / Earphones", "Kulaklık", ""),
        ("Charger", "Şarj aleti", ""),
        ("Battery", "Batarya, pil", ""),
        ("Signal", "Sinyal", ""),
        ("Reception", "Çekim gücü, resepsiyon", ""),
        ("Wrong number", "Yanlış numara", ""),
        ("Memo", "Not, kısa mesaj", ""),
        ("Note", "Not", ""),
        ("Details", "Detaylar, ayrıntılar", ""),
        ("Information", "Bilgi", ""),
        ("Request", "Talep, rica etmek", ""),
        ("Complaint", "Şikâyet", ""),
        ("Feedback", "Geri bildirim", ""),
        ("Polite", "Kibar", ""),
        ("Formal", "Resmi", ""),
        ("Informal", "Gayriresmi", ""),
        ("Urgent", "Acil", ""),
        ("Important", "Önemli", ""),
        ("Available time", "Müsait zaman", ""),
        ("Time zone", "Saat dilimi", ""),
        ("International call", "Uluslararası arama", ""),
        ("Local call", "Şehir içi arama", ""),
        ("Area code", "Alan kodu", ""),
        ("Country code", "Ülke kodu", ""),
        ("Directory", "Rehber", ""),
        ("Address book", "Adres defteri", ""),
        ("Instant messaging", "Anlık mesajlaşma", ""),
        ("Video call", "Görüntülü arama", ""),
        ("Conference call", "Konferans görüşmesi", ""),
        ("Broadcast", "Yayın, toplu mesaj", ""),
        ("Forward", "İletmek, yönlendirmek", ""),
        ("Reply", "Yanıtlamak", ""),
        ("Repeat", "Tekrarlamak", ""),
        ("Spell", "Harf harf kodlamak", ""),
        ("Clarify", "Netleştirmek", ""),
        ("Understand", "Anlamak", ""),
        ("Misunderstand", "Yanlış anlamak", ""),
        ("Interrupt", "Sözünü kesmek", ""),
        ("Listen", "Dinlemek", ""),
        ("Speak", "Konuşmak", ""),
        ("Mention", "Bahsetmek", ""),
        ("Explain", "Açıklamak", ""),
        ("Inform", "Bilgilendirmek", ""),
        ("Check", "Kontrol etmek", ""),
        ("Verify", "Doğrulamak", ""),
        ("Sound", "Ses, kulağa gelmek", ""),
        ("Noise", "Gürültü", ""),
        ("Quiet", "Sessiz", ""),
        ("Clear", "Net, açık", ""),
        ("Inaudible", "Duyulamayan", ""),
        ("Hold on a second", "Bir saniye bekle", ""),
        ("Bear with me", "Sabırlı ol, bekle", ""),
        ("Drop a line", "Kısa mesaj/not atmak", ""),
        ("Keep in touch", "İletişimde kalmak", ""),
        ("Stay in touch", "Görüşmek, irtibatta kalmak", ""),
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
        ("Log in / Sign in", "Giriş yapmak", ""),
        ("Log out / Sign out", "Çıkış yapmak", ""),
        ("Account", "Hesap", ""),
        ("Profile", "Profil", ""),
        ("Username", "Kullanıcı adı", ""),
        ("Passcode / PIN", "Güvenlik kodu", ""),
        ("Privacy", "Gizlilik", ""),
        ("Security", "Güvenlik", ""),
        ("Safe / Secure", "Güvenli", ""),
        ("Unsafe / Risky", "Güvensiz, riskli", ""),
        ("Virus", "Virüs", ""),
        ("Malware", "Zararlı yazılım", ""),
        ("Antivirus", "Antivirüs", ""),
        ("Firewall", "Güvenlik duvarı", ""),
        ("Hacker", "Bilgisayar korsanı", ""),
        ("Cyberbullying", "Siber zorbalık", ""),
        ("Scam / Fraud", "Dolandırıcılık", ""),
        ("Phishing", "Oltalama (kimlik avı)", ""),
        ("Spam", "İstenmeyen posta", ""),
        ("Link / URL", "Bağlantı, adres", ""),
        ("Website", "Web sitesi", ""),
        ("Homepage", "Ana sayfa", ""),
        ("Bookmark", "Yer imi, sık kullanılan", ""),
        ("History", "Geçmiş", ""),
        ("Cookie", "Çerez", ""),
        ("Cache", "Önbellek", ""),
        ("Tab", "Sekme", ""),
        ("Window", "Pencere", ""),
        ("Refresh / Reload", "Yenilemek", ""),
        ("Scroll", "Kaydırmak", ""),
        ("Click", "Tıklamak", ""),
        ("Double-click", "Çift tıklamak", ""),
        ("Tap", "Dokunmak", ""),
        ("Swipe", "Kaydırmak (dokunmatik)", ""),
        ("Type", "Yazmak (klavye)", ""),
        ("Copy", "Kopyalamak", ""),
        ("Paste", "Yapıştırmak", ""),
        ("Cut", "Kesmek", ""),
        ("Save", "Kaydetmek", ""),
        ("Share", "Paylaşmak", ""),
        ("Post", "Paylaşım, göndermek", ""),
        ("Like", "Beğenmek", ""),
        ("Dislike", "Beğenmemek", ""),
        ("Follow", "Takip etmek", ""),
        ("Unfollow", "Takibi bırakmak", ""),
        ("Follower", "Takipçi", ""),
        ("Subscribe", "Abone olmak", ""),
        ("Subscriber", "Abone", ""),
        ("Notify", "Bildirmek", ""),
        ("Notification", "Bildirim", ""),
        ("Alert", "Uyarı", ""),
        ("Update", "Güncellemek, güncelleme", ""),
        ("Install", "Yüklemek, kurmak", ""),
        ("Uninstall", "Kaldırmak (uygulama)", ""),
        ("App / Application", "Uygulama", ""),
        ("Software", "Yazılım", ""),
        ("Hardware", "Donanım", ""),
        ("Cloud storage", "Bulut depolama", ""),
        ("Backup", "Yedeklemek, yedek", ""),
        ("File", "Dosya", ""),
        ("Folder", "Klasör", ""),
        ("Format", "Biçim, format", ""),
        ("Size", "Boyut", ""),
        ("Bandwidth", "Bant genişliği", ""),
        ("Speed", "Hız", ""),
        ("Offline", "Çevrimdışı", ""),
        ("Online", "Çevrimiçi", ""),
        ("Wi-Fi", "Kablosuz ağ", ""),
        ("Router", "Yönlendirici, modem", ""),
        ("IP address", "IP adresi", ""),
        ("Domain", "Alan adı", ""),
        ("Server", "Sunucu", ""),
        ("Database", "Veritabanı", ""),
        ("Blog", "Blog", ""),
        ("Vlogger", "Video blog yazarı", ""),
        ("Forum", "Forum", ""),
        ("Podcast", "Sesli yayın", ""),
        ("Stream", "Canlı/çevrimiçi izlemek", ""),
        ("Buffer", "Arabelleğe almak", ""),
        ("Search", "Aramak", ""),
        ("Query", "Sorgu", ""),
        ("Result", "Sonuç", ""),
        ("Source", "Kaynak", ""),
        ("Reliable source", "Güvenilir kaynak", ""),
        ("Fake news", "Sahte haber", ""),
        ("Fact-check", "Doğruluk kontrolü", ""),
        ("Terms of use", "Kullanım koşulları", ""),
    ],
}

# ======================
# VERİTABANI (SQLite)
# ======================
DB_NAME = "mylexibox.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS users (
        nickname TEXT PRIMARY KEY,
        score INTEGER DEFAULT 0
    )
    """)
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
        example_html = f'<div class="card-sub">“{example}”</div>' if example else ""
        st.markdown(f"""
        <div class="flashcard-back">
            <div style="font-size: 0.9rem; opacity: 0.8; margin-bottom: 10px;">TÜRKÇE ANLAMI</div>
            <div class="card-word">{meaning}</div>
            {example_html}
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
