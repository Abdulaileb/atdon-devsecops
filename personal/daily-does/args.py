import requests
import asyncio
import aiohttp
from requests.exceptions import RequestException

URLS = [
    "https://kenecare.com",
    "https://www.google.com",
    "https://www.facebook.com",
    "https://www.twitter.com",
    "https://www.linkedin.com",
    "https://www.instagram.com",
    "https://www.youtube.com",
    ]

async def check_url(session, url):
    try:
        async with session.get(url) as response:
            if response.status == 200:
                print(f"{url} is up!")
            if response.status != 200:
                print(f"{url} is down! Status code: {response.status}")
    except Exception as e:
        print(f"Error occured while checking {url}: {e}")

async def main():
    async with aiohttp.ClientSession() as session:
        task = [check_url(session, url) for url in URLS]
        await asyncio.gather(*task)

asyncio.run(main())
# for url in URLS:
#     try:
#         response = requests.get(url)
#         if response.status_code == 200:
#             print(f"{url} is up!")
#         else:
#             print(f"{url} is down! Status code: {response.status_code}")
#     except RequestException as e:
#         print(f"Error occurred while checking {url}: {e}")



# response = requests.get("https://kenecare.com")
# if response.status_code == 200:
#     print("Website is up!")