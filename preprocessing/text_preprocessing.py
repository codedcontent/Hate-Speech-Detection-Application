'''
All text preprocessing done here
'''

import re
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Preprocess text data
def preprocess_text(text):
    # Lowercase the text
    text = text.lower()
    
    # Remove special characters, punctuation, and numbers
    text = re.sub(r'[^a-z\s]', '', text)
    
    # Tokenize the text
    words = text.split()
    
    # Remove stop words
    stop_words = set(stopwords.words('english'))
    words = [word for word in words if word not in stop_words]
    
    # Lemmatize the text
    lemmatizer = WordNetLemmatizer()
    words = [lemmatizer.lemmatize(word) for word in words]
    
    # Join words back into a single string
    clean_text = ' '.join(words)
    
    return clean_text