import subprocess as sp
from pathlib import Path

def render(src, dst, *args):
    sp.run(['ffmpeg','-nostdin','-v','error','-n','-i',str(Path(src).resolve()),*args,
            '-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac',str(Path(dst).resolve())],check=True)

def trim(src,dst,start,length):
    if start<0 or length<=0:
        raise ValueError('Invalid clip range')
    render(src,dst,'-ss',str(start),'-t',str(length))
