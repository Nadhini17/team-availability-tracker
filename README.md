# Team Availability Tracker
Dashboard to toggle team availability, saved in SQLite.

## Setup
pip install -r requirements.txt
python app.py
Open http://127.0.0.1:5000

## Features
- GET /members, PATCH /members/<id>
- Green card = Available, Grey = Not Available
- Toggle updates only after server confirms, on failure revert + error
- Available count on top
- Mobile responsive layout
- Refresh shows saved states