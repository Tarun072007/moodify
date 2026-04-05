# ── mood_analyzer.py ──
# This file takes text the user typed
# and figures out what mood it matches.
#
# How it works:
#   1. Check if any known keywords are in the text
#   2. If no keywords match, use TextBlob to check
#      if the text is positive, negative, or neutral

from textblob import TextBlob

# A dictionary mapping each mood to a list of trigger words.
# If the user's text contains any of these words → that mood wins.
MOOD_KEYWORDS = {
    'happy': [
        'happy', 'joyful', 'excited', 'great', 'amazing', 'wonderful',
        'cheerful', 'elated', 'good', 'fantastic', 'awesome', 'glad'
    ],
    'sad': [
        'sad', 'depressed', 'unhappy', 'down', 'miserable', 'heartbroken',
        'cry', 'lonely', 'hopeless', 'gloomy', 'upset', 'grief', 'loss'
    ],
    'energetic': [
        'energetic', 'pumped', 'motivated', 'hyper', 'active', 'workout',
        'gym', 'run', 'dance', 'fired up', 'ready', 'hype'
    ],
    'calm': [
        'calm', 'relaxed', 'chill', 'peaceful', 'quiet', 'serene',
        'tranquil', 'meditate', 'sleepy', 'tired', 'rest', 'unwind'
    ],
    'angry': [
        'angry', 'frustrated', 'mad', 'furious', 'annoyed', 'irritated',
        'rage', 'stress', 'stressed', 'anxious', 'tense', 'overwhelmed'
    ],
    'romantic': [
        'love', 'romantic', 'crush', 'date', 'miss', 'longing',
        'tender', 'heart', 'passion', 'affectionate', 'sweet'
    ],
    'focused': [
        'focus', 'study', 'work', 'concentrate', 'productive', 'coding',
        'thinking', 'creative', 'reading', 'writing', 'deep'
    ],
    'nostalgic': [
        'nostalgic', 'memories', 'throwback', 'old', 'childhood',
        'remember', 'past', 'miss the old', 'vintage'
    ],
    'party': [
        'party', 'celebration', 'night out', 'club', 'drinks',
        'friends', 'weekend', 'vibe', 'lit', 'turn up'
    ],
    'sleep': [
        'sleep', 'sleepy', 'bedtime', 'tired', 'drowsy',
        'night', 'doze', 'rest', 'wind down'
    ],
    'confident': [
        'confident', 'bold', 'powerful', 'strong', 'boss', 'winning',
        'unstoppable', 'motivated', 'determined', 'swagger'
    ],
}


def analyze_mood(text: str) -> str:
    """
    Takes a string of text and returns the best matching mood.
    Example: analyze_mood("I feel so stressed") → "angry"
    """

    # Convert to lowercase so 'Happy' and 'happy' both match
    text_lower = text.lower()

    # ── Step 1: Score each mood by counting keyword matches ──
    scores = {}
    for mood, keywords in MOOD_KEYWORDS.items():
        # Count how many keywords from this mood appear in the text
        score = sum(1 for word in keywords if word in text_lower)
        scores[mood] = score

    # Find the mood with the highest score
    best_mood = max(scores, key=scores.get)

    # ── Step 2: If no keywords matched at all, use sentiment ──
    if scores[best_mood] == 0:
        # TextBlob reads the text and gives a polarity score:
        #   +1.0 = very positive
        #   -1.0 = very negative
        #    0.0 = neutral
        polarity = TextBlob(text).sentiment.polarity

        if polarity >= 0.3:
            return 'happy'       # positive text → happy music
        elif polarity <= -0.3:
            return 'sad'         # negative text → sad music
        else:
            return 'calm'        # neutral text → calm music

    return best_mood
