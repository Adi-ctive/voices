"""Offline text-to-speech with Kokoro (82M, ONNX). Reusable for any project.

  python say.py --list                                   all built-in voices
  python say.py -v af_heart -t "Hello there." -o hi.wav  speak with one voice
  python say.py -v rose -f script.txt -o out.wav         read a text file
  python say.py --make rose --mix af_heart:0.6,bf_emma:0.4 --speed 0.95
                                                         save your own voice (a blend), then use -v rose
Own voices are kept in my_voices.json (name -> blend + speed). Runs on CPU, no internet."""
import argparse, json, os, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

HERE = os.path.dirname(os.path.abspath(__file__))
MINE = os.path.join(HERE, 'my_voices.json')
K = None
def kok():
    global K
    if K is None: K = Kokoro(os.path.join(HERE, 'model', 'kokoro-v1.0.onnx'), os.path.join(HERE, 'model', 'voices-v1.0.bin'))
    return K
def mine():
    return json.load(open(MINE)) if os.path.exists(MINE) else {}
def style(name):
    """voice name -> (style vector or name, speed, lang)"""
    m = mine()
    if name in m:
        v = m[name]; parts = [(k, float(w)) for k, w in v['mix'].items()]
        tot = sum(w for _, w in parts); vec = sum(kok().get_voice_style(k) * (w / tot) for k, w in parts)
        return vec, v.get('speed', 1.0), v.get('lang', 'en-us' if parts[0][0][0] == 'a' else 'en-gb')
    return name, 1.0, 'en-us' if name[0] == 'a' else 'en-gb'
def speak(text, voice, speed=None, out=None):
    vec, sp, lang = style(voice)
    audio, sr = kok().create(text, voice=vec, speed=speed or sp, lang=lang)
    if out: sf.write(out, audio, sr)
    return audio, sr

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('-v', '--voice', default='af_heart'); ap.add_argument('-t', '--text'); ap.add_argument('-f', '--file')
    ap.add_argument('-o', '--out', default='out.wav'); ap.add_argument('--speed', type=float); ap.add_argument('--list', action='store_true')
    ap.add_argument('--make'); ap.add_argument('--mix'); A = ap.parse_args()
    if A.list: print('\n'.join(sorted(kok().get_voices()))); print('own:', ', '.join(mine()) or 'none'); sys.exit()
    if A.make:
        m = mine(); m[A.make] = {'mix': {k: float(w) for k, w in (p.split(':') for p in A.mix.split(','))}, 'speed': A.speed or 1.0}
        json.dump(m, open(MINE, 'w'), indent=1); print('saved', A.make, m[A.make]); sys.exit()
    text = A.text if A.text else open(A.file, encoding='utf-8').read()
    speak(text, A.voice, A.speed, A.out); print('wrote', A.out)
