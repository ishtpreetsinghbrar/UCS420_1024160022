import nltk

r = ["The mobile camera is excellent","The mobile battery is poor","The cammera quality is excellent"]
# r2 = r
# r1 = r2.pop()
# r2 = r2.pop()
# r3 = r2.pop()

from nltk.tokenize import word_tokenize

tokens = []

for i in r:
    tokens.append(word_tokenize(i.lower()))

print(tokens)

from nltk.corpus import stopwords

stop = set(stopwords.words('english'))

filtered = []

for i in tokens:
    temp = []
    for j in i:
        if j not in stop:
            temp.append(j)
    filtered.append(temp)

print(filtered)