from urllib import request
from urllib import parse


address= 'https://openapi.naver.com/v1/search/news.json'
url= request.urlopen(address)
data= url.read()
encoded_data= parse.urlencode(data).encode('utf-8')
print(encoded_data)