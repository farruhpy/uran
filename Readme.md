📘 README.md — Boshlang‘ich Versiya

# 🤖 URAN – Universal Retrieval-Augmented AI for Uzbek Developers
 URAN - (Universal Retrieval-Augmented Network)

URAN — bu O‘zbekistondagi dasturchilar uchun yaratilgan ochiq manbali AI yordamchi chatbot bo‘lib, sizga o‘z loyihangizga ovozli yoki matnli sun’iy intellekt funksiyasini oson integratsiya qilish imkonini beradi.

---

## 🚀 Xususiyatlari

- 🧠 RAG (Retrieval-Augmented Generation) asosida muloqot
- 🎤 Real-time voice chat (STT + LLM + TTS)
- 💬 CLI orqali matnli muloqot
- 🌐 Azure OpenAI + HuggingFace model integratsiyasi
- 🌍 O‘zbek, rus va ingliz tillarini qo‘llab-quvvatlaydi
- 🔁 Flexible konfiguratsiya va sozlanmalar
- 📦 Oson integratsiya uchun modulli tuzilma

---

## 🧱 Loyihaning tuzilmasi
```
uran/
├── uran/ # Asosiy modul (chatbot, config, tts, stt)
│ ├── chatbot.py
│ ├── config.py
│ ├── stt.py
│ ├── tts.py
│ └── system_instruction.txt
│
├── cli/ # Terminal interfeyslari
│ ├── voice_chat.py
│ └── text_chat.py
│
├── data/ # RAG uchun matnlar
│ └── example.txt
│
├── logs/ # Suhbat loglari
├── .env.template # Sozlamalar namunasi
├── requirements.txt # Kerakli kutubxonalar ro‘yxati
├── README.md # Ushbu hujjat
└── LICENSE # Litsenziya (MIT/Apache)
```

---

## ⚙️ Boshlang‘ich sozlash

1. Repozitoriyani klon qiling:
```bash
git clone https://github.com/farruhpy/uran.git
cd uran

    Kutubxonalarni o‘rnating:

pip install -r requirements.txt

    .env fayl yarating .env.template asosida:

cp .env.template .env

👉 API kalitlar va sozlamalarni to‘ldiring.
🧪 Ishga tushirish
🔹 Text chat (CLI):

python uran/cli/text_chat.py

🔹 Voice chat:

python uran/cli/voice_chat.py

📎 Texnologiyalar

    LangChain

    Azure OpenAI API

    HuggingFace Embeddings

    Chroma DB (RAG vektorlash)

    Aisha STT (O‘zbek tilini tushunuvchi)

    Edge TTS (Microsoft Speech synthesis)

    Python 3.10+

🤝 Hissa qo‘shish

Pull requestlar ochiq! Yangi STT, TTS provayderlar qo‘shing, interfeyslar ishlab chiqing yoki xatolarni tuzating.
📄 Litsenziya

MIT License. Bepul foydalaning, modifikatsiya qiling, va tarqating.
