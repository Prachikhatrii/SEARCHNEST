# SEARCHNEST – AI-Powered Semantic Search Application

SEARCHNEST is a Python-based desktop application that uses Artificial Intelligence (AI) and Natural Language Processing (NLP) to find relevant product categories based on the meaning and context of user search queries.

Unlike traditional keyword-based search, SEARCHNEST uses semantic search to understand the intent behind a query and retrieve relevant results.

## Application Preview

### Main Application
![SEARCHNEST Main Application](./Screenshots/application.png)
![SEARCHNEST Working Application](./Screenshots/searchnest.png).

## Features

- **AI-Powered Semantic Search:** Retrieves relevant categories based on the meaning of search queries rather than exact keyword matching.
- **Voice Search:** Allows users to search using voice input.
- **Autocomplete Suggestions:** Displays relevant category suggestions while typing.
- **Top 5 Search Results:** Retrieves and displays the five most relevant categories.
- **Interactive Desktop Interface:** Provides a user-friendly graphical interface built with Tkinter.
- **Background Processing:** Uses Python threading to perform search operations without intentionally blocking the interface.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Tkinter | Desktop graphical user interface |
| Pandas | Dataset loading and processing |
| txtai | Semantic search and embeddings |
| Sentence Transformers | Text embedding model |
| NumPy | Audio data processing |
| SoundDevice | Voice recording |
| SpeechRecognition | Speech-to-text conversion |

## AI Model

SEARCHNEST uses:

**`sentence-transformers/all-MiniLM-L6-v2`**

This model converts text into numerical vector representations (embeddings), allowing the application to retrieve categories based on semantic similarity.

## How It Works

1. **Dataset Loading:** Product category information is loaded from `amazon_categories.csv` using Pandas.
2. **Text Embeddings:** The Sentence Transformers model generates embeddings for category names.
3. **Indexing:** txtai creates a searchable embedding index.
4. **Query Processing:** The user's text query is processed by the semantic search engine.
5. **Similarity Search:** The application retrieves the five most relevant category matches.
6. **Result Display:** Matching categories are displayed in the Tkinter interface.

**Voice Search Workflow:**

1. The user clicks the Voice button.
2. Audio is recorded using SoundDevice.
3. SpeechRecognition converts the recorded audio into text using Google Speech Recognition.
4. The recognised query is passed to the semantic search engine.
5. Relevant results are displayed.

## Project Structure

```text
SEARCHNEST/
│
├── main.py
├── amazon_categories.csv
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
    └── searchnest.png
```

## Installation and Setup

### Prerequisites

- Python 3.9 or later
- Internet connection for initial model download and Google Speech Recognition
- Working microphone for voice search

### 1. Clone the Repository

```bash
git clone https://github.com/Prachiiiiiiii/SEARCHNEST.git
```

### 2. Navigate to the Project Directory

```bash
cd SEARCHNEST
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python main.py
```

The application will launch its desktop interface.

## Dataset

SEARCHNEST uses `amazon_categories.csv` as its dataset.

The dataset contains product category information and must include the following columns:

- `id`
- `category_name`

The CSV file should be placed in the project directory alongside `main.py`.

## Future Scope

- Improve semantic search accuracy and ranking.
- Add support for larger datasets.
- Introduce additional search filters.
- Enhance the graphical user interface.
- Explore offline voice recognition capabilities.

## Limitations

- Voice recognition requires an active internet connection.
- Initial execution may take additional time to download the AI model.
- Search results depend on the available categories in the dataset.
- Voice search requires a functioning microphone and compatible audio drivers.

## Author

**Prachi Khatri**

Computer Engineering Student | Software Development Enthusiast

GitHub: [Prachiiiiiiii](https://github.com/Prachiiiiiiii)

---

⭐ If you find this project interesting, consider giving the repository a star!
