🔢 Sorting Algorithm Visualizer (Python + Web GUI)

A full-stack Sorting Algorithm Visualizer that converts a CLI-based Python sorting program into an interactive Web GUI using Flask (backend) and HTML/CSS/JavaScript (frontend).

This project demonstrates algorithm visualization, frontend–backend integration, and real-world debugging.

🚀 Features

Visualize sorting algorithms step-by-step in the browser

Backend sorting logic written in Python

Interactive Web GUI

Supported algorithms:

Bubble Sort

Selection Sort

Real-time bar highlighting during comparisons

Clean project structure following industry practices

🧠 Project Evolution
Stage	Description
CLI	Python console-based visualizer
Refactor	Sorting logic converted to generator-based steps
Backend	Flask API exposes sorting steps
Frontend	Web GUI renders bars and animations
Debugging	Fixed state synchronization bug between backend & frontend
🛠️ Tech Stack

Backend

Python

Flask

Flask-CORS

Frontend

HTML

CSS

JavaScript (Async/Await, Fetch API)

📁 Project Structure
sorting-visualizer/
│
├── backend/
│   ├── app.py        # Flask server
│   └── sorting.py    # Sorting algorithms (Python)
│
└── frontend/
    ├── index.html    # UI
    ├── style.css     # Styling
    └── script.js     # Visualization logic

▶️ How to Run the Project
1️⃣ Start the Backend (Flask)
cd backend
python app.py


The backend will start at:

http://127.0.0.1:5000

2️⃣ Run the Frontend

Open the following file in your browser:

frontend/index.html


(No server required for frontend)

🎮 How to Use

Click Generate Array

Select a sorting algorithm

Click Start

Watch the bars animate as sorting happens

🐛 Major Bug Fixed (Important)
Issue

The visualizer was not sorting because:

Backend sent snapshots correctly

Frontend did not update its internal state

Fix

Frontend now updates the array on every animation step:

array = step.array;


This fix demonstrates real frontend–backend state synchronization debugging.

🧪 Algorithms Explained
Bubble Sort

Repeatedly swaps adjacent elements if they are in the wrong order

Time Complexity: O(n²)

Selection Sort

Selects the minimum element and places it in the correct position

Time Complexity: O(n²)

🎯 Learning Outcomes

Python algorithm design

Generator-based state visualization

REST API design with Flask

Frontend–backend communication

Debugging real-world synchronization issues

Converting CLI applications to GUI systems

🌱 Future Enhancements

Add Insertion, Merge, and Quick Sort

Speed control slider

Comparison & swap counters

WebSockets for real-time streaming

React-based frontend

Deploy backend + frontend online