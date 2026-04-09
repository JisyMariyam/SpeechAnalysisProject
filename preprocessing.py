import librosa


def load_audio(file_path):

    # Load audio file
    y, sr = librosa.load(file_path, sr=None)

    # Normalize audio volume
    y = librosa.util.normalize(y)

    return y, sr