# URAN – Universal Retrieval-Augmented AI for Uzbek Developers

**URAN** — bu O‘zbekiston dasturchilari uchun ochiq manbali sun’iy intellekt yordamchi tizimi bo‘lib, foydalanuvchiga matn va ovoz orqali real vaqt rejimida chatbot bilan muloqot qilish imkonini beradi.
---

## Xususiyatlari

- Retrieval-Augmented Generation (RAG) asosida kontekstli muloqot
- Real-time voice chat: nutqni matnga (STT), AI javob, va matndan nutqqa (TTS)
- Azure OpenAI yoki Gemini (Google) kabi LLM provayderlarini qo‘llab-quvvatlaydi
- Aisha STT (pullik) yoki Google STT (bepul) tanlovi
- LM Studio orqali lokal LLM integratsiyasi
- O‘zbek, rus va ingliz tillari uchun tayyor
- CLI orqali tekstli yoki ovozli muloqot imkoniyati
- Hissa qo‘shish uchun qulay modul tuzilmasi

---

## Loyihaning Tuzilmasi

```plaintext
uran/
├── uran/                # Asosiy modul (chatbot, config, tts, stt)
│   ├── chatbot.py       # LLM logikasi
│   ├── config.py        # Sozlamalar
│   ├── stt.py           # Nutqni matnga aylantirish (STT)
│   ├── tts.py           # Matndan nutqqa (TTS)
│   └── system_instruction.txt
│
├── cli/                 # Komandali interfeys
│   ├── voice_chat.py
│   └── text_chat.py
│
├── data/                # RAG uchun matn hujjatlari
│   └── example.txt
│
├── logs/                # Suhbatlar arxivi
├── .env.template        # Sozlamalar namunasi
├── requirements.txt     # Kutubxonalar ro‘yxati
├── README.md
└── LICENSE
```

---

## Boshlang‘ich Sozlash

1. **Repozitoriyani klon qiling:**
    ```bash
    git clone https://github.com/farruhpy/uran.git
    cd uran
    ```

2. **Kerakli kutubxonalarni o‘rnating:**
    ```bash
    pip install -r requirements.txt
    ```

3. **Sozlamalarni kiriting:**
    ```bash
    cp .env.template .env
    ```
    `.env` faylini tahrirlab, kerakli API kalitlarini va sozlamalarni kiriting. Masalan:
    ```env
    LLM_PROVIDER=azure        # yoki gemini yoki local
    STT_PROVIDER=aisha        # yoki google
    GEMINI_API_KEY=your_gemini_api_key
    AZURE_OPENAI_API_KEY=your_azure_key
    ...
    ```

4. **Ishga tushiring:**

    - **Matnli chatbot (CLI):**
        ```bash
        python uran/cli/text_chat.py
        ```
    - **Ovozli chatbot:**
        ```bash
        python uran/cli/voice_chat.py
        ```

---

## In-house (Lokal) Foydalanish

URAN modulli arxitekturasi tufayli korxona ichida quyidagicha ishlatish mumkin:

- **Lokal LLM:** LM Studio yoki Ollama orqali (GPT4All, Mistral, Phi, LLaMA va boshqalar)
- **Ichki hujjatlar bilan RAG bazasi yaratish**
- **Internetga ulanmasdan, maxfiy ma’lumotlar asosida ishlatish**

### Lokal LLM: LM Studio orqali

1. **LM Studio-da OpenAI compatible server ni yoqing.**
2. `.env` faylini quyidagicha sozlang:
    ```env
    LLM_PROVIDER=local
    LOCAL_LLM_ENDPOINT=http://localhost:1234/v1
    LOCAL_LLM_MODEL=TheBloke_Mistral-7B-Instruct-v0.1-GGUF
    ```
URAN avtomatik tarzda lokal modelni ishlatadi.

---

## Texnologiyalar

- Python 3.10+
- LangChain
- Azure OpenAI / Gemini API
- HuggingFace Embeddings
- ChromaDB
- Aisha STT yoki Google STT
- Edge TTS (Microsoft Speech Synthesis)
- LM Studio (lokal LLMlar uchun)

---

## Hissa Qo‘shish

Pull requestlar ochiq — yangi STT, TTS provayderlar qo‘shing, interfeyslar ishlab chiqing yoki xatolarni tuzating!

---

## Litsenziya

MIT License — bepul foydalanish, o‘zgartirish va tarqatish huquqini beradi.

---

Agar qo‘shimcha savollar yoki takliflar bo‘lsa, bemalol muhokama uchun issue oching yoki pull request yuboring!

Ha. URAN modulli arxitekturasi tufayli korxona ichidagi (on-premise) sharoitda quyidagicha foydalanish mumkin:

    LM Studio yoki Ollama orqali lokal LLM'lar (GPT4All, Mistral, Phi, LLaMA) ulanishi

    Ichki hujjatlar bilan RAG bazasi yaratish

    Internetga ulanmasdan, maxfiy ma’lumotlar asosida ishlatish

Lokal LLM: LM Studio orqali

Agar siz LM Studio o‘rnatgan bo‘lsangiz, quyidagilarni bajaring:

    LM Studio da OpenAI compatible server ni yoqing

    .env faylida:

LLM_PROVIDER=local
LOCAL_LLM_ENDPOINT=http://localhost:1234/v1
LOCAL_LLM_MODEL=TheBloke_Mistral-7B-Instruct-v0.1-GGUF

    URAN avtomatik tarzda lokal modelni ishlatadi

Texnologiyalar

    Python 3.10+

    LangChain

    Azure OpenAI / Gemini API

    HuggingFace Embeddings

    ChromaDB 

    Aisha STT yoki Google STT

    Edge TTS (Microsoft Speech Synthesis)

    LM Studio (lokal LLMlar uchun)

Hissa Qo‘shish

Pull requestlar ochiq.
Litsenziya

MIT License — bepul foydalanish, o‘zgartirish va tarqatish huquqini beradi.