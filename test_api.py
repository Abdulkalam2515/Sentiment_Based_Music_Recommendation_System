import requests
import json

# Test the recommend_music endpoint directly
url = 'http://localhost:5000/recommend_music'
test_emotions = ['happy', 'sad', 'angry', 'neutral']

print("Testing /recommend_music endpoint...")
print("=" * 50)

for emotion in test_emotions:
    try:
        response = requests.post(url, json={'emotion': emotion}, timeout=5)
        print(f"\nEmotion: {emotion}")
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Songs returned: {len(data.get('songs', []))}")
            if data.get('songs'):
                print(f"First song: {data['songs'][0]['title']} by {data['songs'][0]['artist']}")
                print(f"Audio URL present: {'audio_url' in data['songs'][0]}")
        else:
            print(f"Error: {response.text}")
    except requests.exceptions.ConnectionError:
        print(f"\n❌ Cannot connect to Flask server at {url}")
        print("Make sure Flask app is running with: python app.py")
        break
    except Exception as e:
        print(f"Error: {str(e)}")

print("\n" + "=" * 50)
