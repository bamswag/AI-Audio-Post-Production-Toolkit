from pydub import AudioSegment
from pydub.silence import split_on_silence


def trim_silence(input_file, output_file, silence_thresh=-40, min_silence_len=500, keep_silence=200):


    # Load the audio file
    audio = AudioSegment.from_file(input_file)

    # Split the audio into chunks based on silence
    chunks = split_on_silence(
        audio,
        min_silence_len=min_silence_len,
        silence_thresh=silence_thresh,
        keep_silence=keep_silence
    )

    if len(chunks) == 0:
        print("No non-silent sections detected. Try adjusting the threshold.")
        return

    # Combine all chunks into one audio segment
    output_audio = AudioSegment.empty(

    )

    for chunk in chunks:
        output_audio += chunk

    output_audio.export(output_file, format="wav")

    print(f"Silence removed. Output saved as {output_file}")


if __name__ == "__main__":
    # Input and output file paths
    input_path = "input.wav"
    output_path = "output_trimmed.wav"

    # Run the silence trimming function
    trim_silence(
        input_file=input_path,
        output_file=output_path,
        silence_thresh=-40,
        min_silence_len=500,
        keep_silence=200
    )
