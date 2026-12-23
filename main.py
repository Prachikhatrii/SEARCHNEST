import os
import pandas as pd
import tkinter as tk
from tkinter import ttk, messagebox
from txtai.embeddings import Embeddings
from threading import Thread
import sounddevice as sd
import numpy as np
import speech_recognition as sr
import tempfile
import wave

# Fix for OpenMP error
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

# Load dataset
df = pd.read_csv('amazon_categories.csv')
data = df[['id', 'category_name']].dropna().to_dict('records')

# Initialize embeddings
embeddings = Embeddings({"path": "sentence-transformers/all-MiniLM-L6-v2"})
embeddings.index([(i, row['category_name'], None) for i, row in enumerate(data)])

def threaded_search(query):
    """Perform search in a separate thread to prevent UI freezing."""
    results = embeddings.search(query, 5)
    
    # Clear previous results
    result_tree.delete(*result_tree.get_children())

    # Display results
    if results:
        for result in results:
            index = result[0]  
            category_name = data[index]['category_name']
            result_tree.insert('', 'end', values=(category_name,))
        status_label.config(text=f"Found {len(results)} result(s).")
    else:
        status_label.config(text="No results found.")

def search(event=None):
    """Trigger search when Enter is pressed or search button is clicked."""
    query = search_entry.get().strip()
    if not query:
        messagebox.showwarning("Empty Query", "Please enter a valid search term.")
        return

    # Show loading status
    status_label.config(text="Searching...")

    # Start threaded search
    Thread(target=threaded_search, args=(query,), daemon=True).start()

def autocomplete(event):
    """Show category name suggestions based on partial input."""
    query = search_entry.get().strip()
    suggestion_listbox.delete(0, tk.END)

    if not query:
        return

    filtered_data = [row['category_name'] for row in data if query.lower() in row['category_name'].lower()]
    
    for suggestion in filtered_data[:10]:  
        suggestion_listbox.insert(tk.END, suggestion)

def on_select(event):
    """Insert selected autocomplete suggestion into search box."""
    selected = suggestion_listbox.get(tk.ACTIVE)
    search_entry.delete(0, tk.END)
    search_entry.insert(tk.END, selected)
    suggestion_listbox.delete(0, tk.END)

def voice_search():
    """Perform voice search using speech recognition."""
    recognizer = sr.Recognizer()

    # Set up recording parameters
    samplerate = 44100  # Sample rate for audio recording
    duration = 5  # Duration in seconds to listen for the voice

    status_label.config(text="Listening for your voice... Speak now!")

    # Record audio using sounddevice
    audio_data = sd.rec(int(samplerate * duration), samplerate=samplerate, channels=1, dtype='int16')
    sd.wait()  # Wait until recording is done

    # Save the recorded audio to a temporary file
    with tempfile.NamedTemporaryFile(delete=False) as tmpfile:
        tmp_filename = tmpfile.name + '.wav'
        with wave.open(tmp_filename, 'wb') as wf:
            wf.setnchannels(1)  # Mono audio
            wf.setsampwidth(2)  # 16-bit audio
            wf.setframerate(samplerate)
            wf.writeframes(audio_data.tobytes())
        
        # Use speech_recognition to process the recorded audio
        with sr.AudioFile(tmp_filename) as source:
            audio = recognizer.record(source)
        
        try:
            query = recognizer.recognize_google(audio)
            search_entry.delete(0, tk.END)
            search_entry.insert(tk.END, query)
            threaded_search(query)  # Perform the search
        except sr.UnknownValueError:
            messagebox.showerror("Error", "Could not understand the audio.")
        except sr.RequestError:
            messagebox.showerror("Error", "Speech service is unavailable.")

# Styling
style = ttk.Style()
style.theme_use("clam")
style.configure("TButton", font=("Segoe UI", 10), padding=6)
style.configure("TLabel", font=("Segoe UI", 11))
style.configure("TEntry", padding=4)
style.configure("Treeview", font=("Segoe UI", 10))
style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"))

# Main window
window = tk.Tk()
window.title("AI-Powered Category Search")
window.geometry("750x550")
window.configure(bg="#f5f5f5")

main_frame = ttk.Frame(window, padding=20)
main_frame.pack(fill=tk.BOTH, expand=True)

# Search row
search_row = ttk.Frame(main_frame)
search_row.pack(fill=tk.X, pady=10)

ttk.Label(search_row, text="Search:").pack(side=tk.LEFT)
search_entry = ttk.Entry(search_row, width=50)
search_entry.pack(side=tk.LEFT, padx=10)
search_entry.bind("<Return>", search)
search_entry.bind("<KeyRelease>", autocomplete)

search_btn = ttk.Button(search_row, text="🔍 Search", command=search)
search_btn.pack(side=tk.LEFT, padx=5)

voice_btn = ttk.Button(search_row, text="🎤 Voice", command=voice_search)
voice_btn.pack(side=tk.LEFT, padx=5)

# Suggestion Listbox
suggestion_listbox = tk.Listbox(main_frame, height=6, font=('Segoe UI', 10), bd=1, relief="solid")
suggestion_listbox.pack(fill=tk.X, padx=5)
suggestion_listbox.bind("<Double-1>", on_select)

# Results
result_label = ttk.Label(main_frame, text="Search Results:")
result_label.pack(anchor='w', pady=(20, 5))

result_frame = ttk.Frame(main_frame)
result_frame.pack(fill=tk.BOTH, expand=True)

result_tree = ttk.Treeview(result_frame, columns=("Category"), show='headings', height=10)
result_tree.heading("Category", text="Category")
result_tree.column("Category", anchor="w")
result_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

scrollbar = ttk.Scrollbar(result_frame, orient="vertical", command=result_tree.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
result_tree.configure(yscrollcommand=scrollbar.set)

status_label = ttk.Label(main_frame, text="Search for categories", font=('Segoe UI', 10, 'italic'))
status_label.pack(pady=10)

window.mainloop()