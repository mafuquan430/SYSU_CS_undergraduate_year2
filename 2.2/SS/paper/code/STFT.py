import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np

audio_path = r'C:\Users\86157\Desktop\SS\paper\test.mp3'  
audio, sr = librosa.load(audio_path, sr=None)

n_fft = 2048
hop_length = 512
window = 'hann'

D = librosa.stft(audio, n_fft=n_fft, hop_length=hop_length, window=window)

D_db = librosa.amplitude_to_db(np.abs(D), ref=np.max)

fig, ax = plt.subplots(2, 1, figsize=(10, 6))

ax[0].plot(audio)
ax[0].set_title('Original Speech Signal')
ax[0].set_xlabel('Time (s)')
ax[0].set_ylabel('Amplitude')

librosa.display.specshow(D_db, sr=sr, x_axis='time', y_axis='log', ax=ax[1], hop_length=hop_length)
ax[1].set_title('Magnitude Spectrogram (dB)')
ax[1].set_xlabel('Time (s)')
ax[1].set_ylabel('Frequency (Hz)')

cbar = fig.colorbar(librosa.display.specshow(D_db, sr=sr, x_axis='time', y_axis='log', hop_length=hop_length), ax=ax[1], format='%+2.0f dB')
cbar.set_label('Magnitude (dB)')

plt.tight_layout()

plt.savefig('stft_spectrogram.png')  

plt.show()