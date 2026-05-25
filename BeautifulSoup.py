from bs4 import BeautifulSoup
import requests
response = requests.get("https://news.ycombinator.com/news")
web_page = response.text
soup = BeautifulSoup(web_page,"html.parser")
up = [int(vote.getText().split()[0]) for vote in soup.find_all('span','score')]
# print(up)
large = max(up)
large_index = up.index(large)
span_2 = soup.find_all('span',class_='titleline')
print(span_2[large_index].a.text)
print(span_2[large_index].a.get('href'))
# for i in span_2:
#     print(i.a.text)
#     print(i.a.get('href'),"\n")