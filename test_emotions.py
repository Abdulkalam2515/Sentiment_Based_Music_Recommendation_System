import sqlite3
from fer import FER

# Check what emotions the FER library uses
detector = FER(mtcnn=False)
print("FER Library emotions:")
print(detector.emotions)

# Check database emotions
conn = sqlite3.connect('songs.db')
cursor = conn.cursor()
cursor.execute('SELECT DISTINCT emotion FROM songs ORDER BY emotion')
db_emotions = [row[0] for row in cursor.fetchall()]
print("\nDatabase emotions:")
print(db_emotions)

# Check for mismatches
print("\nChecking for mismatches...")
fer_emotions = ['angry', 'disgust', 'fear', 'happy', 'sad', 'surprise', 'neutral']
for emotion in fer_emotions:
    if emotion in db_emotions:
        print(f"✓ {emotion} - OK")
    else:
        print(f"✗ {emotion} - MISSING IN DATABASE")

conn.close()
