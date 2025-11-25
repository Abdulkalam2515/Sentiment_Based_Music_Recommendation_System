document.addEventListener('DOMContentLoaded', () => {
    const video = document.getElementById('videoElement');
    const canvas = document.getElementById('canvasElement');
    const startBtn = document.getElementById('startCameraBtn');
    const captureBtn = document.getElementById('captureBtn');
    const uploadBtn = document.getElementById('uploadBtn');
    const fileInput = document.getElementById('imageUpload');
    const cameraPlaceholder = document.getElementById('cameraPlaceholder');

    const detectedEmotionEl = document.getElementById('detectedEmotion');
    const confidenceLevelEl = document.getElementById('confidenceLevel');
    const playlistEl = document.getElementById('playlist');

    const audioContainer = document.getElementById('audioContainer');
    const npTitle = document.getElementById('npTitle');
    const npArtist = document.getElementById('npArtist');
    const audioPlayer = document.getElementById('audioPlayer');
    const playPauseBtn = document.getElementById('playPauseBtn');
    const volumeSlider = document.getElementById('volumeSlider');
    const progressBar = document.getElementById('progressBar');
    const currentTimeEl = document.getElementById('currentTime');
    const durationEl = document.getElementById('duration');

    let stream = null;
    let currentSong = null;

    // Camera handling
    startBtn.addEventListener('click', async () => {
        try {
            stream = await navigator.mediaDevices.getUserMedia({ video: true });
            video.srcObject = stream;
            cameraPlaceholder.style.display = 'none';
            captureBtn.disabled = false;
            startBtn.innerHTML = '<span class="material-icons-round">videocam_off</span> Stop Camera';
            startBtn.onclick = stopCamera;
        } catch (err) {
            console.error("Error accessing camera:", err);
            alert("Could not access camera. Please allow permissions.");
        }
    });

    function stopCamera() {
        if (stream) {
            stream.getTracks().forEach(track => track.stop());
            video.srcObject = null;
            cameraPlaceholder.style.display = 'flex';
            captureBtn.disabled = true;
            startBtn.innerHTML = '<span class="material-icons-round">videocam</span> Start Camera';
            startBtn.onclick = function () { startBtn.click(); }; // Re-bind original handler logic
            window.location.reload();
        }
    }

    // Capture Image
    captureBtn.addEventListener('click', () => {
        const context = canvas.getContext('2d');
        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;
        context.drawImage(video, 0, 0, canvas.width, canvas.height);

        const imageData = canvas.toDataURL('image/jpeg');
        processImage(imageData);
    });

    // Upload Image
    uploadBtn.addEventListener('click', () => fileInput.click());

    fileInput.addEventListener('change', (e) => {
        const file = e.target.files[0];
        if (file) {
            const reader = new FileReader();
            reader.onload = (e) => {
                processImage(e.target.result);
                // Also show the uploaded image in the video area for feedback
                video.srcObject = null;
                video.poster = e.target.result;
                cameraPlaceholder.style.display = 'none';
            };
            reader.readAsDataURL(file);
        }
    });

    async function processImage(base64Image) {
        detectedEmotionEl.innerText = "Analyzing...";
        confidenceLevelEl.style.width = "0%";

        try {
            // 1. Predict Emotion
            const predictResponse = await fetch('/predict_emotion', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ image: base64Image })
            });

            const predictData = await predictResponse.json();

            if (predictData.error) {
                detectedEmotionEl.innerText = "Error";
                alert(predictData.error);
                return;
            }

            const emotion = predictData.emotion;
            const score = predictData.score;

            detectedEmotionEl.innerText = emotion;
            confidenceLevelEl.style.width = `${score * 100}%`;

            // 2. Get Recommendations
            const recommendResponse = await fetch('/recommend_music', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ emotion: emotion })
            });

            const recommendData = await recommendResponse.json();
            updatePlaylist(recommendData.songs);

        } catch (err) {
            console.error(err);
            detectedEmotionEl.innerText = "Error";
        }
    }

    function updatePlaylist(songs) {
        playlistEl.innerHTML = '';

        if (!songs || songs.length === 0) {
            playlistEl.innerHTML = '<div class="empty-state"><p>No songs found.</p></div>';
            return;
        }

        songs.forEach(song => {
            const div = document.createElement('div');
            div.className = 'song-item';
            div.onclick = () => playSong(song);
            div.innerHTML = `
                <div class="song-icon">
                    <span class="material-icons-round">play_arrow</span>
                </div>
                <div class="song-info">
                    <span class="song-title">${song.title}</span>
                    <span class="song-artist">${song.artist}</span>
                </div>
                <span class="song-duration">${song.genre}</span>
            `;
            playlistEl.appendChild(div);
        });
    }

    function playSong(song) {
        currentSong = song;
        audioContainer.style.display = 'flex';
        npTitle.innerText = song.title;
        npArtist.innerText = song.artist;

        // Load and play audio
        audioPlayer.src = song.audio_url;
        audioPlayer.load();
        audioPlayer.play();

        // Update active state in UI
        document.querySelectorAll('.song-item').forEach(item => {
            item.classList.remove('playing');
            item.querySelector('.material-icons-round').innerText = 'play_arrow';
        });

        // Find the clicked element
        Array.from(playlistEl.children).forEach(child => {
            if (child.querySelector('.song-title').innerText === song.title) {
                child.classList.add('playing');
                child.querySelector('.material-icons-round').innerText = 'equalizer';
            }
        });
    }

    // Audio Player Controls
    playPauseBtn.addEventListener('click', () => {
        if (audioPlayer.paused) {
            audioPlayer.play();
            playPauseBtn.querySelector('.material-icons-round').innerText = 'pause';
        } else {
            audioPlayer.pause();
            playPauseBtn.querySelector('.material-icons-round').innerText = 'play_arrow';
        }
    });

    // Update play/pause button icon when audio plays/pauses
    audioPlayer.addEventListener('play', () => {
        playPauseBtn.querySelector('.material-icons-round').innerText = 'pause';
    });

    audioPlayer.addEventListener('pause', () => {
        playPauseBtn.querySelector('.material-icons-round').innerText = 'play_arrow';
    });

    // Volume control
    volumeSlider.addEventListener('input', (e) => {
        audioPlayer.volume = e.target.value / 100;
    });

    // Progress bar
    audioPlayer.addEventListener('timeupdate', () => {
        if (audioPlayer.duration) {
            const progress = (audioPlayer.currentTime / audioPlayer.duration) * 100;
            progressBar.value = progress;
            currentTimeEl.innerText = formatTime(audioPlayer.currentTime);
            durationEl.innerText = formatTime(audioPlayer.duration);
        }
    });

    progressBar.addEventListener('input', (e) => {
        const time = (e.target.value / 100) * audioPlayer.duration;
        audioPlayer.currentTime = time;
    });

    // Format time helper
    function formatTime(seconds) {
        if (isNaN(seconds)) return '0:00';
        const mins = Math.floor(seconds / 60);
        const secs = Math.floor(seconds % 60);
        return `${mins}:${secs.toString().padStart(2, '0')}`;
    }

    // Auto-play next song when current finishes
    audioPlayer.addEventListener('ended', () => {
        const allSongs = playlistEl.querySelectorAll('.song-item');
        const currentIndex = Array.from(allSongs).findIndex(item =>
            item.classList.contains('playing')
        );

        if (currentIndex >= 0 && currentIndex < allSongs.length - 1) {
            allSongs[currentIndex + 1].click();
        }
    });
});
