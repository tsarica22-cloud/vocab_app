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
# 8. SINIF ÜNİTE KELİMELERİ (TEK STANDART FORMAT)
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
