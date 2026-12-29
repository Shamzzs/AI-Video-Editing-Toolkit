import re
from auto_cut import sp, Path, render

def remove(src,dst):
    log=sp.run(['ffmpeg','-nostdin','-i',str(Path(src).resolve()),'-vn','-af',
                'silencedetect=noise=-35dB:d=0.6','-f','null','-'],
               stderr=sp.PIPE,check=True).stderr.decode(errors='replace')
    starts=re.findall(r'silence_start: ([0-9.]+)',log)
    ends=re.findall(r'silence_end: ([0-9.]+)',log)
    if not starts or len(starts)!=len(ends):
        raise ValueError('No complete silence intervals detected')
    parts=[]
    pos=0
    for a,b in zip(starts,ends):
        if float(a)-pos>0.05:
            parts.append((pos,float(a)))
        pos=float(b)
    duration=float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration',
                      '-of','csv=p=0',str(Path(src).resolve())]))
    if duration-pos>0.05:
        parts.append((pos,duration))
    if not parts:
        raise ValueError('Entire clip is silent')
    filters=[]
    for i,(a,b) in enumerate(parts):
        for k in ('v','a'):
            p='a' if k=='a' else ''
            filters.append(f'[0:{k}:0]{p}trim=start={a}:end={b},{p}setpts=PTS-STARTPTS[{k}{i}]')
    links=''.join(f'[v{i}][a{i}]' for i in range(len(parts)))
    filters.append(links+f'concat=n={len(parts)}:v=1:a=1[v][a]')
    render(src,dst,'-filter_complex',';'.join(filters),'-map','[v]','-map','[a]')
