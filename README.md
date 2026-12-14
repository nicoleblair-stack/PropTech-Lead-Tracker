# PropTech Property & Client Lead Tracker

A lightweight Python and SQLite CLI application built to manage real estate property listings, track transaction statuses, and organize client assignments.

## Features
- **Relational Database Storage:** Uses SQLite (`sqlite3`) to persist property records, pricing, client assignments, and timestamps.
- **CRUD Operations:** Add new property listings, view active inventory, filter by transaction stage (`Active`, `Pending`, `Closed`), and update listing statuses.
- **Input & Query Safety:** Uses parameterized SQL queries to ensure clean data handling.

## Tech Stack
- **Language:** Python 3
- **Database:** SQLite3

## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com
   ```
2. Run the application:
   ```bash
   python tracker.py
   ```
