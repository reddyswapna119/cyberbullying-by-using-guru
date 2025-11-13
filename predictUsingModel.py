import torch
import torch.nn as nn
import pickle
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
import nltk
from nltk.corpus import stopwords
import re

stop_words = set(stopwords.words('english'))

def preprocess_text(text):
    text = re.sub(r'http\S+', '', text) # Remove URLs
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text) # Remove non-alphanumeric characters
    text = text.lower() # Convert to lowercase
    text = ' '.join(word for word in text.split() if word not in stop_words) # Remove stopwords
    return text
    

# Define GRU Model
class GRUModel(nn.Module):
    def __init__(self, input_size, hidden_size, output_size, num_layers=1):
        super(GRUModel, self).__init__()
        self.gru = nn.GRU(input_size, hidden_size, num_layers, batch_first=True)
        self.fc = nn.Linear(hidden_size, output_size)
    
    def forward(self, x):
        x = x.unsqueeze(1)  # Add sequence length dimension
        out, _ = self.gru(x)
        out = self.fc(out[:, -1, :])  # Take the last time step
        return out

# Load saved model and vectorizer
def load_model():
    vectorizer = pickle.load(open("D:/Cyberbullying_Content_Detection/vectorizer.pkl", "rb"))
    input_size = len(vectorizer.get_feature_names_out())
    hidden_size = 128  # Should match the training setting
    output_size = 2  # Update if different
    num_layers = 1
    
    model = GRUModel(input_size, hidden_size, output_size, num_layers)
    model.load_state_dict(torch.load("D:/Cyberbullying_Content_Detection/gru_model.pth"))
    model.eval()
    return model, vectorizer

# Predict function
def predict(text, model, vectorizer):
    text_vectorized = vectorizer.transform([text]).toarray()
    text_tensor = torch.tensor(text_vectorized, dtype=torch.float32)
    with torch.no_grad():
        output = model(text_tensor)
        _, predicted = torch.max(output, 1)
    return predicted.item()

def easyPredict(input_text):
    model, vectorizer = load_model()
    processed_text = preprocess_text(input_text)
    predicted_label = predict(input_text, model, vectorizer)
    print(f"Predicted Label: {predicted_label}")
    return predicted_label

if __name__ == "__main__":
    model, vectorizer = load_model()
    input_text = input("Enter text: ")
    processed_text = preprocess_text(input_text)
    predicted_label = predict(input_text, model, vectorizer)
    print(f"Predicted Label: {predicted_label}")
