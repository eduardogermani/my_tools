import requests
import bs4 as bs

url = r'https://www.google.com.br/maps/place/'

#Informações para fingir ser um navegador
header = {
  "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/50.0.2661.75 Safari/537.36",
  "X-Requested-With": "XMLHttpRequest"
}

cepatu='82030-642'

url_atu=url+cepatu
r = requests.get(url_atu, headers=header)
soup = bs.BeautifulSoup(r.text, 'lxml')
parsed_table = soup.find_all('window.APP_INITIALIZATION_STATE')

print(parsed_table)
#print(r.text)
#saida = open("D:\DATA\OneDrive\Git\Python\Web\WebScraping\saida.txt","w")
#saida.write(r.text)

