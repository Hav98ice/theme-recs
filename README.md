# Theme Recommendation Microservice

## Description

This microservice recommends quote and image categories based on the user's current mood. It accepts a mood string and returns matching content categories along with a reason for the recommendation.

**Developers:** Hunter Havice

---

## Communication Contract

### How to REQUEST Data

**Endpoint:** `GET /recommendations`

**Request Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| mood | string | Yes | The user's current mood (e.g. "stressed", "happy") |

**Valid moods:** `happy`, `sad`, `stressed`, `calm`, `excited`, `motivated`, `anxious`, `bored`

**Example Request (Python):**

```python
import requests

url = "http://localhost:5002/recommendations"
params = {"mood": "stressed"}

response = requests.get(url, params=params)
```

---

### How to RECEIVE Data

**Response Format:** JSON

**Response Fields (success):**

| Field | Type | Description |
|-------|------|-------------|
| success | boolean | True if recommendation was found |
| mood | string | The normalized mood that was looked up |
| reason | string | Explanation for the recommendation |
| quote_category | string | Recommended category for quote lookup |
| image_category | string | Recommended category for image lookup |

**Response Fields (error):**

| Field | Type | Description |
|-------|------|-------------|
| success | boolean | False on error |
| error_code | string | Machine-readable error code |
| message | string | Human-readable error description |
| valid_moods | array | (INVALID_MOOD only) List of accepted moods |

**Example Response (success):**

```json
{
    "success": true,
    "mood": "stressed",
    "reason": "When you're stressed, calming quotes and peaceful mountain images help bring perspective.",
    "quote_category": "calm",
    "image_category": "mountains"
}
```

**Example Response (missing mood):**

```json
{
    "success": false,
    "error_code": "MISSING_MOOD",
    "message": "Query parameter 'mood' is required."
}
```

**Example Response (invalid mood):**

```json
{
    "success": false,
    "error_code": "INVALID_MOOD",
    "message": "'grumpy' is not a recognized mood.",
    "valid_moods": ["happy", "sad", "stressed", "calm", "excited", "motivated", "anxious", "bored"]
}
```

---

## UML Sequence Diagram

```
┌─────────────────┐                      ┌────────────────────────┐
│  Main Program   │                      │ Theme Recs Microservice │
│  (Client)       │                      │   (localhost:5002)     │
└────────┬────────┘                      └──────────┬─────────────┘
         │                                          │
         │  GET /recommendations?mood=stressed      │
         │─────────────────────────────────────────>│
         │                                          │
         │                                          │ validate mood
         │                                          │ lookup MOOD_MAP
         │                                          │
         │  200 OK                                  │
         │  {success: true, quote_category: "calm"} │
         │<─────────────────────────────────────────│
         │                                          │
         │                                          │
         │  GET /recommendations  (missing mood)    │
         │─────────────────────────────────────────>│
         │                                          │
         │  400 Bad Request                         │
         │  {success: false, error_code: "MISSING_MOOD"}  │
         │<─────────────────────────────────────────│
         │                                          │
```

---

## Running the Microservice

1. Install dependencies:
   ```
   pip install flask
   ```

2. Start the microservice:
   ```
   python app.py
   Or:
   py app.py
   ```

3. Run the test program (in a new terminal):
   ```
   python test_program.py
   Or:
   py test_program.py
   ```

---

## Status Codes

| Code | Meaning |
|------|---------|
| 200 | Success — recommendation returned |
| 400 | Bad Request (missing or unrecognized mood) |
