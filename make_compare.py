import sys, os, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '.'); import say
V = ['af_heart','af_bella','af_nicole','af_sky','af_sarah','af_nova','af_jessica','af_river','af_alloy','af_aoede','af_kore','bf_emma','bf_isabella','bf_alice','bf_lily']
TXT = "Hi, I'm here. Here's what I found. For every pixel in every picture, we want to know how far away it is. A picture with this information is called a depth map."
F = lambda s, w='segoeui': ImageFont.truetype(f'C:/Windows/Fonts/{w}.ttf', s)
segs = []
for i, v in enumerate(V, 1):
    a, sr = say.speak(TXT, v, out=f'samples/{i:02d}_{v}.wav')
    pad = np.zeros(int(sr * 0.6), np.float32); a = np.concatenate([pad, a, pad]); sf.write('samples/_tmp.wav', a, sr)
    im = Image.new('RGB', (1280, 720), (16, 19, 26)); d = ImageDraw.Draw(im)
    d.text((640, 250), f'Voice {i} of {len(V)}', font=F(48, 'segoeuib'), fill=(255, 146, 60), anchor='mm')
    d.text((640, 360), v, font=F(84, 'segoeuib'), fill=(236, 239, 245), anchor='mm')
    d.text((640, 460), 'American' if v[0] == 'a' else 'British', font=F(40), fill=(150, 158, 176), anchor='mm')
    im.save('samples/_card.png'); out = f'samples/_seg{i:02d}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-i','samples/_card.png','-i','samples/_tmp.wav','-c:v','libx264','-tune','stillimage','-pix_fmt','yuv420p','-r','25','-c:a','aac','-ar','48000','-ac','2','-shortest',out], check=True)
    segs.append(out); print(i, v, round(len(a) / sr, 1), 's', flush=True)
open('samples/_list.txt', 'w').write(''.join(f"file '{os.path.basename(s)}'\n" for s in segs))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','samples/_list.txt','-c','copy','voice_compare.mp4'], check=True)
for f in os.listdir('samples'):
    if f.startswith('_'): os.remove('samples/' + f)
print('done')
