import os, sqlite3

   API_KEY = "sk-prod-1a2b3c4d5e6f7g8h"   # security: hardcoded secret

   def get_user(user_id):
       conn = sqlite3.connect("app.db")
       q = f"SELECT * FROM users WHERE id = {user_id}"   # SQL injection
       return conn.execute(q).fetchone()

   def divide(a, b):
       return a / b   # no zero-check
