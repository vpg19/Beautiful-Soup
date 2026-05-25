from bs4 import BeautifulSoup as bs
import requests
import pandas as pd
response = requests.get(url = "http://www.values.com/inspirational-quotes")
soup  = bs(response.content, 'html5lib')
quotes = pd.Series()
table = soup.find('div',attrs={"id":"all_items"})

for i in table.findAll('div',attrs={'class':'text-center mb-8'}):
    quotes[len(quotes)] = i.find('p',attrs = {'class':'text-white'}).text
for i in quotes:
    print(i,end="\n\n")

quotes.to_csv('Quotes.csv',index=False)