<p align="center">
  <img src="https://assets.science.nasa.gov/dynamicimage/assets/science/psd/solar/2023/09/p/i/a/0/PIA01492-1.jpg?w=2188&h=2185&fit=clip&crop=faces%2Cfocalpoint" alt="Uranus NASA" width="400"/>
</p>
<p align="center"><em>Uranus sayyorasining NASA tomonidan olingan rasmi. Ushbu loyiha nomiga mos ravishda tanlandi.</em></p>

# URAN – Universal Retrieval-Augmented AI for Uzbek Developers

**URAN** — bu O‘zbekiston dasturchilari uchun ochiq manbali sun’iy intellekt yordamchi tizimi bo‘lib, foydalanuvchiga matn va ovoz orqali real vaqt rejimida chatbot bilan muloqot qilish imkonini beradi.
---

## Xususiyatlari

- Retrieval-Augmented Generation (RAG) asosida kontekstli muloqot
- Real-time voice chat: VAD -- > STT -- > LLM -- > TTS -- > Output
- Azure OpenAI yoki Gemini (Google) kabi LLM provayderlarini qo‘llab-quvvatlaydi
- Aisha STT (Aniqroq va shevalarda sifatli transkripiya) yoki Google STT (bepul, tezroq)
- LM Studio orqali lokal LLM integratsiyasi
- Multilingual
- CLI orqali text yoki voice chat

---

## Loyihaning Tuzilmasi

```plaintext
uran/
├── uran/                # Asosiy modul (chatbot, config, tts, stt)
│   ├── chatbot.py       # LLM logikasi
│   ├── config.py        # Sozlamalar
│   ├── stt.py           # STT
│   ├── tts.py           # TTS
│   └── system_instruction.txt
│
├── cli/                 # Komandali interfeys
│   ├── voice_chat.py
│   └── text_chat.py
│
├── data/                # RAG uchun matn hujjatlari
│   └── example.txt
│
├── logs/                # Log
├── .env.template        # template env
├── requirements.txt     # dependencies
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


- **Local Modellar:** LLM uchun: LM Studio yoki Ollama orqali (GPT4All, Mistral, Phi, LLaMA va boshqalar)
- **Ichki hujjatlar bilan RAG bazasi yaratish**
- **Internetga ulanmasdan, maxfiy ma’lumotlar asosida ishlatish**

### Local LLM: LM Studio orqali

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
