from telethon import TelegramClient
import asyncio

api_id = 39818173
api_hash = "0b33a45723dd02959120487317e9e707"

session_name = "12513548672"


async def main():
    phone = "+12513548672"

    client = TelegramClient(session_name, api_id, api_hash)

    await client.start(phone=phone)

    me = await client.get_me()
    print("Login thành công")
    print("User ID:", me.id)
    print("Username:", me.username)
    print("Phone:", me.phone)

    await client.disconnect()
    print(f"Đã tạo session: {session_name}.session")


if __name__ == "__main__":
    asyncio.run(main())