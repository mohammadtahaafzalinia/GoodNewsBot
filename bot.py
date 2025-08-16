import requests
from bs4 import BeautifulSoup
import random
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

page_numbers = []
for i in range(1,1410):
    page_numbers.append(i)

url = "https://www.goodnewsnetwork.org/category/news/" + 'page/' + str(random.choice(page_numbers)) + '/'
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)

TOKEN = "8422474862:AAE2HRrT4P8FbV7rvcC_NCwb4cvIhCp8cVU"


bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Hi! I'm ready to find good news😎")


@dp.message(Command("search"))
async def cmd_quote(message: types.Message):
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, "html.parser")
        l = []
        links = soup.find_all("a", {"rel": "bookmark"})
        for link in links:
            l.append(link.get("href"))
        await message.answer(random.choice(l))
    else:
        await message.answer("Page not found:", response.status_code)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())





