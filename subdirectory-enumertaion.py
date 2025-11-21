import requests
from urllib.parse import urljoin

def request(url,word):
   full_url = urljoin(url,word)
   response = requests.get(full_url)
   return response.status_code

wordlists=['admin' , 'login' , 'phpmyadmin' , 'dashbord']

url= 'https://example.com/' ## change it 

for word in wordlists:
   status= request(url,word)
   print(f"{word} -> {status}")
