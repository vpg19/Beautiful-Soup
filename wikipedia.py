import requests
from bs4 import BeautifulSoup
import pandas as pd

inp   = input("Enter Persons name: ")
link = 'https://www.google.com/search?q=' + inp +"+"+ "Wikipedia"

print(link)
response = requests.get(url=link)
soup = BeautifulSoup(response.content,'html5lib')



page = soup.find_all('div')
print(page)


# if('en.wikipedia.org' in link):
# for sp in soup.find_all('div',attrs={'class':'MjjYud'}):
#     try:
#         wiki_link = sp.find('a').get('href') 
        
#     except:
#         pass
# wiki_link = (link[7:]).split('&')[0]
# print(wiki_link)