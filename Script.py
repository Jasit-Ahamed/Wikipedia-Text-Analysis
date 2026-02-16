import urllib.request # handles the request

from bs4 import BeautifulSoup   # handles the html files

import nltk
nltk.download('stopwords')

from nltk.corpus import stopwords

url = "https://en.wikipedia.org/wiki/Python_(programming_language)"
headers = {
    "User-Agent": "Mozilla/5.0"
}
request = urllib.request.Request(url,headers = headers)
response = urllib.request.urlopen(request)
html = response.read()
#print(html)

soup = BeautifulSoup(html,'html5lib')
text = soup.get_text(strip = True)

#print(text)

# tokenization
tokens = [t for t in text.split()]
#print(tokens)

# Stopwords removal
sr = stopwords.words('english')
clean_tokens = tokens[:]
for token in tokens :
    if token in sr:
        clean_tokens.remove(token)
#print(clean_tokens)

# most used in url
freq = nltk.FreqDist(clean_tokens)
for key,val in freq.items():
    #print(str(key) + ':' + str(val))
    freq.plot(10)
