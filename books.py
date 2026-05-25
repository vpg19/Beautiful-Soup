import requests
from bs4 import BeautifulSoup
import pandas as pd

URL = "https://books.toscrape.com/catalogue/"

data = []

for i in range(1,51):
    response = requests.get(url = URL + 'page-'+ str(i) + '.html')
    soup = BeautifulSoup(response.content, 'html5lib')
    book = soup.find_all('li',attrs={'class' : 'col-xs-6 col-sm-4 col-md-3 col-lg-3'})
    for sp in book:
        title = sp.find_all('a')[-1].get('title')
        rating = sp.find('p').get('class')[-1]
        price = sp.find('p',attrs={'class':'price_color'}).text
        stock = sp.find('p',attrs={'class':'instock availability'}).text.strip()
        data.append([title,rating,price,stock])

df = pd.DataFrame(data=data)
df = df.rename(columns={0:'Title',1:'Rating',2:'Price',3:'Stock'})
df.to_csv('BOOKS.csv',index=False)
