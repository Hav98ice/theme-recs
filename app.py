from flask import Flask, request, jsonify

app = Flask(__name__)

MOOD_MAP = {
    "happy": {
        "quote_category": "joy",
        "image_category": "sunshine",
        "reason": "When you're happy, uplifting quotes and bright sunny images celebrate and extend that joy."
    },
    "sad": {
        "quote_category": "hope",
        "image_category": "rainbows",
        "reason": "When you're sad, hopeful quotes and colorful rainbow images remind you that brighter days are ahead."
    },
    "stressed": {
        "quote_category": "calm",
        "image_category": "mountains",
        "reason": "When you're stressed, calming quotes and peaceful mountain images help bring perspective."
    },
    "calm": {
        "quote_category": "mindfulness",
        "image_category": "ocean",
        "reason": "When you're calm, mindfulness quotes and serene ocean images deepen that sense of peace."
    },
    "excited": {
        "quote_category": "adventure",
        "image_category": "cityscapes",
        "reason": "When you're excited, adventurous quotes and vibrant cityscape images match your energy."
    },
    "motivated": {
        "quote_category": "inspiration",
        "image_category": "peaks",
        "reason": "When you're motivated, inspirational quotes and summit images fuel your drive to reach new heights."
    },
    "anxious": {
        "quote_category": "reassurance",
        "image_category": "forests",
        "reason": "When you're anxious, reassuring quotes and grounding forest images help settle your mind."
    },
    "bored": {
        "quote_category": "curiosity",
        "image_category": "space",
        "reason": "When you're bored, curiosity-sparking quotes and vast space images open your mind to new possibilities."
    }
}


def make_error(error, message):
    """helper function for error response"""
    return jsonify({
        "success": False,
        "error": error,
        "message": message
    }), 400


@app.route('/recommendations', methods=['GET'])
def get_recommendations():
    """
    Get theme recommendations based on user mood.

    Query Parameters:
        - mood (required): The user's current mood

    Returns:
        - quote_category and image_category matching the mood
    """

    mood = request.args.get('mood')

    if not mood:
        return jsonify({
            "success": False,
            "error_code": "MISSING_MOOD",
            "message": "Query parameter 'mood' is required."
        }), 400

    mood = mood.lower().strip()

    if mood not in MOOD_MAP:
        return jsonify({
            "success": False,
            "error_code": "INVALID_MOOD",
            "message": f"'{mood}' is not a recognized mood.",
            "valid_moods": list(MOOD_MAP.keys())
        }), 400

    entry = MOOD_MAP[mood]

    return jsonify({
        "success": True,
        "mood": mood,
        "reason": entry["reason"],
        "quote_category": entry["quote_category"],
        "image_category": entry["image_category"]
    }), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002, debug=True)
