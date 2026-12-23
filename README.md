# SEARCHNEST – AI-Powered Semantic Search Application

SEARCHNEST is a Python-based desktop application that uses AI-powered semantic search to find relevant product categories based on natural language queries.

## Features

- **Semantic Search:** Finds relevant categories based on the meaning of a query.
- **Voice Search:** Allows users to search using voice input.
- **Autocomplete:** Provides category suggestions while typing.
- **Top 5 Results:** Displays the five most relevant search results.
- **Desktop Interface:** Built using Tkinter with a simple, interactive interface.

## Technologies Used

- Python
- Tkinter
- Pandas
- txtai
- Sentence Transformers
- NumPy
- SpeechRecognition
- SoundDevice

## AI Model

`sentence-transformers/all-MiniLM-L6-v2`

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Prachiiiiiiii/SEARCHNEST.git
   ```

2. Navigate to the project folder:

   ```bash
   cd SEARCHNEST
   ```

3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Make sure `amazon_categories.csv` is present in the project folder.

5. Run the application:

   ```bash
   python main.py
   ```

## Dataset

The application uses `amazon_categories.csv`, which contains category information. The dataset must include the columns `id` and `category_name`.

## Voice Search

Voice input is recorded using SoundDevice and converted into text using Google Speech Recognition. An internet connection is required for speech recognition.

## Future Scope

- Improve search accuracy and performance.
- Add additional search capabilities.
- Enhance the user interface.

## Author

Prachi Khatri