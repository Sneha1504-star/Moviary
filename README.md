# Project Title

Moviary 🎬

## Description

A modern movie recommendation system with a beautiful UI. Find movies similar to your favorites using AI-powered content-based filtering.

### Features

- AI-Powered Recommendations - Content-based filtering using NLP
- Modern UI - Dark theme with glassmorphism effects
- Instant Results - Get 5 similar movies in seconds
- Smart Search - Autocomplete search with 5000+ movies
- Responsive - Works on desktop, tablet, and mobile

### Tech Stack

- Backend: Python, Flask
- Frontend: HTML, CSS, JavaScript
- Data: TMDB API for movie posters and details
- ML: Scikit-learn for similarity computation

## Installation Instructions

### 1. Clone the repository
```bash
git clone https://github.com/VivekSingh0811/Moviary.git
cd Moviary
```

### 2. Create virtual environment
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# or
.venv\Scripts\activate  # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Download the similarity matrix
The similarity.pkl file is too large for GitHub. You need to:

Option A: Download from Google Drive (link coming soon)

Option B: Generate it yourself using the Jupyter notebook in the parent directory:
- Run Model.ipynb to generate movies.pkl and similarity.pkl
- Copy both files to this directory

## Usage Guide

### 1. Run the application
```bash
python server.py
```

### 2. Access the application
Visit http://127.0.0.1:5000 in your browser.

## Project Structure

```
Moviary/
├── server.py           # Flask backend
├── requirements.txt    # Python dependencies
├── Procfile           # Deployment configuration
├── movies.pkl         # Movie data
├── similarity.pkl     # Similarity matrix (not in repo)
├── templates/
│   └── index.html     # Main HTML template
└── static/
    ├── css/
    │   ├── main.css       # Core styles
    │   ├── components.css # Component styles
    │   └── animations.css # Animations
    └── js/
        ├── utils.js       # Utility functions
        ├── api.js         # API module
        ├── components.js  # UI components
        └── main.js        # Main app logic
```
