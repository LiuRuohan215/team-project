"""Application entry point.

Run with:
    pip install -r requirements.txt
    python run.py
Then open http://127.0.0.1:5000 in your browser.
"""

from backend.app import create_app

app = create_app()

if __name__ == "__main__":
    print("Task Manager running at http://127.0.0.1:5000")
    app.run(host="127.0.0.1", port=5000, debug=True)
