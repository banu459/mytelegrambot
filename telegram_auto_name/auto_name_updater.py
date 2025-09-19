from pyrogram import Client
import asyncio
from datetime import datetime
import pytz
import os

API_ID = int(os.getenv("API_ID") or 26892563)   # API_ID ی خۆت لێرە دانە
API_HASH = os.getenv("API_HASH") or "26d1cda20091a12062f5b512c2573dfb"
SESSION_STRING = os.getenv("SESSION_STRING") or "AgGaWRMAf8y2M4BXUWDjEA152Uo_DCiKekCDkd5tUAn6743hYeONGOxP8BZqFthwe7CwAFLSrCrw8dPFX0Ff4G9pVhFibuuzyir8jAgyn9UTlcTFo6vA3B77YwRJGkwYZvRWDgOYj42t1JWUA_fAOMs_ae_Mk3Fv_5c4s2bdG050H2gDdE-Bb0nCSd3ciM_Ehhf_fwwz8qbjclrG9wWcKMZ0QLNKRV4-FqeN0OAcuWWTxdDZCYfTKnADEKAAwLc-ivjjbbvILUpYYYvAtf48GzAtwtKdO2-Ej-4Vp8xjY1hfXZDTraApyE31kLf9oq6FxOT-mQwVQ3OVmH3ggSjbDyq5rlybNAAAAAB9ja6oAA"

hawler_tz = pytz.timezone("Asia/Baghdad")

app = Client("update_name_bot", api_id=API_ID, api_hash=API_HASH, session_string=SESSION_STRING)

async def update_name():
    while True:
        # رۆژ·مانگ·ساڵ بە کاتی هەولێر
        today = datetime.now(hawler_tz).strftime("%d·%m·%Y")
        new_name = f"{today}"
        await app.update_profile(first_name=new_name)
        print(f"[+] ناو نوێکرایەوە بۆ: {new_name}")
        await asyncio.sleep(86400)  # چاوەڕوانی ٢٤ کاتژمێر

async def main():
    await app.start()
    asyncio.create_task(update_name())
    await asyncio.get_event_loop().create_future()  # بۆ ئەوەی بۆتەکە بەردەوام بێت

asyncio.run(main())