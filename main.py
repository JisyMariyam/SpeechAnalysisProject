from preprocessing import load_audio
from pause_detection import detect_pauses
from repetition_detection import detect_repetitions
from visualization import show_spectrogram


def analyze_audio(audio_file):

    y, sr = load_audio(audio_file)

    pause_segments, total_pause = detect_pauses(y, sr)

    repetition_count = detect_repetitions(y, sr)

    print("\nFile:", audio_file)

    print("\nPause Segments:")
    for start, end in pause_segments:
        print(f"[{round(start,2)}s – {round(end,2)}s]")

    print("\nTotal Pause Duration:", round(total_pause, 2), "seconds")

    print("\nRepetitions Detected:", repetition_count)

    # Show spectrogram
    show_spectrogram(y, sr)


def main():

    audio_file = "sample_audio/sample.wav"

    analyze_audio(audio_file)


if __name__ == "__main__":
    main()