import librosa


def detect_pauses(y, sr):

    # Detect non-silent intervals
    intervals = librosa.effects.split(y, top_db=30)

    pause_segments = []
    total_pause_duration = 0

    previous_end = 0

    for start, end in intervals:

        # If silence exists before speech
        if start > previous_end:

            pause_start = previous_end / sr
            pause_end = start / sr

            pause_segments.append((pause_start, pause_end))

            total_pause_duration += pause_end - pause_start

        previous_end = end

    return pause_segments, total_pause_duration