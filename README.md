# English Flowchart

A web application for learning and practicing English vocabulary with flashcards. Built with FastAPI, SQLite, and vanilla JavaScript.

## Features

- Browse vocabulary words organized by tier (B2, C1, C2) and type (adj, adv, v, n, phrase)
- Flashcard-style word detail view with adjacent navigation
- Save custom input and notes for each word
- Search and filter functionality
- Pagination support
- RESTful API endpoint for word data

## Tech Stack

- **Python 3.11+** - Backend language
- **FastAPI** - Web framework with Jinja2 templates
- **SQLite** - Database (via built-in sqlite3 module, no ORM)
- **Vanilla JavaScript** - Frontend interactivity (no frameworks)
- **CSS** - Styling with CSS variables for theming

## Project Structure

```
english_flowchart/
├── main.py           # FastAPI application entry point
├── database.py       # SQLite database operations
├── seed.py           # Database seeding script
├── words.json        # Vocabulary data source
├── requirements.txt  # Python dependencies
├── static/
│   ├── style.css     # Application styles
│   └── app.js        # Frontend JavaScript
└── templates/
    ├── base.html     # Base template
    ├── list.html     # Word list view
    └── word.html     # Word detail view
```

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Seed the database:
   ```bash
   python seed.py
   ```

3. Run the application:
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000
   ```

4. Open your browser to `http://localhost:8000`

## Database Schema

### words table
- `id` - Primary key
- `word` - Vocabulary word
- `type` - Word type (adj, adv, v, n, phrase)
- `tier` - Proficiency level (B2, C1, C2)
- `completed` - Completion status (0 or 1)

### word_data table
- `word_id` - Foreign key to words.id
- `input1`, `input2`, `input3` - Custom input fields
- `notes` - User notes

## API Endpoints

- `GET /` - Redirects to word list
- `GET /words` - Paginated word list with search/filter
- `GET /word/{word_id}` - Word detail view
- `POST /word/{word_id}/save` - Save word data
- `POST /word/{word_id}/clear` - Clear word data
- `GET /api/words` - JSON API for all words

## License

MIT