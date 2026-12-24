import React, { useState, useEffect, useMemo } from "react";
import {
  Layers,
  Zap,
  PlusCircle,
  Rocket,
  Trophy,
  Star,
  User,
  Search,
  ChevronLeft,
  ChevronRight,
  RotateCw,
  CheckCircle2,
  RefreshCw,
  Trash2,
  Sparkles,
  BookOpen,
  LogOut,
  Volume2,
  Award,
  X,
  Flame,
} from "lucide-react";

// ==========================================
// 8. SINIF MEB MÜFREDATI KELİME VERİTABANI
// ==========================================
const UNITS_DATA = {
  1: {
    title: "Friendship",
    trTitle: "1. Ünite: Arkadaşlık",
    color: "from-teal-400 to-emerald-500",
    words: [
      { en: "Buddy / Mate", tr: "Kanka, yakın arkadaş", ex: "He is my best buddy at school." },
      { en: "Count on", tr: "Güvenmek", ex: "I always count on my best friend." },
      { en: "Back up", tr: "Desteklemek", ex: "True friends always back each other up." },
      { en: "Get on well with", tr: "İyi anlaşmak", ex: "I get on well with all my classmates." },
      { en: "Laid-back", tr: "Rahat, umursamaz", ex: "He is a very laid-back person." },
      { en: "Selfish", tr: "Bencil", ex: "Don't be selfish, share your notes." },
      { en: "Stubborn", tr: "İnatçı", ex: "My brother is stubborn; he never changes his mind." },
      { en: "Reliable", tr: "Güvenilir", ex: "Ali is a reliable friend." },
      { en: "Jealous", tr: "Kıskanç", ex: "She is jealous of her sister's success." },
      { en: "Loyal", tr: "Sadık, vefalı", ex: "Dogs are very loyal animals." },
      { en: "Generous", tr: "Cömert", ex: "My uncle is very generous to us." },
      { en: "Honest", tr: "Dürüst", ex: "Always be honest with your friends." },
      { en: "Helpful", tr: "Yardımsever", ex: "Our teacher is kind and helpful." },
      { en: "Accept", tr: "Kabul etmek", ex: "I accept your invitation with pleasure." },
      { en: "Refuse", tr: "Reddetmek", ex: "She refused the offer because she was busy." },
      { en: "Slumber party", tr: "Pijama partisi", ex: "We are having a slumber party tonight." },
      { en: "Supportive", tr: "Destekleyici", ex: "She has a very supportive family." },
      { en: "Understanding", tr: "Anlayışlı", ex: "Thank you for being so understanding." },
      { en: "Arrogant", tr: "Kibirli", ex: "Nobody likes arrogant people." },
      { en: "Sneaky", tr: "Sinsi", ex: "Watch out, he can be sneaky." },
      { en: "Bad-tempered", tr: "Asabi, huysuz", ex: "He is bad-tempered in the mornings." },
      { en: "Tactless", tr: "Patavatsız", ex: "It was a tactless comment." },
      { en: "Keep a secret", tr: "Sır saklamak", ex: "Can you keep a secret?" },
      { en: "Apologize", tr: "Özür dilemek", ex: "You should apologize for being late." },
      { en: "Forgive", tr: "Affetmek", ex: "Please forgive me, it was a mistake." },
      { en: "Invitation", tr: "Davetiye, davet", ex: "Thanks for the birthday invitation." },
      { en: "Attend", tr: "Katılmak", ex: "Will you attend the school reunion?" },
      { en: "Reunion", tr: "Buluşma, toplanma", ex: "We have a class reunion on Sunday." },
      { en: "Beverage", tr: "İçecek", ex: "What kind of beverages do you like?" },
      { en: "Excuse", tr: "Bahane, mazeret", ex: "Stop making excuses and study!" },
      { en: "Have in common", tr: "Ortak noktası olmak", ex: "We have a lot in common." },
      { en: "Hang out", tr: "Takılmak, gezmek", ex: "Let's hang out at the mall." },
      { en: "Come over", tr: "Uğramak, eve gelmek", ex: "Why don't you come over tonight?" },
      { en: "Pessimistic", tr: "Karamsar", ex: "Don't be so pessimistic about the exam." },
      { en: "Optimistic", tr: "İyimser", ex: "She is always optimistic and cheerful." },
    ],
  },
  2: {
    title: "Teen Life",
    trTitle: "2. Ünite: Gençlerin Yaşamı",
    color: "from-purple-400 to-indigo-500",
    words: [
      { en: "Fond of", tr: "Düşkün olmak, sevmek", ex: "I am fond of listening to rock music." },
      { en: "Can't stand", tr: "Katlanamamak", ex: "I can't stand loud noises." },
      { en: "Ridiculous", tr: "Saçma, gülünç", ex: "That idea sounds ridiculous to me." },
      { en: "Unbearable", tr: "Dayanılmaz", ex: "The traffic in the city is unbearable." },
      { en: "Trendy", tr: "Modaya uygun", ex: "She always wears trendy clothes." },
      { en: "Impressive", tr: "Etkileyici", ex: "The concert was really impressive." },
      { en: "Serious", tr: "Ciddi", ex: "Our teacher looks serious, but he is kind." },
      { en: "Casual", tr: "Günlük (kıyafet)", ex: "I prefer casual clothes like jeans." },
      { en: "Keen on", tr: "Meraklı olmak", ex: "He is keen on playing chess." },
      { en: "Crazy about", tr: "Delisi olmak", ex: "My friends are crazy about sci-fi movies." },
      { en: "Detest", tr: "Nefret etmek", ex: "I detest waking up early on weekends." },
      { en: "Prefer", tr: "Tercih etmek", ex: "I prefer tea to coffee." },
      { en: "Leisure time", tr: "Boş zaman", ex: "What do you do in your leisure time?" },
      { en: "Snob", tr: "Züppe, ukala", ex: "He acts like a snob sometimes." },
      { en: "Terrific", tr: "Harika, müthiş", ex: "That was a terrific performance!" },
      { en: "Awesome", tr: "Muhteşem", ex: "You did an awesome job today." },
      { en: "Energetic", tr: "Enerjik", ex: "Pop music makes me feel energetic." },
      { en: "Harmonic", tr: "Uyumlu, ahenkli", ex: "The guitar melody is very harmonic." },
      { en: "Outdated", tr: "Modası geçmiş", ex: "That phone model is outdated now." },
      { en: "Exhibition", tr: "Sergi", ex: "We visited a modern art exhibition." },
      { en: "Trekking", tr: "Doğa yürüyüşü", ex: "We love going trekking in the forest." },
      { en: "Camping", tr: "Kamp yapma", ex: "Camping under the stars is relaxing." },
      { en: "Fascinating", tr: "Büyüleyici", ex: "The view from the mountain is fascinating." },
      { en: "Outfit", tr: "Kıyafet, kombin", ex: "I love your new outfit!" },
      { en: "Genre", tr: "Tür (müzik/film)", ex: "What is your favorite music genre?" },
      { en: "Lyrics", tr: "Şarkı sözleri", ex: "I know all the lyrics of this song." },
      { en: "Audience", tr: "Seyirci, dinleyici", ex: "The audience applauded loudly." },
      { en: "Schedule", tr: "Program, takvim", ex: "I have a busy schedule this week." },
      { en: "Routine", tr: "Rutin, alışkanlık", ex: "Reading before bed is my daily routine." },
      { en: "Teenager", tr: "Genç, ergen", ex: "Teenagers love using technology." },
    ],
  },
  3: {
    title: "In the Kitchen",
    trTitle: "3. Ünite: Mutfakta",
    color: "from-orange-400 to-rose-500",
    words: [
      { en: "Boil", tr: "Haşlamak, kaynatmak", ex: "Boil the eggs for 8 minutes." },
      { en: "Chop", tr: "Doğramak", ex: "Chop the onions into small pieces." },
      { en: "Mix", tr: "Karıştırmak", ex: "Mix the flour, sugar, and milk." },
      { en: "Slice", tr: "Dilimlemek", ex: "Slice the bread thinly." },
      { en: "Ingredients", tr: "Malzemeler", ex: "What are the ingredients of this soup?" },
      { en: "Delicious", tr: "Lezzetli", ex: "This cake is really delicious!" },
      { en: "Salty", tr: "Tuzlu", ex: "The soup is too salty." },
      { en: "Sour", tr: "Ekşi", ex: "Lemons taste very sour." },
      { en: "Bake", tr: "Fırında pişirmek", ex: "Bake the cake at 180 degrees." },
      { en: "Roast", tr: "Kavurmak, kızartmak", ex: "We will roast the chicken for dinner." },
      { en: "Grill", tr: "Izgara yapmak", ex: "Dad loves to grill meat in summer." },
      { en: "Fry", tr: "Yağda kızartmak", ex: "Don't fry potatoes in too much oil." },
      { en: "Steam", tr: "Buharda pişirmek", ex: "Steam the broccoli to keep it healthy." },
      { en: "Peel", tr: "Kabuğunu soymak", ex: "Peel the apples before slicing them." },
      { en: "Grate", tr: "Rendelemek", ex: "Grate some cheese on top of the pasta." },
      { en: "Dice", tr: "Küp küp doğramak", ex: "Dice the tomatoes for the salad." },
      { en: "Mash", tr: "Püre yapmak", ex: "Mash the boiled potatoes with butter." },
      { en: "Whisk", tr: "Çırpmak", ex: "Whisk the eggs and sugar together." },
      { en: "Knead", tr: "Yoğurmak", ex: "Knead the dough for 10 minutes." },
      { en: "Pour", tr: "Dökmek", ex: "Pour the milk into the bowl." },
      { en: "Sprinkle", tr: "Serpmek", ex: "Sprinkle a pinch of salt." },
      { en: "Melt", tr: "Eritmek", ex: "Melt the butter in a saucepan." },
      { en: "Recipe", tr: "Yemek tarifi", ex: "Can you share your pizza recipe?" },
      { en: "Saucepan", tr: "Saplı tencere", ex: "Put the water in a saucepan." },
      { en: "Frying pan", tr: "Tava", ex: "Heat the oil in a frying pan." },
      { en: "Strainer", tr: "Süzgeç", ex: "Drain the pasta with a strainer." },
      { en: "Dough", tr: "Hamur", ex: "Let the dough rest for an hour." },
      { en: "Spicy", tr: "Acılı, baharatlı", ex: "I enjoy eating spicy food." },
      { en: "Bitter", tr: "Acı (kahve/çikolata)", ex: "Dark chocolate tastes bitter." },
      { en: "Crispy", tr: "Çıtır, gevrek", ex: "The French fries are very crispy." },
    ],
  },
  4: {
    title: "On the Phone",
    trTitle: "4. Ünite: Telefonda",
    color: "from-cyan-400 to-blue-500",
    words: [
      { en: "Hold on", tr: "Beklemek (telefonda)", ex: "Hold on a minute, I'll call him." },
      { en: "Put through", tr: "Bağlamak (telefonda)", ex: "Can you put me through to the manager?" },
      { en: "Available", tr: "Müsait", ex: "Sorry, she isn't available right now." },
      { en: "Hang up", tr: "Telefonu kapatmak", ex: "Don't hang up before I finish." },
      { en: "Leave a message", tr: "Mesaj bırakmak", ex: "Would you like to leave a message?" },
      { en: "Engaged / Busy", tr: "Meşgul (hat)", ex: "The line is engaged at the moment." },
      { en: "Dial", tr: "Numara çevirmek", ex: "Dial 112 in case of an emergency." },
      { en: "Call back", tr: "Geri aramak", ex: "I will call you back later." },
      { en: "Pick up", tr: "Telefonu açmak", ex: "He didn't pick up the phone." },
      { en: "Get back to", tr: "Dönüş yapmak", ex: "I'll get back to you soon." },
      { en: "Switch off", tr: "Kapatmak (cihaz)", ex: "Please switch off your phones in class." },
      { en: "Text message", tr: "Kısa mesaj (SMS)", ex: "She sent me a text message." },
      { en: "Extension", tr: "Dâhili hat", ex: "Dial extension 405 for support." },
      { en: "Reservation", tr: "Rezervasyon", ex: "I'd like to make a reservation." },
      { en: "Appointment", tr: "Randevu", ex: "I have a dentist appointment at 3 PM." },
      { en: "Cancel", tr: "İptal etmek", ex: "We had to cancel the meeting." },
      { en: "Confirm", tr: "Onaylamak", ex: "Please confirm your flight ticket." },
      { en: "Communicate", tr: "İletişim kurmak", ex: "We communicate via email." },
      { en: "Contact", tr: "İletişime geçmek", ex: "Feel free to contact me anytime." },
      { en: "Missed call", tr: "Cevapsız arama", ex: "You have three missed calls." },
      { en: "Speakerphone", tr: "Hoparlör", ex: "Put the phone on speakerphone." },
      { en: "Memo", tr: "Kısa not", ex: "I left a memo on your desk." },
      { en: "Urgent", tr: "Acil", ex: "This is an urgent phone call." },
      { en: "Keep in touch", tr: "İletişimde kalmak", ex: "Let's keep in touch after graduation." },
      { en: "Wrong number", tr: "Yanlış numara", ex: "Sorry, you dialed the wrong number." },
      { en: "Repeat", tr: "Tekrarlamak", ex: "Could you repeat that, please?" },
      { en: "Spell", tr: "Harf harf kodlamak", ex: "How do you spell your surname?" },
      { en: "Voicemail", tr: "Sesli mesaj", ex: "Leave a voicemail after the beep." },
      { en: "Landline", tr: "Sabit hat", ex: "We don't use a landline anymore." },
      { en: "Customer service", tr: "Müşteri hizmetleri", ex: "Call customer service for help." },
    ],
  },
  5: {
    title: "The Internet",
    trTitle: "5. Ünite: İnternet",
    color: "from-violet-400 to-fuchsia-500",
    words: [
      { en: "Attachment", tr: "Ek dosya (e-posta)", ex: "Don't forget to add the attachment." },
      { en: "Browse", tr: "Göz atmak, gezinmek", ex: "I browse social media in the evenings." },
      { en: "Comment", tr: "Yorum yapmak", ex: "She left a nice comment under my photo." },
      { en: "Confirm", tr: "Onaylamak, doğrulamak", ex: "Please confirm your email address." },
      { en: "Connection", tr: "Bağlantı", ex: "We have a slow internet connection today." },
      { en: "Delete / Remove", tr: "Silmek, kaldırmak", ex: "He deleted his old account last week." },
      { en: "Download", tr: "İndirmek", ex: "I downloaded the study guide as a PDF." },
      { en: "Upload", tr: "Yüklemek", ex: "They uploaded the video to YouTube." },
      { en: "Password", tr: "Şifre", ex: "Never share your password with anyone." },
      { en: "Sign up / Register", tr: "Kayıt olmak", ex: "You need to sign up before the quiz." },
      { en: "Log in / Sign in", tr: "Giriş yapmak", ex: "Log in with your username." },
      { en: "Log out", tr: "Çıkış yapmak", ex: "Always log out on shared computers." },
      { en: "Search engine", tr: "Arama motoru", ex: "Which search engine do you use?" },
      { en: "Social media", tr: "Sosyal medya", ex: "Be careful on social media." },
      { en: "Web browser", tr: "İnternet tarayıcısı", ex: "Open the link in your web browser." },
      { en: "Account", tr: "Hesap", ex: "I created a new account yesterday." },
      { en: "Privacy", tr: "Gizlilik", ex: "Check your privacy settings regularly." },
      { en: "Security", tr: "Güvenlik", ex: "Online security is very important." },
      { en: "Cyberbullying", tr: "Siber zorbalık", ex: "Say no to cyberbullying!" },
      { en: "Scam / Fraud", tr: "Dolandırıcılık", ex: "Don't trust online scam emails." },
      { en: "Phishing", tr: "Kimlik avı", ex: "Watch out for phishing links." },
      { en: "Spam", tr: "İstenmeyen posta", ex: "My spam folder is full today." },
      { en: "Bookmark", tr: "Yer imi", ex: "Bookmark this site for later." },
      { en: "Refresh", tr: "Yenilemek", ex: "Refresh the page if it freezes." },
      { en: "Subscribe", tr: "Abone olmak", ex: "Subscribe to our English channel." },
      { en: "Notification", tr: "Bildirim", ex: "Turn off notifications while studying." },
      { en: "Update", tr: "Güncellemek", ex: "Update the app to the latest version." },
      { en: "Cloud storage", tr: "Bulut depolama", ex: "Save your photos in cloud storage." },
      { en: "Offline", tr: "Çevrimdışı", ex: "The game works offline too." },
      { en: "Reliable source", tr: "Güvenilir kaynak", ex: "Use a reliable source for homework." },
    ],
  },
};

const SAMPLE_LEADERBOARD = [
  { name: "Zeynep_8A", score: 485, streak: 12 },
  { name: "Ege_LGS", score: 410, streak: 9 },
  { name: "MelisKaya", score: 340, streak: 7 },
  { name: "Arda_2026", score: 265, streak: 5 },
  { name: "ElifNur", score: 190, streak: 4 },
];

// ==========================================
// KONFETİ PARÇACIK BİLEŞENİ
// ==========================================
function ConfettiBurst({ active }) {
  if (!active) return null;
  const particles = Array.from({ length: 24 }, (_, i) => {
    const angle = (i / 24) * 360;
    const distance = 60 + Math.random() * 90;
    const x = Math.cos((angle * Math.PI) / 180) * distance;
    const y = Math.sin((angle * Math.PI) / 180) * distance;
    const colors = ["#2dd4bf", "#a855f7", "#f43f5e", "#facc15", "#38bdf8", "#4ade80"];
    const color = colors[i % colors.length];
    return { id: i, x, y, color, size: 6 + Math.random() * 7 };
  });

  return (
    <div className="pointer-events-none fixed inset-0 z-50 flex items-center justify-center overflow-hidden">
      {particles.map((p) => (
        <span
          key={p.id}
          className="absolute rounded-full animate-burst"
          style={{
            width: `${p.size}px`,
            height: `${p.size}px`,
            backgroundColor: p.color,
            "--tx": `${p.x}px`,
            "--ty": `${p.y}px`,
            boxShadow: `0 0 10px ${p.color}`,
          }}
        />
      ))}
    </div>
  );
}

// ==========================================
// ANA UYGULAMA
// ==========================================
export default function App() {
  const [nickname, setNickname] = useState(() => localStorage.getItem("mylexibox_nick") || "");
  const [showNickModal, setShowNickModal] = useState(() => !localStorage.getItem("mylexibox_nick"));
  const [nickInput, setNickInput] = useState("");
  const [score, setScore] = useState(() => Number(localStorage.getItem("mylexibox_score") || 0));
  const [streak, setStreak] = useState(() => Number(localStorage.getItem("mylexibox_streak") || 0));
  const [customWords, setCustomWords] = useState(() => {
    try {
      return JSON.parse(localStorage.getItem("mylexibox_custom") || "[]");
    } catch {
      return [];
    }
  });

  const [activeTab, setActiveTab] = useState("uniteler"); // uniteler | kartlar | kelimelerim | quiz | liderlik
  const [selectedUnit, setSelectedUnit] = useState(1);
  const [searchQuery, setSearchQuery] = useState("");
  const [scorePop, setScorePop] = useState(null);
  const [confetti, setConfetti] = useState(false);

  // Flashcard state
  const [cardIndex, setCardIndex] = useState(0);
  const [isFlipped, setIsFlipped] = useState(false);

  // Custom word form
  const [newEn, setNewEn] = useState("");
  const [newTr, setNewTr] = useState("");
  const [newEx, setNewEx] = useState("");

  // Quiz state
  const [quizSource, setQuizSource] = useState("1"); // "custom" or "1".."5"
  const [quizQuestion, setQuizQuestion] = useState(null);
  const [selectedOption, setSelectedOption] = useState(null);
  const [quizAnswered, setQuizAnswered] = useState(false);

  // Persistence
  useEffect(() => {
    if (nickname) localStorage.setItem("mylexibox_nick", nickname);
  }, [nickname]);
  useEffect(() => {
    localStorage.setItem("mylexibox_score", String(score));
  }, [score]);
  useEffect(() => {
    localStorage.setItem("mylexibox_streak", String(streak));
  }, [streak]);
  useEffect(() => {
    localStorage.setItem("mylexibox_custom", JSON.stringify(customWords));
  }, [customWords]);

  const awardPoints = (pts, celebrate = false) => {
    setScore((prev) => prev + pts);
    setScorePop(`+${pts} Puan!`);
    if (celebrate) {
      setConfetti(true);
      setTimeout(() => setConfetti(false), 850);
    }
    setTimeout(() => setScorePop(null), 1200);
  };

  const handleSaveNickname = (e) => {
    e.preventDefault();
    const cleaned = nickInput.trim();
    if (cleaned.length >= 2) {
      setNickname(cleaned);
      setShowNickModal(false);
      setNickInput("");
    }
  };

  const speakWord = (text) => {
    if ("speechSynthesis" in window) {
      window.speechSynthesis.cancel();
      const utter = new SpeechSynthesisUtterance(text);
      utter.lang = "en-US";
      utter.rate = 0.9;
      window.speechSynthesis.speak(utter);
    }
  };

  // Filtered words for ÜNİTELER view
  const unitWordsFiltered = useMemo(() => {
    const list = UNITS_DATA[selectedUnit]?.words || [];
    if (!searchQuery.trim()) return list;
    const q = searchQuery.toLowerCase();
    return list.filter(
      (w) => w.en.toLowerCase().includes(q) || w.tr.toLowerCase().includes(q)
    );
  }, [selectedUnit, searchQuery]);

  // Quiz generator
  const generateQuestion = (sourceKey) => {
    const pool =
      sourceKey === "custom"
        ? customWords
        : UNITS_DATA[Number(sourceKey)]?.words || [];
    if (pool.length < 4) {
      setQuizQuestion(null);
      return;
    }
    const target = pool[Math.floor(Math.random() * pool.length)];
    const wrongPool = pool
      .map((w) => w.tr)
      .filter((tr, idx, arr) => tr !== target.tr && arr.indexOf(tr) === idx);
    const shuffledWrongs = wrongPool.sort(() => 0.5 - Math.random()).slice(0, 3);
    const options = [target.tr, ...shuffledWrongs].sort(() => 0.5 - Math.random());
    setQuizQuestion({ ...target, options });
    setSelectedOption(null);
    setQuizAnswered(false);
  };

  useEffect(() => {
    if (activeTab === "quiz") {
      generateQuestion(quizSource);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [activeTab, quizSource]);

  const handleQuizAnswer = (opt) => {
    if (quizAnswered || !quizQuestion) return;
    setSelectedOption(opt);
    setQuizAnswered(true);
    const isCorrect = opt === quizQuestion.tr;
    if (isCorrect) {
      setStreak((s) => s + 1);
      awardPoints(15, true);
    } else {
      setStreak(0);
    }
    if (quizSource === "custom") {
      setCustomWords((prev) =>
        prev.map((w) =>
          w.en === quizQuestion.en
            ? {
                ...w,
                correct: (w.correct || 0) + (isCorrect ? 1 : 0),
                wrong: (w.wrong || 0) + (isCorrect ? 0 : 1),
              }
            : w
        )
      );
    }
  };

  const handleAddCustomWord = (e) => {
    e.preventDefault();
    if (!newEn.trim() || !newTr.trim()) return;
    setCustomWords((prev) => [
      {
        id: Date.now(),
        en: newEn.trim(),
        tr: newTr.trim(),
        ex: newEx.trim(),
        correct: 0,
        wrong: 0,
      },
      ...prev,
    ]);
    setNewEn("");
    setNewTr("");
    setNewEx("");
    awardPoints(5, false);
  };

  const deleteCustomWord = (id) => {
    setCustomWords((prev) => prev.filter((w) => w.id !== id));
  };

  // Leaderboard combined
  const leaderboard = useMemo(() => {
    const me = {
      name: nickname || "Öğrenci",
      score,
      streak,
      isMe: true,
    };
    return [...SAMPLE_LEADERBOARD.map((s) => ({ ...s, isMe: false })), me].sort(
      (a, b) => b.score - a.score
    );
  }, [nickname, score, streak]);

  const currentCardList = UNITS_DATA[selectedUnit]?.words || [];
  const currentCard = currentCardList[cardIndex % currentCardList.length];

  const navItems = [
    { id: "uniteler", label: "ÜNİTELER", icon: Layers, color: "from-violet-500 to-purple-600" },
    { id: "kartlar", label: "KARTLAR", icon: Zap, color: "from-teal-400 to-cyan-500" },
    { id: "kelimelerim", label: "KELİMELERİM", icon: PlusCircle, color: "from-emerald-400 to-teal-500" },
    { id: "quiz", label: "QUIZ", icon: Rocket, color: "from-fuchsia-500 to-rose-500" },
    { id: "liderlik", label: "LİDERLİK", icon: Trophy, color: "from-amber-400 to-orange-500" },
  ];

  return (
    <div className="min-h-screen bg-[#0f172a] text-white font-sans selection:bg-teal-400 selection:text-slate-900 pb-12">
      {/* ÖZEL CSS ANİMASYONLARI */}
      <style>{`
        @keyframes floatSlow {
          0%, 100% { transform: translateY(0px); }
          50% { transform: translateY(-4px); }
        }
        @keyframes pulseGlow {
          0%, 100% { box-shadow: 0 0 12px rgba(45, 212, 191, 0.4); }
          50% { box-shadow: 0 0 24px rgba(45, 212, 191, 0.85); }
        }
        @keyframes popUp {
          0% { transform: translateY(10px) scale(0.8); opacity: 0; }
          30% { transform: translateY(-10px) scale(1.15); opacity: 1; }
          100% { transform: translateY(-38px) scale(1); opacity: 0; }
        }
        @keyframes burst {
          0% { transform: translate(0, 0) scale(1); opacity: 1; }
          100% { transform: translate(var(--tx), var(--ty)) scale(0.1); opacity: 0; }
        }
        .animate-float { animation: floatSlow 3s ease-in-out infinite; }
        .animate-glow { animation: pulseGlow 2.4s ease-in-out infinite; }
        .animate-popup { animation: popUp 1.2s ease-out forwards; }
        .animate-burst { animation: burst 0.8s cubic-bezier(0.16, 1, 0.3, 1) forwards; }
        .perspective-1000 { perspective: 1000px; }
        .transform-style-3d { transform-style: preserve-3d; }
        .backface-hidden { backface-visibility: hidden; }
        .rotate-y-180 { transform: rotateY(180deg); }
      `}</style>

      <ConfettiBurst active={confetti} />

      {/* PUAN POP-UP BİLDİRİMİ */}
      {scorePop && (
        <div className="fixed top-20 right-6 z-50 pointer-events-none">
          <div className="animate-popup bg-gradient-to-r from-amber-400 to-yellow-300 text-slate-900 font-black px-4 py-1.5 rounded-full shadow-lg flex items-center gap-1.5">
            <Sparkles className="w-4 h-4" />
            {scorePop}
          </div>
        </div>
      )}

      {/* NICKNAME GİRİŞ MODALI */}
      {showNickModal && (
        <div className="fixed inset-0 z-50 bg-slate-950/80 backdrop-blur-md flex items-center justify-center p-4">
          <form
            onSubmit={handleSaveNickname}
            className="w-full max-w-sm bg-gradient-to-b from-[#1e293b] to-[#0f172a] border-2 border-purple-500/60 rounded-3xl p-6 shadow-2xl shadow-purple-900/50 text-center"
          >
            <div className="w-16 h-16 mx-auto mb-4 rounded-2xl bg-gradient-to-tr from-violet-600 to-teal-400 flex items-center justify-center shadow-lg animate-float">
              <Sparkles className="w-8 h-8 text-white" />
            </div>
            <h2 className="text-2xl font-black tracking-tight bg-gradient-to-r from-teal-300 via-white to-purple-300 bg-clip-text text-transparent">
              MyLexiBox'a Hoş Geldin!
            </h2>
            <p className="text-slate-300 text-sm mt-1 mb-5">
              8. Sınıf İngilizce ünite kelimelerini fethetmeye hazır mısın? Takma adını gir ve başla!
            </p>
            <input
              type="text"
              value={nickInput}
              onChange={(e) => setNickInput(e.target.value)}
              placeholder="Örn: Tolga Sarıca, Ege_8A..."
              className="w-full px-4 py-3 rounded-xl bg-slate-900 border border-slate-700 focus:border-teal-400 focus:outline-none focus:ring-2 focus:ring-teal-400/30 text-white placeholder-slate-500 mb-4 font-semibold"
              autoFocus
            />
            <button
              type="submit"
              className="w-full py-3 rounded-xl bg-gradient-to-r from-violet-600 via-purple-600 to-teal-500 font-black text-white shadow-lg shadow-purple-700/40 hover:scale-[1.02] active:scale-[0.98] transition-all"
            >
              Macerayı Başlat 🚀
            </button>
          </form>
        </div>
      )}

      {/* ÜST HEADER (ELEKTRİK MOR GRADIENT) */}
      <header className="sticky top-0 z-40 bg-gradient-to-r from-[#5b21b6] via-[#7c3aed] to-[#4f46e5] shadow-lg shadow-purple-950/60 border-b border-white/15">
        <div className="max-w-4xl mx-auto px-3 sm:px-5 py-3 flex items-center justify-between gap-2">
          {/* LOGO */}
          <div className="flex items-center gap-2 shrink-0">
            <div className="w-9 h-9 sm:w-10 sm:h-10 rounded-xl bg-slate-950/30 border border-white/25 flex items-center justify-center shadow-inner animate-float">
              <span className="text-xl sm:text-2xl">📦</span>
            </div>
            <div>
              <h1 className="text-lg sm:text-xl font-black italic tracking-tight text-white drop-shadow-[0_2px_8px_rgba(255,255,255,0.35)] leading-none">
                MyLexi<span className="text-teal-300">Box</span>
              </h1>
              <span className="text-[10px] font-bold tracking-widest uppercase text-purple-200/90">
                8. SINIF PRO
              </span>
            </div>
          </div>

          {/* KULLANICI & PUAN ROZETLERİ */}
          <div className="flex items-center gap-2">
            <button
              onClick={() => {
                setNickInput(nickname);
                setShowNickModal(true);
              }}
              className="hidden sm:flex items-center gap-1.5 bg-white/15 hover:bg-white/25 border border-white/20 px-3 py-1.5 rounded-xl text-xs font-bold transition-all"
              title="Takma Adı Değiştir"
            >
              <User className="w-3.5 h-3.5 text-teal-300" />
              <span className="max-w-[110px] truncate">{nickname || "Öğrenci"}</span>
            </button>

            <div className="flex items-center gap-1.5 bg-slate-950/40 border border-amber-300/40 px-2.5 sm:px-3 py-1.5 rounded-xl shadow-inner">
              <Star className="w-4 h-4 text-amber-300 fill-amber-300 animate-pulse" />
              <span className="text-xs sm:text-sm font-black text-amber-200">{score}</span>
            </div>

            <div className="flex items-center gap-1 bg-slate-950/40 border border-rose-400/40 px-2 py-1.5 rounded-xl">
              <Flame className="w-3.5 h-3.5 text-rose-400 fill-rose-400" />
              <span className="text-xs font-black text-rose-200">{streak}</span>
            </div>
          </div>
        </div>
      </header>

      {/* ANA İÇERİK KONTEYNERİ */}
      <main className="max-w-4xl mx-auto px-3 sm:px-5 pt-4">
        {/* PILL NAVİGASYON BARI (ELTQUIZ TARZI) */}
        <nav className="bg-[#0b1120]/95 border border-slate-700/80 rounded-2xl p-1.5 mb-5 shadow-xl shadow-black/40 grid grid-cols-5 gap-1.5">
          {navItems.map((item) => {
            const Icon = item.icon;
            const active = activeTab === item.id;
            return (
              <button
                key={item.id}
                onClick={() => setActiveTab(item.id)}
                className={`group relative flex flex-col items-center justify-center py-2.5 px-1 rounded-xl transition-all duration-200 ${
                  active
                    ? `bg-gradient-to-b ${item.color} text-white shadow-lg border border-white/30 scale-[1.03]`
                    : "bg-[#162033] text-slate-400 hover:text-white hover:bg-[#1e2c44] border border-transparent"
                }`}
              >
                <Icon
                  className={`w-5 h-5 sm:w-6 sm:h-6 mb-1 transition-transform duration-200 ${
                    active ? "scale-110 animate-float" : "group-hover:scale-110"
                  }`}
                />
                <span className="text-[9px] sm:text-[11px] font-black tracking-wide leading-none text-center">
                  {item.label}
                </span>
              </button>
            );
          })}
        </nav>

        {/* ==========================================
            1. SEKME: ÜNİTELER (ELTQUIZ KELİME LİSTESİ)
            ========================================== */}
        {activeTab === "uniteler" && (
          <div className="space-y-4">
            {/* Ünite Seçici Kutu */}
            <section className="bg-[#21333d] border border-teal-500/20 rounded-2xl p-4 shadow-xl">
              <div className="flex items-center justify-between mb-3">
                <div className="flex items-center gap-2">
                  <BookOpen className="w-4 h-4 text-teal-400" />
                  <span className="text-xs font-extrabold tracking-widest uppercase text-teal-300">
                    8. Sınıf Üniteleri
                  </span>
                </div>
                <span className="text-[11px] font-bold bg-slate-900/60 text-slate-300 px-2.5 py-1 rounded-lg">
                  MEB Müfredatı
                </span>
              </div>

              <div className="grid grid-cols-5 gap-2 sm:gap-3">
                {[1, 2, 3, 4, 5].map((u) => {
                  const selected = selectedUnit === u;
                  const count = UNITS_DATA[u].words.length;
                  return (
                    <button
                      key={u}
                      onClick={() => {
                        setSelectedUnit(u);
                        setCardIndex(0);
                        setIsFlipped(false);
                      }}
                      className={`relative flex flex-col items-center justify-center rounded-xl py-2.5 sm:py-3.5 font-black transition-all duration-200 ${
                        selected
                          ? "bg-gradient-to-b from-teal-400 to-cyan-500 text-slate-950 scale-105 shadow-[0_0_20px_rgba(45,212,191,0.55)] border-2 border-white"
                          : "bg-[#16232b] text-white hover:bg-[#1d2e38] border border-slate-700"
                      }`}
                    >
                      <span className="text-lg sm:text-2xl leading-none">{u}</span>
                      <span
                        className={`text-[10px] sm:text-xs font-bold mt-1 ${
                          selected ? "text-slate-900" : "text-teal-400"
                        }`}
                      >
                        {count}
                      </span>
                    </button>
                  );
                })}
              </div>
            </section>

            {/* Kelime Listesi Paneli */}
            <section className="bg-[#1b2b34] border border-slate-700/80 rounded-2xl p-4 shadow-xl">
              <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 mb-4">
                <div>
                  <h2 className="text-base sm:text-lg font-black text-teal-300 uppercase tracking-wide">
                    {UNITS_DATA[selectedUnit].trTitle}
                  </h2>
                  <p className="text-xs text-slate-400 font-semibold">
                    {unitWordsFiltered.length} önemli kelime listeleniyor
                  </p>
                </div>

                {/* Hızlı Aksiyon Butonları */}
                <div className="flex flex-wrap items-center gap-2">
                  <button
                    onClick={() => {
                      setQuizSource(String(selectedUnit));
                      setActiveTab("quiz");
                    }}
                    className="flex items-center gap-1.5 bg-gradient-to-r from-violet-600 to-purple-500 hover:from-violet-500 hover:to-purple-400 text-white text-xs font-extrabold px-3.5 py-2 rounded-xl shadow-md shadow-purple-900/40 active:scale-95 transition-all"
                  >
                    <Rocket className="w-3.5 h-3.5" />
                    Quiz Başlat
                  </button>
                  <button
                    onClick={() => setActiveTab("kelimelerim")}
                    className="flex items-center gap-1.5 bg-gradient-to-r from-teal-500 to-cyan-500 hover:from-teal-400 hover:to-cyan-400 text-slate-950 text-xs font-extrabold px-3.5 py-2 rounded-xl shadow-md shadow-teal-900/40 active:scale-95 transition-all"
                  >
                    <PlusCircle className="w-3.5 h-3.5" />
                    Kendi Kelimem
                  </button>
                </div>
              </div>

              {/* Arama Çubuğu */}
              <div className="relative mb-4">
                <Search className="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
                <input
                  type="text"
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  placeholder="İngilizce veya Türkçe kelime ara..."
                  className="w-full pl-10 pr-4 py-2.5 rounded-xl bg-[#111c23] border border-slate-700 focus:border-teal-400 focus:outline-none text-sm text-white placeholder-slate-500"
                />
              </div>

              {/* 2 Sütunlu Kompakt Kelime Kartları */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                {unitWordsFiltered.map((word, idx) => (
                  <div
                    key={idx}
                    onClick={() => speakWord(word.en)}
                    className="group cursor-pointer flex items-center bg-[#122029] hover:bg-[#172b37] border border-slate-700/70 hover:border-teal-400/60 rounded-xl px-3 py-2.5 transition-all duration-150"
                    title="Telaffuzu dinlemek için tıkla"
                  >
                    <div className="w-[46%] pr-2 flex items-center justify-between gap-1">
                      <span className="text-xs sm:text-sm font-extrabold text-teal-400 truncate">
                        {word.en}
                      </span>
                      <Volume2 className="w-3.5 h-3.5 text-slate-500 group-hover:text-teal-300 shrink-0" />
                    </div>
                    <div className="h-5 w-[1px] bg-slate-600/60 mx-2 shrink-0" />
                    <span className="w-[52%] text-xs sm:text-sm font-medium text-slate-100 truncate">
                      {word.tr}
                    </span>
                  </div>
                ))}
              </div>
            </section>
          </div>
        )}

        {/* ==========================================
            2. SEKME: KARTLAR (3D FLIP FLASHCARDS)
            ========================================== */}
        {activeTab === "kartlar" && currentCard && (
          <div className="max-w-xl mx-auto space-y-4">
            <div className="flex items-center justify-between bg-[#1b2b34] border border-slate-700 rounded-2xl px-4 py-3">
              <div>
                <h2 className="text-sm sm:text-base font-black text-teal-300">
                  {UNITS_DATA[selectedUnit].trTitle}
                </h2>
                <span className="text-xs text-slate-400 font-semibold">
                  Kart {cardIndex + 1} / {currentCardList.length}
                </span>
              </div>
              <select
                value={selectedUnit}
                onChange={(e) => {
                  setSelectedUnit(Number(e.target.value));
                  setCardIndex(0);
                  setIsFlipped(false);
                }}
                className="bg-slate-900 border border-slate-600 text-white text-xs font-bold rounded-xl px-3 py-2 focus:border-teal-400 focus:outline-none"
              >
                {[1, 2, 3, 4, 5].map((u) => (
                  <option key={u} value={u}>
                    Ünite {u}: {UNITS_DATA[u].title}
                  </option>
                ))}
              </select>
            </div>

            {/* 3D Çevrilebilir Kart */}
            <div
              className="perspective-1000 h-64 sm:h-72 cursor-pointer"
              onClick={() => setIsFlipped((f) => !f)}
            >
              <div
                className={`relative w-full h-full transition-transform duration-500 transform-style-3d ${
                  isFlipped ? "rotate-y-180" : ""
                }`}
              >
                {/* Ön Yüz */}
                <div className="absolute inset-0 backface-hidden rounded-3xl bg-gradient-to-br from-violet-600 via-purple-600 to-indigo-700 border-2 border-purple-300/40 shadow-[0_15px_35px_rgba(124,58,237,0.45)] flex flex-col items-center justify-center p-6 text-center">
                  <span className="text-[11px] font-black tracking-widest uppercase bg-white/15 px-3 py-1 rounded-full mb-4">
                    İngilizce
                  </span>
                  <h3 className="text-3xl sm:text-4xl font-black text-white drop-shadow mb-3">
                    {currentCard.en}
                  </h3>
                  <button
                    type="button"
                    onClick={(e) => {
                      e.stopPropagation();
                      speakWord(currentCard.en);
                    }}
                    className="flex items-center gap-1.5 text-xs font-bold bg-white/20 hover:bg-white/30 px-3 py-1.5 rounded-full transition-all"
                  >
                    <Volume2 className="w-4 h-4" /> Dinle
                  </button>
                  <p className="text-xs text-purple-200/80 mt-5 font-medium">
                    Anlamını görmek için karta dokun ✨
                  </p>
                </div>

                {/* Arka Yüz */}
                <div className="absolute inset-0 backface-hidden rotate-y-180 rounded-3xl bg-gradient-to-br from-teal-500 via-emerald-500 to-cyan-600 border-2 border-teal-200/50 shadow-[0_15px_35px_rgba(20,184,166,0.45)] flex flex-col items-center justify-center p-6 text-center">
                  <span className="text-[11px] font-black tracking-widest uppercase bg-slate-950/25 px-3 py-1 rounded-full mb-4">
                    Türkçe Anlamı
                  </span>
                  <h3 className="text-2xl sm:text-3xl font-black text-white drop-shadow mb-3">
                    {currentCard.tr}
                  </h3>
                  {currentCard.ex && (
                    <p className="text-sm sm:text-base italic bg-slate-950/20 px-4 py-2 rounded-xl text-teal-50">
                      “{currentCard.ex}”
                    </p>
                  )}
                </div>
              </div>
            </div>

            {/* Kart Kontrolleri */}
            <div className="grid grid-cols-3 gap-2.5">
              <button
                onClick={() => {
                  setCardIndex((i) => (i - 1 + currentCardList.length) % currentCardList.length);
                  setIsFlipped(false);
                }}
                className="flex items-center justify-center gap-1 py-3 rounded-xl bg-[#1b2b34] hover:bg-[#243945] border border-slate-600 font-bold text-sm active:scale-95 transition-all"
              >
                <ChevronLeft className="w-4 h-4" /> Önceki
              </button>
              <button
                onClick={() => setIsFlipped((f) => !f)}
                className="flex items-center justify-center gap-1.5 py-3 rounded-xl bg-gradient-to-r from-violet-600 to-purple-500 font-black text-sm shadow-lg shadow-purple-900/40 active:scale-95 transition-all"
              >
                <RotateCw className="w-4 h-4" /> Çevir
              </button>
              <button
                onClick={() => {
                  setCardIndex((i) => (i + 1) % currentCardList.length);
                  setIsFlipped(false);
                }}
                className="flex items-center justify-center gap-1 py-3 rounded-xl bg-[#1b2b34] hover:bg-[#243945] border border-slate-600 font-bold text-sm active:scale-95 transition-all"
              >
                Sonraki <ChevronRight className="w-4 h-4" />
              </button>
            </div>

            <div className="grid grid-cols-2 gap-3 pt-1">
              <button
                onClick={() => {
                  awardPoints(10, true);
                  setCardIndex((i) => (i + 1) % currentCardList.length);
                  setIsFlipped(false);
                }}
                className="flex items-center justify-center gap-2 py-3.5 rounded-2xl bg-gradient-to-r from-emerald-500 to-teal-500 font-black text-slate-950 shadow-lg shadow-teal-900/40 hover:scale-[1.02] active:scale-95 transition-all"
              >
                <CheckCircle2 className="w-5 h-5" /> Biliyorum! (+10)
              </button>
              <button
                onClick={() => {
                  setCardIndex((i) => (i + 1) % currentCardList.length);
                  setIsFlipped(false);
                }}
                className="flex items-center justify-center gap-2 py-3.5 rounded-2xl bg-gradient-to-r from-rose-500 to-pink-600 font-black text-white shadow-lg shadow-rose-900/40 hover:scale-[1.02] active:scale-95 transition-all"
              >
                <RefreshCw className="w-5 h-5" /> Tekrar Et
              </button>
            </div>
          </div>
        )}

        {/* ==========================================
            3. SEKME: KENDİ KELİMELERİM
            ========================================== */}
        {activeTab === "kelimelerim" && (
          <div className="space-y-4">
            <form
              onSubmit={handleAddCustomWord}
              className="bg-[#1b2b34] border border-teal-500/30 rounded-2xl p-4 sm:p-5 shadow-xl space-y-3"
            >
              <h2 className="text-base sm:text-lg font-black text-teal-300 flex items-center gap-2">
                <PlusCircle className="w-5 h-5" /> Kendi Kelime Kutuna Ekle
              </h2>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                <input
                  type="text"
                  value={newEn}
                  onChange={(e) => setNewEn(e.target.value)}
                  placeholder="İngilizce Kelime (Örn: reliable)"
                  className="px-3.5 py-2.5 rounded-xl bg-[#111c23] border border-slate-700 focus:border-teal-400 focus:outline-none text-sm text-white placeholder-slate-500"
                />
                <input
                  type="text"
                  value={newTr}
                  onChange={(e) => setNewTr(e.target.value)}
                  placeholder="Türkçe Anlamı (Örn: güvenilir)"
                  className="px-3.5 py-2.5 rounded-xl bg-[#111c23] border border-slate-700 focus:border-teal-400 focus:outline-none text-sm text-white placeholder-slate-500"
                />
              </div>
              <input
                type="text"
                value={newEx}
                onChange={(e) => setNewEx(e.target.value)}
                placeholder="Örnek Cümle (İsteğe bağlı)"
                className="w-full px-3.5 py-2.5 rounded-xl bg-[#111c23] border border-slate-700 focus:border-teal-400 focus:outline-none text-sm text-white placeholder-slate-500"
              />
              <button
                type="submit"
                className="w-full py-3 rounded-xl bg-gradient-to-r from-teal-400 to-emerald-500 text-slate-950 font-black text-sm shadow-lg shadow-teal-900/40 hover:scale-[1.01] active:scale-95 transition-all"
              >
                Kelimeyi Kaydet (+5 Puan) ✨
              </button>
            </form>

            <section className="bg-[#1b2b34] border border-slate-700/80 rounded-2xl p-4 shadow-xl">
              <div className="flex items-center justify-between mb-3">
                <h3 className="font-black text-white">Eklediğin Kelimeler ({customWords.length})</h3>
                {customWords.length >= 4 && (
                  <button
                    onClick={() => {
                      setQuizSource("custom");
                      setActiveTab("quiz");
                    }}
                    className="text-xs font-extrabold bg-purple-600 hover:bg-purple-500 px-3 py-1.5 rounded-lg"
                  >
                    Bunlardan Quiz Çöz 🚀
                  </button>
                )}
              </div>

              {customWords.length === 0 ? (
                <p className="text-sm text-slate-400 text-center py-6">
                  Henüz kelime eklemedin. En az 4 kelime eklersen kendi quizini oluşturabilirsin!
                </p>
              ) : (
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                  {customWords.map((w) => (
                    <div
                      key={w.id}
                      className="flex items-center justify-between bg-[#122029] border border-slate-700 rounded-xl px-3.5 py-2.5"
                    >
                      <div className="min-w-0 pr-2">
                        <div className="flex items-center gap-2">
                          <span className="text-sm font-extrabold text-teal-400 truncate">
                            {w.en}
                          </span>
                          <span className="text-slate-500">|</span>
                          <span className="text-sm text-slate-100 truncate">{w.tr}</span>
                        </div>
                        <div className="text-[11px] text-slate-400 mt-0.5">
                          Doğru: {w.correct || 0} • Yanlış: {w.wrong || 0}
                        </div>
                      </div>
                      <button
                        onClick={() => deleteCustomWord(w.id)}
                        className="p-1.5 rounded-lg text-slate-400 hover:text-rose-400 hover:bg-rose-500/10 transition-colors"
                      >
                        <Trash2 className="w-4 h-4" />
                      </button>
                    </div>
                  ))}
                </div>
              )}
            </section>
          </div>
        )}

        {/* ==========================================
            4. SEKME: QUIZ (ROCKET MODE)
            ========================================== */}
        {activeTab === "quiz" && (
          <div className="max-w-xl mx-auto space-y-4">
            <div className="bg-[#1b2b34] border border-slate-700 rounded-2xl p-4 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
              <div className="flex items-center gap-2">
                <Rocket className="w-5 h-5 text-fuchsia-400 animate-float" />
                <span className="font-black text-white">Quiz Kaynağı:</span>
              </div>
              <select
                value={quizSource}
                onChange={(e) => setQuizSource(e.target.value)}
                className="bg-slate-900 border border-purple-500/50 text-white text-xs sm:text-sm font-bold rounded-xl px-3 py-2 focus:outline-none"
              >
                <option value="custom">Kendi Kelimelerim ({customWords.length})</option>
                {[1, 2, 3, 4, 5].map((u) => (
                  <option key={u} value={String(u)}>
                    Ünite {u}: {UNITS_DATA[u].title}
                  </option>
                ))}
              </select>
            </div>

            {!quizQuestion ? (
              <div className="bg-[#1b2b34] border border-amber-400/40 rounded-2xl p-6 text-center">
                <p className="text-amber-300 font-bold mb-3">
                  Bu havuzda quiz başlatmak için en az 4 kelime olmalı!
                </p>
                <button
                  onClick={() => setActiveTab("kelimelerim")}
                  className="bg-teal-500 text-slate-950 font-black px-4 py-2 rounded-xl text-sm"
                >
                  Kelime Ekle ➕
                </button>
              </div>
            ) : (
              <div className="bg-gradient-to-b from-[#1f2f3c] to-[#131f2a] border-2 border-purple-500/40 rounded-3xl p-5 sm:p-6 shadow-2xl">
                <p className="text-center text-xs font-bold uppercase tracking-widest text-purple-300 mb-2">
                  Bu kelimenin Türkçe anlamı nedir?
                </p>
                <div className="text-center py-4 mb-4 rounded-2xl bg-slate-950/50 border border-white/10">
                  <h2 className="text-3xl sm:text-4xl font-black text-teal-300 tracking-tight">
                    {quizQuestion.en}
                  </h2>
                </div>

                <div className="grid grid-cols-1 gap-2.5">
                  {quizQuestion.options.map((opt, idx) => {
                    const isCorrect = opt === quizQuestion.tr;
                    const isPicked = selectedOption === opt;
                    let style =
                      "bg-[#16232f] hover:bg-[#1e3142] border-slate-600/80 text-white";
                    if (quizAnswered) {
                      if (isCorrect) {
                        style =
                          "bg-emerald-500/25 border-emerald-400 text-emerald-200 shadow-[0_0_15px_rgba(52,211,153,0.4)]";
                      } else if (isPicked) {
                        style = "bg-rose-500/25 border-rose-400 text-rose-200";
                      } else {
                        style = "bg-slate-900/50 border-slate-800 text-slate-500";
                      }
                    }

                    return (
                      <button
                        key={idx}
                        onClick={() => handleQuizAnswer(opt)}
                        disabled={quizAnswered}
                        className={`w-full text-left px-4 py-3.5 rounded-2xl border-2 font-bold text-sm sm:text-base transition-all duration-150 active:scale-[0.99] ${style}`}
                      >
                        <span className="inline-block w-6 text-purple-300 font-black">
                          {String.fromCharCode(65 + idx)}.
                        </span>
                        {opt}
                      </button>
                    );
                  })}
                </div>

                {quizAnswered && (
                  <div className="mt-5 flex flex-col sm:flex-row items-center justify-between gap-3 pt-4 border-t border-white/10">
                    <div className="font-black text-sm">
                      {selectedOption === quizQuestion.tr ? (
                        <span className="text-emerald-400">Harika! Doğru Cevap (+15 Puan) 🎉</span>
                      ) : (
                        <span className="text-rose-400">
                          Olmadı 😢 Doğru: {quizQuestion.tr}
                        </span>
                      )}
                    </div>
                    <button
                      onClick={() => generateQuestion(quizSource)}
                      className="w-full sm:w-auto px-6 py-2.5 rounded-xl bg-gradient-to-r from-violet-600 to-fuchsia-500 font-black text-sm shadow-lg active:scale-95 transition-all"
                    >
                      Sonraki Soru ➡️
                    </button>
                  </div>
                )}
              </div>
            )}
          </div>
        )}

        {/* ==========================================
            5. SEKME: LİDERLİK TABLOSU
            ========================================== */}
        {activeTab === "liderlik" && (
          <div className="max-w-xl mx-auto bg-[#1b2b34] border border-slate-700 rounded-3xl p-4 sm:p-5 shadow-xl">
            <div className="flex items-center justify-center gap-2 mb-4">
              <Trophy className="w-6 h-6 text-amber-400 animate-float" />
              <h2 className="text-lg sm:text-xl font-black text-white">
                Sınıf Liderlik Tablosu
              </h2>
            </div>

            <div className="space-y-2.5">
              {leaderboard.map((player, idx) => {
                const medal =
                  idx === 0 ? "🥇" : idx === 1 ? "🥈" : idx === 2 ? "🥉" : `#${idx + 1}`;
                return (
                  <div
                    key={player.name + idx}
                    className={`flex items-center justify-between px-4 py-3 rounded-2xl border transition-all ${
                      player.isMe
                        ? "bg-gradient-to-r from-purple-600/40 to-teal-500/30 border-teal-400 shadow-[0_0_15px_rgba(45,212,191,0.35)]"
                        : "bg-[#122029] border-slate-700/70"
                    }`}
                  >
                    <div className="flex items-center gap-3">
                      <span className="text-lg font-black w-7 text-center">{medal}</span>
                      <div>
                        <div className="font-extrabold text-sm sm:text-base text-white">
                          {player.name}{" "}
                          {player.isMe && (
                            <span className="text-[10px] bg-teal-400 text-slate-950 font-black px-2 py-0.5 rounded-full ml-1">
                              SEN
                            </span>
                          )}
                        </div>
                        <div className="text-[11px] text-slate-400 font-semibold flex items-center gap-1">
                          <Flame className="w-3 h-3 text-rose-400" /> {player.streak} seri
                        </div>
                      </div>
                    </div>
                    <div className="text-right">
                      <span className="text-base sm:text-lg font-black text-amber-300">
                        {player.score}
                      </span>
                      <span className="text-[10px] text-slate-400 block -mt-1 font-bold">
                        PUAN
                      </span>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        )}
      </main>
    </div>
  );
}
