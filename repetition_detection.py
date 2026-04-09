import librosa
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


def detect_repetitions(y, sr):

    # Segment length = 0.5 seconds
    segment_length = int(0.5 * sr)

    segments = []

    for i in range(0, len(y) - segment_length, segment_length):

        segment = y[i:i + segment_length]

        # Extract MFCC features
        mfcc = librosa.feature.mfcc(y=segment, sr=sr, n_mfcc=13)

        # Average MFCC values
        segments.append(np.mean(mfcc, axis=1))

    repetition_count = 0

    for i in range(len(segments) - 1):

        similarity = cosine_similarity(
            [segments[i]],
            [segments[i + 1]]
        )[0][0]

        # If segments are very similar → repetition
        if similarity > 0.9:
            repetition_count += 1

    return repetition_count