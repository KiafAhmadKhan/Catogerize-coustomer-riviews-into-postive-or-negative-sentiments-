###-----------------------------------problem statement-----------------------------------###
###'''A company is loooking to develop a text casification model to catogerize coustomer riviews in to postive or negative sentiments,
### they want to use navie bayes clasification to automaticall analyze and clasify  the riviews they recieve,
### aiming to understand the coustomer satisfaction, levels and serntiments.
### the company disiers a model that can accuratly pridict weather a costomer riview a expresses a positive or negative sentimments.'''
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
rivews= ['the product is exelent and works perfectly','the product is not good and very disapointing',
         'terrible product and waste of money',
         'i love this product and this is amazing']
sentiment= np.array([1,0,0,1])   # 1 for positive, 0 for negative
vectorizer= CountVectorizer()
x= vectorizer.fit_transform(rivews)
clasifier= MultinomialNB()
clasifier.fit(x,sentiment)
def clasify_new_review(review):
    review_vectorized = vectorizer.transform([review])
    prediction = clasifier.predict(review_vectorized)
    if prediction [0]==1:
        return "Positive Sentiment"
    else:
        return "Negative Sentiment"
user_review=input('enetr your review: ')
result=clasify_new_review(user_review)
print(f"the use review {user_review} is clasified as {result}")