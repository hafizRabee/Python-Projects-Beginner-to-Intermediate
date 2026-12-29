import pyshorteners
import requests
try:
  Url=input("enter url:").strip()
  if not(Url.startswith("https://") or Url.startswith("http://")):
   Url="https://"+Url
 
  shorturl=pyshorteners.Shortener().tinyurl.short(Url)
  print(f"short url:{shorturl}")
except requests.exceptions.ConnectionError:
   print("Error: No internet connection! Please turn on your internet.")
except Exception as e :
   print(f"Error: Could not shorten URL ({e})")


