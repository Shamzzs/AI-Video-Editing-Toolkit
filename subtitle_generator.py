def timestamp(t):
    h,r=divmod(round(t*1000),3600000)
    m,r=divmod(r,60000)
    s,ms=divmod(r,1000)
    return f'{h:02}:{m:02}:{s:02},{ms:03}'

def subtitles(src,dst):
    from faster_whisper import WhisperModel
    segments,_=WhisperModel('small',device='cpu',compute_type='int8').transcribe(src)
    with open(dst,'x',encoding='utf-8') as out:
        for i,s in enumerate(segments,1):
            out.write(f'{i}\n{timestamp(s.start)} --> {timestamp(s.end)}\n{s.text.strip()}\n\n')
