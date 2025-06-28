import asyncio
from uran.chatbot import URANBot


async def main():
    bot = URANBot()
    await bot.create_aiohttp_session()

    print("🤖 URAN Chatbot ishga tushdi. Chiqish uchun 'exit' deb yozing.\n")

    while True:
        user_input = input("Siz: ")

        if user_input.strip().lower() in ["exit", "quit", "chiqish"]:
            print("URAN: Yaxshi, xayr!")
            break

        # RAG kontekstni olish
        rag_context = await bot.get_rag_context(user_input, user_id="cli_user")

        # AI javobini olish
        response = await bot.generate_response(user_input, rag_context)
        print(f"URAN: {response}\n")

        # Suhbatni saqlash
        await bot.save_conversation(user_input, response, user_id="cli_user")

    await bot.close_aiohttp_session()


if __name__ == "__main__":
    asyncio.run(main())
