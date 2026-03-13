import requests

# Base URL for the microservice
BASE_URL = "http://localhost:5002"
RECOMMENDATIONS_URL = f"{BASE_URL}/recommendations"


def test_valid_mood_stressed():
    """Test that a valid mood 'stressed' returns correct categories."""

    print("=" * 50)
    print("TEST 1: Valid Mood - stressed")
    print("=" * 50)

    url = RECOMMENDATIONS_URL
    params = {"mood": "stressed"}

    print(f"Request URL: {url}")
    print(f"Request Params: {params}")
    print()

    response = requests.get(url, params=params)

    print(f"Response Status: {response.status_code}")
    print(f"Response Body: {response.json()}")
    print()


def test_valid_mood_happy():
    """Test that a valid mood 'happy' returns success=True."""

    print("=" * 50)
    print("TEST 2: Valid Mood - happy")
    print("=" * 50)

    url = RECOMMENDATIONS_URL
    params = {"mood": "happy"}

    print(f"Request URL: {url}")
    print(f"Request Params: {params}")
    print()

    response = requests.get(url, params=params)

    print(f"Response Status: {response.status_code}")
    print(f"Response Body: {response.json()}")
    print()


def test_case_insensitive():
    """Test that mood lookup is case-insensitive (STRESSED == stressed)."""

    print("=" * 50)
    print("TEST 3: Case Insensitive Mood Lookup")
    print("=" * 50)

    url = RECOMMENDATIONS_URL
    params = {"mood": "STRESSED"}

    print(f"Request URL: {url}")
    print(f"Request Params: {params}")
    print()

    response = requests.get(url, params=params)

    print(f"Response Status: {response.status_code}")
    print(f"Response Body: {response.json()}")
    print()


def test_missing_mood():
    """Test error handling when mood parameter is missing."""

    print("=" * 50)
    print("TEST 4: Missing Mood Parameter")
    print("=" * 50)

    url = RECOMMENDATIONS_URL

    print(f"Request URL: {url}")
    print(f"Request Params: (none)")
    print()

    response = requests.get(url)

    print(f"Response Status: {response.status_code}")
    print(f"Response Body: {response.json()}")
    print()


def test_invalid_mood():
    """Test error handling when mood is not recognized."""

    print("=" * 50)
    print("TEST 5: Invalid Mood - grumpy")
    print("=" * 50)

    url = RECOMMENDATIONS_URL
    params = {"mood": "grumpy"}

    print(f"Request URL: {url}")
    print(f"Request Params: {params}")
    print()

    response = requests.get(url, params=params)

    print(f"Response Status: {response.status_code}")
    print(f"Response Body: {response.json()}")
    print()


if __name__ == '__main__':
    print("\n*** THEME RECOMMENDATION MICROSERVICE - TEST PROGRAM ***\n")

    test_valid_mood_stressed()
    test_valid_mood_happy()
    test_case_insensitive()
    test_missing_mood()
    test_invalid_mood()

    print("=" * 50)
    print("ALL TESTS COMPLETED")
    print("=" * 50)
