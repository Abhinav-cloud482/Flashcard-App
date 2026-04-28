# Flashcard-App

## Flashcard Memory App

A simple and interactive Flashcard Memory Application built using Python. This app allows users to create, review, edit, and delete flashcards using either a Command-Line Interface (CLI) or a Graphical User Interface (GUI) powered by Tkinter.

## Features

- Add flashcards with question, answer, and category
- Review flashcards (filter by category or review all)
- Edit existing flashcards
- Delete flashcards
- Persistent storage using pickle
- Dual mode support :
   - CLI (Command-Line Interface)
   - GUI (Tkinter-based interface)
 
## Technologies Used

- Python 3.x
- Tkinter (for GUI)
- Pickle (for data storage)

## Project Structure

``` 
flashcard-app/
│
├── flashcards.pkl   # Stored flashcards (auto-generated)
├── app.py           # Main application file
└── README.md        # Project documentation
```

## Installation

1.  Clone the repository :

```
git clone https://github.com/your-username/flashcard-app.git
cd flashcard-app
```

2.  Make sure you have Python installed :

```
python 3
```

## Usage

Run the application :

```
python Flashcard App.py
```

You will be prompted to choose a mode :

```
1. Command-Line Mode
2. GUI Mode
```

## CLI Mode

- Interactive menu-based system
- Options include :
    - Add flashcard
    - Review flashcards
    - Edit flashcard
    - Delete flashcard

## GUI Mode

- Simple Tkinter interface
- Add flashcards using input fields
- Instant feedback via pop-up messages

## Data Storage

- Flashcards are stored locally in a file named flashcards.pkl
- Uses Python’s pickle module for serialization
- Data persists between sessions

## Example Flashcard Format

```
{
    "question": "What is the capital of France?",
    "answer": "Paris",
    "category": "Geography"
}
```

## Future Improvements

- Search functionality
- Flashcard difficulty levels
- Spaced repetition algorithm
- GUI enhancements (list view, review mode)
- Export/import flashcards (JSON/CSV)

## Contributing

Contributions are welcome!

1. Fork the repo
2. Create a new branch
3. Make your changes
4. Submit a pull request

## License

This project is open-source and available under the MIT License.

## Author

Abhinav Dixit

Python Developer | Data & ML Enthusiast
