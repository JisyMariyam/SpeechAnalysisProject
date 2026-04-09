import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np 



def show_spectrogram(y, sr):

    # Create spectrogram
    spectrogram = librosa.amplitude_to_db(
        abs(librosa.stft(y)), ref=np.max
    )

    plt.figure(figsize=(10, 4))

    librosa.display.specshow(
        spectrogram,
        sr=sr,
        x_axis='time',
        y_axis='log'
    )

    plt.colorbar(format='%+2.0f dB')

    plt.title("Speech Spectrogram")

    plt.tight_layout()

    plt.show()