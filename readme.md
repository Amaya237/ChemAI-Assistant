# 🧪 ChemAI Assistant

A hybrid AI-powered molecular chemistry assistant combining predictive machine learning and generative AI to provide molecular solubility predictions and contextual chemistry explanations.

## Features

- Chemistry-focused conversational AI
- Molecular solubility prediction using Random Forest
- Molecular fingerprint extraction using RDKit
- AI-generated explanations of ML predictions
- Session-based conversation memory
- Prompt engineering
- Molecular similarity and prediction reliability warnings
- Interactive Streamlit interface

## Technologies

- Python
- Google Gemini API
- Streamlit
- Scikit-learn
- Random Forest
- RDKit
- NumPy
- Joblib

## Architecture

User Input → Request Routing → Random Forest / Gemini LLM → AI Explanation → User Interface

## Installation

1. Clone the repository.
2. Install dependencies using `pip install -r requirements.txt`.
3. Create a `.env` file containing `GEMINI_API_KEY=your_api_key`.
4. Run `python -m streamlit run app.py`.

## Usage

Ask chemistry-related questions directly or use the prediction command:

`/predict CCO`

The application generates a molecular solubility prediction and explains the results using Gemini.

## Limitations

- Predictions depend on the training dataset and molecular similarity.
- AI-generated explanations may contain inaccuracies.
- Conversation history is session-based.
- Solubility predictions are computational estimates, not experimentally validated measurements.

## Project Objective

To demonstrate the integration of traditional machine learning and large language models into a practical scientific AI application.