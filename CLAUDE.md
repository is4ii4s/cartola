# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is "Chapeleiro IA", a Brazilian fantasy football (Cartola FC) analytics and prediction web application. The project appears to be a single-page HTML application that provides player statistics, predictions, and filtering capabilities for fantasy football players.

## Architecture

- **Single HTML Application**: The codebase consists of a single large HTML file (`jogadores.html`) containing the entire application
- **Frontend Framework**: Uses Bootstrap 4 for UI components and styling
- **Data Tables**: Utilizes DataTables.js for player data display and filtering
- **Client-side JavaScript**: Contains custom JavaScript for player filtering, sorting, and prediction display
- **External Dependencies**: Relies on CDN-hosted libraries (jQuery, Bootstrap, DataTables)

## Key Features

- Player cards with filtering by price, team, and position
- Prediction algorithms for fantasy football scores
- Player statistics and price tracking
- Team-based filtering (Brazilian football teams like Flamengo, Santos, Atlético-MG)
- Position-based filtering (Técnico, MEI, ATA, etc.)

## Development

### File Structure
- `jogadores.html` - Main application file containing all HTML, CSS, and JavaScript
- The file is quite large (~535KB) and contains embedded player data and functionality
- `extract_data.py` - Python script to extract player and match data from the HTML file
- `jogadores.csv` - Extracted player data (position, name, status, price, match)
- `confrontos.csv` - Unique list of matches extracted from the HTML

### Key Components
- Navigation bar with links to different sections (Home, Scores, Escalar, Sobre Nós, Blog, Fale Conosco)
- Player filtering system with price, team, and position filters
- Player cards with data attributes for filtering (`data-id`, `data-price`, `data-team`, `data-position`)
- JavaScript functions for prediction calculations and data manipulation

### No Build Process
This appears to be a static HTML application with no build tools, package managers, or development servers required. The application can be opened directly in a web browser.

### External Dependencies
- jQuery 3.5.1
- Bootstrap 4.5.2 
- DataTables 1.10.25/1.11.5
- Font Awesome (for social media icons)

All dependencies are loaded via CDN links in the HTML file.

## Data Extraction

The project includes a Python script for extracting structured data from the HTML:

### Running the extraction script
```bash
python3 extract_data.py
```

### Requirements
- Python 3.x
- BeautifulSoup4 (`pip3 install beautifulsoup4`)

### Output Files
- **jogadores.csv**: Contains player data with columns: posicao, nome, status, preco, confronto
- **confrontos.csv**: Contains unique list of matches in format "TEAM1 x TEAM2"

The script parses the HTML structure to extract:
- Player positions from `span.player-posicao`
- Player names from `h3.player-apelido` 
- Player status from status images (`/static/images/provavel.svg`, etc.)
- Player prices from paragraphs containing "C$"
- Match information from `img.escudo-confronto` source URLs