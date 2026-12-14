# voices

Offline text to speech with Kokoro, 82M parameters, ONNX. Runs on CPU with no internet.

I built this because every project I was working on needed a voice and I did not want
six different setups, or a cloud bill, or a different voice each time.

## Use

```
python say.py --list                                    every built-in voice
python say.py -v af_heart -t "Hello there." -o hi.wav   speak a line
python say.py -v rose -f script.txt -o out.wav          read a text file
```

## Making your own voice

A voice here is a blend of the built-in ones plus a speed. Save one and it becomes a
name you can use anywhere.

```
python say.py --make rose --mix af_heart:0.6,bf_emma:0.4 --speed 0.95
python say.py -v rose -t "Now it is mine." -o mine.wav
```

Saved blends live in `my_voices.json`.

## Setup

Needs `kokoro-onnx`, `numpy` and `soundfile`. Put `kokoro-v1.0.onnx` and
`voices-v1.0.bin` in `model/`, which is not committed because the weights are large.

`make_compare.py` renders the same line in every voice so you can pick one by ear.
