import sqlite3

def init_db():
    conn = sqlite3.connect('songs.db')
    cursor = conn.cursor()
    
    # Create table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS songs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            artist TEXT NOT NULL,
            genre TEXT,
            emotion TEXT NOT NULL,
            audio_url TEXT NOT NULL
        )
    ''')
    
    # Initial Data - Using royalty-free and open-source music
    songs = [
        # Happy
        ("Sunny Days", "Bensound", "Pop", "happy", "https://www.bensound.com/bensound-music/bensound-sunny.mp3"),
        ("Happy Rock", "Bensound", "Rock", "happy", "https://www.bensound.com/bensound-music/bensound-happyrock.mp3"),
        ("Upbeat Party", "Bensound", "Electronic", "happy", "https://www.bensound.com/bensound-music/bensound-ukulele.mp3"),
        
        # Sad
        ("Sadness", "Bensound", "Ambient", "sad", "https://www.bensound.com/bensound-music/bensound-sadday.mp3"),
        ("Slow Motion", "Bensound", "Piano", "sad", "https://www.bensound.com/bensound-music/bensound-slowmotion.mp3"),
        ("Memories", "Bensound", "Emotional", "sad", "https://www.bensound.com/bensound-music/bensound-memories.mp3"),
        
        # Angry
        ("Aggressive Rock", "Bensound", "Rock", "angry", "https://www.bensound.com/bensound-music/bensound-extremeaction.mp3"),
        ("Energy", "Bensound", "Electronic", "angry", "https://www.bensound.com/bensound-music/bensound-energy.mp3"),
        ("Punky", "Bensound", "Punk Rock", "angry", "https://www.bensound.com/bensound-music/bensound-punky.mp3"),
        
        # Neutral
        ("Relaxing", "Bensound", "Ambient", "neutral", "https://www.bensound.com/bensound-music/bensound-relaxing.mp3"),
        ("Piano Moment", "Bensound", "Classical", "neutral", "https://www.bensound.com/bensound-music/bensound-pianomoment.mp3"),
        ("Acoustic Breeze", "Bensound", "Acoustic", "neutral", "https://www.bensound.com/bensound-music/bensound-acousticbreeze.mp3"),
        
        # Surprise
        ("Epic", "Bensound", "Cinematic", "surprise", "https://www.bensound.com/bensound-music/bensound-epic.mp3"),
        ("Funkyelement", "Bensound", "Funk", "surprise", "https://www.bensound.com/bensound-music/bensound-funkyelement.mp3"),
        
        # Fear
        ("Scary", "Bensound", "Dark", "fear", "https://www.bensound.com/bensound-music/bensound-deepblue.mp3"),
        ("Thriller Time", "Bensound", "Suspense", "fear", "https://www.bensound.com/bensound-music/bensound-thejazzpiano.mp3"),
        
        # Disgust
        ("Groovy Hip Hop", "Bensound", "Hip Hop", "disgust", "https://www.bensound.com/bensound-music/bensound-groovyhiphop.mp3"),
        ("Strange", "Bensound", "Experimental", "disgust", "https://www.bensound.com/bensound-music/bensound-dubstep.mp3")
    ]
    
    # Clear existing data to avoid duplicates on re-run
    cursor.execute('DELETE FROM songs')
    
    cursor.executemany('INSERT INTO songs (title, artist, genre, emotion, audio_url) VALUES (?, ?, ?, ?, ?)', songs)
    
    conn.commit()
    conn.close()
    print("Database initialized successfully.")

if __name__ == '__main__':
    init_db()
