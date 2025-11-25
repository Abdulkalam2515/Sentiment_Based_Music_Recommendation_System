import sqlite3

conn = sqlite3.connect('songs.db')
cursor = conn.cursor()

# Check total songs
cursor.execute('SELECT COUNT(*) FROM songs')
total = cursor.fetchone()[0]
print(f'Total songs in database: {total}')

# Check songs by emotion
cursor.execute('SELECT emotion, COUNT(*) FROM songs GROUP BY emotion')
print('\nSongs by emotion:')
for row in cursor.fetchall():
    print(f'  {row[0]}: {row[1]} songs')

# Show sample songs
print('\nSample songs:')
cursor.execute('SELECT title, artist, emotion FROM songs LIMIT 5')
for row in cursor.fetchall():
    print(f'  {row[2]}: {row[0]} by {row[1]}')

conn.close()
