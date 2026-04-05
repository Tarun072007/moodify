# ── app.py ──
# This is the main server file.
# Flask is a simple Python web framework — it listens for requests
# from your browser and sends back responses.

from flask import Flask, render_template, request, jsonify
from mood_analyzer import analyze_mood
from spotify_client import get_tracks

# Create the Flask app
app = Flask(__name__)


# ── ROUTE 1: Show the homepage ──
# When someone visits http://localhost:5000
# Flask looks for index.html inside the /templates folder and shows it
@app.route('/')
def home():
    return render_template('index.html')


# ── ROUTE 2: Get music recommendations ──
# When the browser sends a POST request to /recommend
# (this happens when you click "find music")
@app.route('/recommend', methods=['POST'])
def recommend():

    # Get the data sent from the browser (as JSON)
    data = request.get_json()

    mood_text     = data.get('mood_text', '').strip()      # e.g. "I feel stressed"
    selected_mood = data.get('selected_mood', '').strip()  # e.g. "happy"

    # ── Step 1: Figure out the mood ──
    if mood_text:
        # User typed something → analyze the text
        mood = analyze_mood(mood_text)
    elif selected_mood:
        # User clicked a mood button → use it directly
        mood = selected_mood.lower()
    else:
        # Neither was provided → send back an error
        return jsonify({'error': 'Please select a mood or describe how you feel.'}), 400

    # ── Step 2: Get songs from Spotify ──
    tracks = get_tracks(mood)

    # ── Step 3: Send back the result ──
    # jsonify() converts a Python dictionary to JSON
    # so the browser can read it
    return jsonify({
        'mood': mood,
        'tracks': tracks
    })


# ── Start the server ──
# debug=True means the server auto-restarts when you save changes
# Only runs when you do: python app.py
if __name__ == '__main__':
    app.run(debug=True)
