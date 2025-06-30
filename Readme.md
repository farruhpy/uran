<p align="center">
  <img src="https://assets.science.nasa.gov/dynamicimage/assets/science/psd/solar/2023/09/p/i/a/0/PIA01492-1.jpg?w=2188&h=2185&fit=clip&crop=faces%2Cfocalpoint" alt="Uranus NASA" width="400"/>
</p>
<p align="center"><em>---</em></p>

# URAN – Universal Retrieval-Augmented AI for Uzbek Developers

**URAN** — bu dasturchilar uchun ochiq manbali sun’iy intellekt yordamchi tizimi bo‘lib, foydalanuvchiga matn va ovoz orqali real vaqt rejimida chatbot bilan muloqot qilish imkonini beradi.

---

## Loyiha maqsadi va qo‘llanilishi

Ushbu loyiha — o‘z loyihasiga AI assistant yoki chatbot integratsiya qilmoqchi bo‘lgan dasturchilar uchun tayyor, oson moslashtiriladigan RAG chatbot platformasidir.

**Qo‘llash mumkin bo‘lgan yo‘nalishlar:**
- Chat support (onlayn assistant)
- AI call center (virtual operator)
- O‘quv portallar va bilim bazalari
- Ichki korporativ assistant
- Mobil va web ilovalar uchun AI assistant
- Yana boshqa ko‘plab AI assistant integratsiyalari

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

## O‘rtacha response vaqtlari

| Komponent           | O‘rtacha vaqt   |
|---------------------|----------------|
| STT (Aisha)         | ~2s            |
| STT (Google)        | <1s            |
| LLM (OpenAI Azure)  | ~1.3s          |
| LLM (Gemini 2 Lite) | ~2s            |
| Edge TTS            | ~1s            |

> Intel i3-1215u, 8GB RAM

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
    - **Agar muammo bo'lsa:**
        ```bash
        python -m cli.voice_chat
        ```
        ```bash
        python -m cli.text_chat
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

## Qo'shimcha ma'lumotlar

- **RAG uchun ma'lumotlar**: `data/example.txt` fayliga yoziladi.
- **Prompt (system instruction)**: `uran/system_instruction.txt` faylida saqlanadi.
- **Voice mode**: Ovoz avtomatik ijro etilishi uchun `voice_chat.py` faylida `playsound` modulidan foydalaniladi (bu funksiyani o‘chirib/yoqib qo‘yish mumkin).
- **Audio chiqishi**: Har bir javobning ovozli fayli `output.mp3` sifatida saqlanadi.
- **Short-term memory**: Suhbat konteksti va qisqa muddatli xotira ChromaDB (vektorli baza) orqali saqlanadi.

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

MIT License 

---
