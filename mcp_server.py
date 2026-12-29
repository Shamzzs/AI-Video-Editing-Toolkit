from pathlib import Path
from uuid import uuid4
from mcp.server.fastmcp import FastMCP
from auto_cut import trim

app=FastMCP('Local video clips')
folder=Path(__file__).resolve().parent/'media'
folder.mkdir(exist_ok=True)

@app.tool()
def make_clip(filename:str,start:float=0,length:float=15)->str:
    """Trim a local MP4 in the media folder. Returns the new filename."""
    src=(folder/filename).resolve()
    if src.parent!=folder or src.suffix.lower()!='.mp4' or not src.is_file():
        raise ValueError('Choose an MP4 inside media')
    if not (0<=start and 0<length<=600):
        raise ValueError('Clips must be at most 600 seconds')
    dst=folder/(uuid4().hex+'.mp4')
    trim(src,dst,start,length)
    return dst.name

if __name__=='__main__':
    app.run(transport='stdio')
