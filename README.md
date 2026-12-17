# CodeAlpha FAQ Chatbot

## Project Description
This project is an NLP-based FAQ Chatbot developed using Python and Flask. It answers frequently asked questions by finding the most similar question from a predefined FAQ dataset.

## Features
- Answers frequently asked questions.
- Uses Natural Language Processing (NLP).
- Finds matching questions using TF-IDF and Cosine Similarity.
- Provides a fallback response for unrelated questions.
- Simple and user-friendly web interface.
- Clear Chat functionality.

## Technologies Used
- Python
- Flask
- Scikit-learn
- HTML
- CSS
- JavaScript
## Project Structure

CodeAlpha_FAQ_Chatbot/
- app.py
- chatbot.py
- faq_data.py
- requirements.txt
- README.md
- templates/
  - index.html
- static/

## Installation

1. Clone or download the repository.
2. Install the required packages:

   pip install -r requirements.txt

## How to Run

Run the following command:

python app.py

Open your browser and visit:

http://127.0.0.1:5000

## How It Works

The chatbot converts stored FAQ questions into numerical vectors using TF-IDF. When a user enters a question, it calculates cosine similarity to find the closest matching FAQ and returns the corresponding answer.