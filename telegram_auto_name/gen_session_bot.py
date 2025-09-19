from pyrogram import Client

API_ID =26892563   # لێرە API_ID بنووسە
API_HASH = "26d1cda20091a12062f5b512c2573dfb"  # لێرە API_HASH بنووسە

with Client("my_account", api_id=API_ID, api_hash=API_HASH) as app:
    print(app.export_session_string())