import requests
from bs4 import BeautifulSoup
import pandas as pd

URL = "https://www.geeksforgeeks.org/page/"
title = []

for page in range(1,10):
    response = requests.get(url = URL + str(page) + '/')
    soup = BeautifulSoup(response.content, 'html5lib')
    titles = soup.find_all('a',attrs = {'class':'ArticleCard_articleCardContainer_title__2RhN5'})
    title.append([i.text for i in titles])

for i in title:
    for j in i:
        print(j,end='\n\n')