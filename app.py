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
# 8. SINIF ÜNİTE KELİMELERİ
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
    "Unit 6: Adventures": [
        ("Adventure", "Macera", "Hiking in the mountains is a real adventure."),
        ("Extreme sport", "Ekstrem spor", "Paragliding is an extreme sport."),
        ("Amusing", "Eğlenceli", "We had an amusing time at the camp."),
        ("Disappointing", "Hayal kırıklığı yaratan", "The rainy weather was disappointing."),
        ("Safe", "Güvenli", "Always wear a helmet to stay safe."),
        ("Dangerous", "Tehlikeli", "Climbing without ropes is dangerous."),
        ("Fascinating", "Büyüleyici", "Scuba diving reveals fascinating sea life."),
        ("Terrifying", "Korkunç, dehşet verici", "The storm was terrifying."),
        ("Caving", "Mağaracılık", ""),
        ("Kayaking", "Kano yapma", ""),
        ("Rafting", "Rafting", ""),
        ("Paragliding", "Yamaç paraşütü", ""),
        ("Bungee jumping", "Bungee jumping", ""),
        ("Hang-gliding", "Delta kanat uçuşu", ""),
        ("Rock climbing", "Kaya tırmanışı", ""),
        ("Scuba diving", "Tüplü dalış", ""),
        ("Skateboarding", "Kaykay", ""),
        ("Snowboarding", "Snowboard", ""),
        ("Mountain biking", "Dağ bisikleti", ""),
        ("Zip-lining", "Zip-line", ""),
        ("Equipment", "Ekipman", ""),
        ("Helmet", "Kask", ""),
        ("Harness", "Emniyet kemeri / koşum", ""),
        ("Life jacket", "Can yeleği", ""),
        ("Compass", "Pusula", ""),
        ("Torch / Flashlight", "El feneri", ""),
        ("Rucksack", "Sırt çantası", ""),
        ("Tent", "Çadır", ""),
        ("Sleeping bag", "Uyku tulumu", ""),
        ("Challenge", "Meydan okuma, zorluk", ""),
        ("Prefer", "Tercih etmek", ""),
        ("Rather", "Yeğlemek", ""),
        ("Risk", "Risk", ""),
        ("Experience", "Deneyim", ""),
        ("Courage", "Cesaret", ""),
        ("Fear", "Korku", ""),
        ("Adrenaline", "Adrenalin", ""),
        ("Instructor", "Eğitmen", ""),
        ("Rescue", "Kurtarmak", ""),
        ("Injure", "Yaralanmak", ""),
        ("Survive", "Hayatta kalmak", ""),
        ("Peak / Summit", "Zirve", ""),
        ("Cliff", "Uçurum, falez", ""),
        ("Valley", "Vadi", ""),
        ("Trail", "Patika", ""),
        ("Forecast", "Hava tahmini", ""),
        ("Thunderstorm", "Gök gürültülü fırtına", ""),
        ("Record", "Rekor", ""),
        ("Achievement", "Başarı", ""),
        ("Recommend", "Tavsiye etmek", ""),
    ],
    "Unit 7: Tourism": [
        ("Accommodation", "Konaklama", "Book your accommodation early."),
        ("All-inclusive", "Her şey dâhil", "We stayed at an all-inclusive resort."),
        ("Ancient", "Antik, çok eski", "Ephesus is an ancient city."),
        ("Architecture", "Mimari", "Istanbul has unique architecture."),
        ("Attraction", "Gezilecek yer, cazibe", "Topkapi Palace is a major attraction."),
        ("Bed and breakfast", "Oda-kahvaltı", "A bed and breakfast feels cozy."),
        ("Brochure", "Broşür", "Take a travel brochure from the desk."),
        ("Castle", "Kale", "The medieval castle overlooks the bay."),
        ("Climate", "İklim", ""),
        ("Coast", "Sahil, kıyı", ""),
        ("Cruise", "Gemi turu", ""),
        ("Cuisine", "Mutfak kültürü", ""),
        ("Cultural", "Kültürel", ""),
        ("Custom", "Gelenek, görenek", ""),
        ("Destination", "Varış noktası", ""),
        ("Emperor", "İmparator", ""),
        ("Excursion", "Kısa gezi", ""),
        ("Expedition", "Keşif gezisi", ""),
        ("Fare", "Ulaşım ücreti", ""),
        ("Guide", "Rehber", ""),
        ("Heritage", "Miras", ""),
        ("Historic", "Tarihi", ""),
        ("Hostel", "Hostel", ""),
        ("Itinerary", "Gezi planı", ""),
        ("Landmark", "Simge yapı", ""),
        ("Landscape", "Manzara", ""),
        ("Local", "Yerel", ""),
        ("Monument", "Anıt", ""),
        ("Museum", "Müze", ""),
        ("Palace", "Saray", ""),
        ("Passport", "Pasaport", ""),
        ("Resort", "Tatil köyü", ""),
        ("Ruins", "Harabeler", ""),
        ("Sightseeing", "Şehir gezisi", ""),
        ("Souvenir", "Hediyelik eşya", ""),
        ("Temple", "Tapınak", ""),
        ("Tourist", "Turist", ""),
        ("Travel agency", "Seyahat acentesi", ""),
        ("Trip", "Gezi, seyahat", ""),
        ("Vacation / Holiday", "Tatil", ""),
        ("Visa", "Vize", ""),
        ("Voyage", "Uzun yolculuk (deniz)", ""),
        ("Waterfall", "Şelale", ""),
        ("Wildlife", "Yaban hayatı", ""),
        ("Souvenir shop", "Hediyelik eşya dükkanı", ""),
        ("Ticket office", "Bilet gişesi", ""),
        ("Crowded", "Kalabalık", ""),
        ("Magnificent", "Muhteşem", ""),
        ("Welcoming", "Misafirperver", ""),
        ("Budget", "Bütçe", ""),
    ],
    "Unit 8: Chores": [
        ("Chore", "Ev işi", "Everyone shares daily chores."),
        ("Do the laundry", "Çamaşır yıkamak", "I do the laundry on Saturdays."),
        ("Iron the clothes", "Ütü yapmak", "She ironed her school uniform."),
        ("Vacuum the floor", "Süpürmek", "Vacuum the floor before guests arrive."),
        ("Dust the furniture", "Toz almak", "Dust the shelves with a cloth."),
        ("Mop the floor", "Paspas yapmak", "Mop the kitchen floor."),
        ("Wash the dishes", "Bulaşık yıkamak", "It is my turn to wash the dishes."),
        ("Load the dishwasher", "Bulaşık makinesini doldurmak", "Load the dishwasher after dinner."),
        ("Empty the dishwasher", "Makineyi boşaltmak", ""),
        ("Set the table", "Sofrayı kurmak", ""),
        ("Clear the table", "Sofrayı toplamak", ""),
        ("Make the bed", "Yatağı toplamak", ""),
        ("Take out the rubbish", "Çöpü çıkarmak", ""),
        ("Sweep the leaves", "Yaprak süpürmek", ""),
        ("Mow the lawn", "Çim biçmek", ""),
        ("Water the plants", "Bitkileri sulamak", ""),
        ("Feed the pet", "Evcil hayvanı beslemek", ""),
        ("Walk the dog", "Köpeği gezdirmek", ""),
        ("Tidy up", "Toplamak, düzenlemek", ""),
        ("Cook dinner", "Akşam yemeği pişirmek", ""),
        ("Grocery shopping", "Market alışverişi", ""),
        ("Hang out the clothes", "Çamaşır asmak", ""),
        ("Fold the clothes", "Kıyafet katlamak", ""),
        ("Clean the windows", "Camları silmek", ""),
        ("Scrub the sink", "Lavaboyu ovmak", ""),
        ("Wipe the counter", "Tezgâhı silmek", ""),
        ("Take care of", "İlgilenmek, bakmak", ""),
        ("Responsible for", "Sorumlu olmak", ""),
        ("Duty", "Görev, sorumluluk", ""),
        ("Obligation", "Yükümlülük", ""),
        ("Rule", "Kural", ""),
        ("Distribute", "Paylaştırmak", ""),
        ("Share tasks", "İş bölümü yapmak", ""),
        ("Annoying", "Sinir bozucu", ""),
        ("Tiring", "Yorucu", ""),
        ("Necessary", "Gerekli", ""),
        ("In charge of", "Sorumlu", ""),
        ("Permit / Allow", "İzin vermek", ""),
        ("Forbid / Ban", "Yasaklamak", ""),
        ("Complain", "Şikâyet etmek", ""),
        ("Refuse", "Reddetmek", ""),
        ("Approve", "Onaylamak", ""),
        ("Respect", "Saygı duymak", ""),
        ("Neat", "Düzenli, derli toplu", ""),
        ("Messy", "Dağınık", ""),
        ("Detergent", "Deterjan", ""),
        ("Sponge", "Sünger", ""),
        ("Broom", "Süpürge", ""),
        ("Bucket", "Kova", ""),
        ("Chore chart", "İş çizelgesi", ""),
    ],
    "Unit 9: Science": [
        ("Experiment", "Deney", "We did a chemistry experiment."),
        ("Lab / Laboratory", "Laboratuvar", "Wear goggles in the laboratory."),
        ("Invent", "İcat etmek", "Who invented the telephone?"),
        ("Discover", "Keşfetmek", "Marie Curie discovered radium."),
        ("Scientist", "Bilim insanı", "Scientists test hypotheses."),
        ("Research", "Araştırma", "They published new research."),
        ("Result / Outcome", "Sonuç", "Record the experiment results."),
        ("Vaccination", "Aşılama", "Vaccination prevents diseases."),
        ("Microscope", "Mikroskop", ""),
        ("Telescope", "Teleskop", ""),
        ("Gravity", "Yerçekimi", ""),
        ("Orbit", "Yörünge", ""),
        ("Solar system", "Güneş sistemi", ""),
        ("Atom", "Atom", ""),
        ("Molecule", "Molekül", ""),
        ("Element", "Element", ""),
        ("DNA", "DNA", ""),
        ("Cell", "Hücre", ""),
        ("Fossil", "Fosil", ""),
        ("Compass", "Pusula", ""),
        ("Magnet", "Mıknatıs", ""),
        ("Electricity", "Elektrik", ""),
        ("Battery", "Pil, batarya", ""),
        ("Device", "Cihaz", ""),
        ("Prototype", "Prototip", ""),
        ("Patent", "Patent", ""),
        ("Theory", "Teori, kuram", ""),
        ("Hypothesis", "Hipotez", ""),
        ("Observation", "Gözlem", ""),
        ("Data", "Veri", ""),
        ("Graph / Chart", "Grafik", ""),
        ("Proof / Evidence", "Kanıt", ""),
        ("Solve", "Çözmek", ""),
        ("Explore", "Keşfetmek", ""),
        ("Develop", "Geliştirmek", ""),
        ("Operate", "Çalıştırmak, ameliyat etmek", ""),
        ("Examine", "İncelemek", ""),
        ("Measure", "Ölçmek", ""),
        ("Calculate", "Hesaplamak", ""),
        ("Safety goggles", "Koruyucu gözlük", ""),
        ("Test tube", "Deney tüpü", ""),
        ("Flask", "Beher / balon joje", ""),
        ("Bionic", "Biyonik", ""),
        ("Artificial intelligence", "Yapay zekâ", ""),
        ("Robotics", "Robotik", ""),
        ("Spacecraft", "Uzay aracı", ""),
        ("Satellite", "Uydu", ""),
        ("Astronaut", "Astronot", ""),
        ("Launch", "Fırlatmak", ""),
        ("Breakthrough", "Çığır açan buluş", ""),
    ],
    "Unit 10: Natural Forces": [
        ("Disaster", "Felaket", "Climate change increases disaster risks."),
        ("Earthquake", "Deprem", "Practice earthquake drills at school."),
        ("Flood", "Sel, taşkın", "Heavy rain caused a flood."),
        ("Avalanche", "Çığ", "Avalanches threaten skiers."),
        ("Landslide", "Heyelan, toprak kayması", "Mudslides blocked the mountain road."),
        ("Tsunami", "Tsunami", "Coastal sensors warn against tsunamis."),
        ("Volcanic eruption", "Volkanik patlama", "Ash clouds followed the eruption."),
        ("Hurricane / Typhoon", "Kasırga", "Hurricanes bring strong winds."),
        ("Tornado", "Kasırga, hortum", ""),
        ("Drought", "Kuraklık", ""),
        ("Wildfire", "Orman yangını", ""),
        ("Global warming", "Küresel ısınma", ""),
        ("Climate change", "İklim değişikliği", ""),
        ("Deforestation", "Ormansızlaşma", ""),
        ("Erosion", "Erozyon", ""),
        ("Pollution", "Kirlilik", ""),
        ("Air pollution", "Hava kirliliği", ""),
        ("Water shortage", "Su kıtlığı", ""),
        ("Fossil fuel", "Fosil yakıt", ""),
        ("Renewable energy", "Yenilenebilir enerji", ""),
        ("Solar energy", "Güneş enerjisi", ""),
        ("Wind turbine", "Rüzgâr türbini", ""),
        ("Recycle", "Geri dönüştürmek", ""),
        ("Reuse", "Yeniden kullanmak", ""),
        ("Reduce", "Azaltmak", ""),
        ("Conservation", "Koruma", ""),
        ("Ecosystem", "Ekosistem", ""),
        ("Extinction", "Neslin tükenmesi", ""),
        ("Habitat", "Yaşam alanı", ""),
        ("Evacuate", "Tahliye etmek", ""),
        ("Emergency kit", "Acil durum çantası", ""),
        ("First aid", "İlk yardım", ""),
        ("Shelter", "Barınak, sığınak", ""),
        ("Warning / Alert", "Uyarı", ""),
        ("Damage", "Hasar, zarar", ""),
        ("Destroy", "Yok etmek", ""),
        ("Prevent", "Önlemek", ""),
        ("Protect", "Korumak", ""),
        ("Survive", "Hayatta kalmak", ""),
        ("Victim", "Mağdur, kurban", ""),
        ("Rescue team", "Kurtarma ekibi", ""),
        ("Magnitude", "Büyüklük (deprem)", ""),
        ("Aftershock", "Artçı sarsıntı", ""),
        ("Lava", "Lav", ""),
        ("Ash", "Kül", ""),
        ("Lightning", "Yıldırım", ""),
        ("Hail", "Dolu", ""),
        ("Heatwave", "Sıcak hava dalgası", ""),
        ("Carbon footprint", "Karbon ayak izi", ""),
        ("Precaution", "Önlem", ""),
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
if st.session_state.active_tab == "ÜNİTE":
    unit_names = list(UNIT_VOCAB.keys())
    u_cols = st.columns(len(unit_names))
    for i, uname in enumerate(unit_names):
        short_num = uname.split(":")[0].replace("Unit ", "")
        marker = "⚡ " if st.session_state.selected_unit == uname else ""
        if u_cols[i].button(f"{marker}{short_num}. ÜNİTE ({len(UNIT_VOCAB[uname])})", key=f"unit_{i}", use_container_width=True):
            st.session_state.selected_unit = uname
            st.session_state.card_index = 0
            st.session_state.card_flipped = False
            st.rerun()

    st.markdown(f"### ⚡ 8. SINIF — {st.session_state.selected_unit.upper()}")
    search_q = st.text_input("🔍 Kelime Ara:", placeholder="İngilizce veya Türkçe yaz...")

    words_list = UNIT_VOCAB[st.session_state.selected_unit]
    if search_q.strip():
        q_low = search_q.strip().lower()
        words_list = [w for w in words_list if q_low in w[0].lower() or q_low in w[1].lower()]

    col_a, col_b = st.columns(2)
    for idx, (en, tr, _) in enumerate(words_list):
        target = col_a if idx % 2 == 0 else col_b
        target.markdown(
            f'<div class="mlx-row"><span class="mlx-en">{en}</span><span class="mlx-tr">{tr}</span></div>',
            unsafe_allow_html=True,
        )

# ======================
# 2. KARTLAR
# ======================
elif st.session_state.active_tab == "KARTLAR":
    unit_names = list(UNIT_VOCAB.keys())
    selected_unit = st.selectbox("Ünite Seç:", unit_names, index=unit_names.index(st.session_state.selected_unit))
    if selected_unit != st.session_state.selected_unit:
        st.session_state.selected_unit = selected_unit
        st.session_state.card_index = 0
        st.session_state.card_flipped = False

    cards = UNIT_VOCAB[selected_unit]
    word, meaning, example = cards[st.session_state.card_index % len(cards)]
    st.progress((st.session_state.card_index + 1) / len(cards), text=f"Kart {st.session_state.card_index + 1} / {len(cards)}")

    if not st.session_state.card_flipped:
        st.markdown(
            f'<div class="mlx-card-front"><div class="mlx-sub">İNGİLİZCE</div><div class="mlx-word">{word}</div><div class="mlx-sub">Anlamını görmek için kartı çevir!</div></div>',
            unsafe_allow_html=True,
        )
    else:
        ex_html = f'<div class="mlx-sub">“{example}”</div>' if example else ""
        st.markdown(
            f'<div class="mlx-card-back"><div class="mlx-sub">TÜRKÇE ANLAMI</div><div class="mlx-word">{meaning}</div>{ex_html}</div>',
            unsafe_allow_html=True,
        )

    c1, c2, c3 = st.columns(3)
    if c1.button("⬅️ Önceki", use_container_width=True):
        st.session_state.card_index = (st.session_state.card_index - 1) % len(cards)
        st.session_state.card_flipped = False
        st.rerun()
    if c2.button("🔄 Kartı Çevir", use_container_width=True):
        st.session_state.card_flipped = not st.session_state.card_flipped
        st.rerun()
    if c3.button("Sonraki ➡️", use_container_width=True):
        st.session_state.card_index = (st.session_state.card_index + 1) % len(cards)
        st.session_state.card_flipped = False
        st.rerun()

    k1, k2 = st.columns(2)
    if k1.button("✅ Biliyorum! (+10 Puan)", use_container_width=True):
        add_score(st.session_state.nickname, 10)
        st.toast("Süpersin! +10 Puan 🎉")
        st.session_state.card_index = (st.session_state.card_index + 1) % len(cards)
        st.session_state.card_flipped = False
        st.rerun()
    if k2.button("🔁 Tekrar Etmeliyim", use_container_width=True):
        st.session_state.card_index = (st.session_state.card_index + 1) % len(cards)
        st.session_state.card_flipped = False
        st.rerun()

# ======================
# 3. KENDİ KELİMELERİM
# ======================
elif st.session_state.active_tab == "KELİMELERİM":
    st.markdown("### ✍️ Kendi Kelime Kutum")
    with st.form("add_word_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        w = c1.text_input("İngilizce Kelime:", placeholder="Örn: reliable")
        m = c2.text_input("Türkçe Anlamı:", placeholder="Örn: güvenilir")
        ex = st.text_input("Örnek Cümle (İsteğe Bağlı):", placeholder="Örn: Ali is a reliable friend.")
        if st.form_submit_button("➕ Kelimeyi Ekle", use_container_width=True):
            if w.strip() and m.strip():
                add_custom_word(st.session_state.nickname, w, m, ex)
                st.success(f"**{w.strip()}** eklendi! ✔")
                st.rerun()
            else:
                st.warning("Lütfen hem kelimeyi hem Türkçe anlamını gir.")

    my_words = get_custom_words(st.session_state.nickname)
    if my_words:
        for idx, (word, meaning, example, level, wrongs) in enumerate(my_words):
            col_txt, col_del = st.columns([7, 1])
            col_txt.markdown(
                f'<div class="mlx-row"><span class="mlx-en">{word}</span><span class="mlx-tr">{meaning} <small style="color:#94a3b8;">(D:{level} | Y:{wrongs})</small></span></div>',
                unsafe_allow_html=True,
            )
            if col_del.button("🗑️", key=f"del_{idx}_{word}"):
                delete_custom_word(st.session_state.nickname, word)
                st.rerun()
    else:
        st.info("Henüz kendi kelimeni eklemedin. Quiz için en az 4 kelime ekle.")

# ======================
# 4. QUIZ
# ======================
elif st.session_state.active_tab == "QUIZ":
    st.markdown("### 🚀 MyLexiBox Quiz Zamanı")
    source_options = ["Kendi Kelimelerim"] + list(UNIT_VOCAB.keys())
    selected_source = st.selectbox("Quiz Kaynağı:", source_options)

    if st.session_state.quiz_source != selected_source:
        st.session_state.quiz = None
        st.session_state.answered = False
        st.session_state.quiz_source = selected_source

    if selected_source == "Kendi Kelimelerim":
        word_pool = [(r[0], r[1]) for r in get_custom_words(st.session_state.nickname)]
        is_custom = True
    else:
        word_pool = [(w, m) for w, m, _ in UNIT_VOCAB[selected_source]]
        is_custom = False

    if len(word_pool) < 4:
        st.warning("Quiz başlatmak için bu havuzda en az **4 kelime** olmalı!")
    else:
        if st.session_state.quiz is None:
            q = random.choice(word_pool)
            correct_meaning = q[1]
            all_meanings = list({item[1] for item in word_pool})
            wrong_options = [m for m in all_meanings if m != correct_meaning]
            sampled_wrongs = random.sample(wrong_options, min(3, len(wrong_options)))
            options = [correct_meaning] + sampled_wrongs
            random.shuffle(options)
            st.session_state.quiz = {"word": q[0], "correct": correct_meaning, "options": options}
            st.session_state.answered = False

        quiz = st.session_state.quiz
        st.markdown(f"<h2 style='color:#22d3ee; text-align:center;'>👉 {quiz['word']}</h2>", unsafe_allow_html=True)
        user_choice = st.radio(
            "Doğru Türkçe anlamı seç:",
            quiz["options"],
            index=None,
            disabled=st.session_state.answered,
            key="quiz_choice",
        )

        b1, b2 = st.columns(2)
        if b1.button("✅ Cevabı Kontrol Et", disabled=st.session_state.answered, use_container_width=True):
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
        if b2.button("Sonraki Soru ➡️", use_container_width=True):
            st.session_state.quiz = None
            st.session_state.answered = False
            st.rerun()

# ======================
# 5. LİDERLİK TABLOSU
# ======================
elif st.session_state.active_tab == "LİDERLİK":
    st.markdown("### 🏆 Sınıf Liderlik Tablosu")
    leaders = get_leaderboard()
    if leaders:
        for rank, (nick, score) in enumerate(leaders, start=1):
            medal = "🥇" if rank == 1 else "🥈" if rank == 2 else "🥉" if rank == 3 else f"#{rank}"
            tag = " (Sen)" if nick == st.session_state.nickname else ""
            border_color = "#facc15" if rank == 1 else "#22d3ee"
            st.markdown(
                f'<div class="mlx-row" style="border-left-color:{border_color};"><span class="mlx-en">{medal} {nick}{tag}</span><span class="mlx-tr"><strong>{score} Puan</strong></span></div>',
                unsafe_allow_html=True,
            )
    else:
        st.info("Henüz puan kazanan yok. İlk sırayı sen kap!")
