import argparse
from auto_cut import trim
from silence_remover import remove
from subtitle_generator import subtitles

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices=['trim','silence','subs'])
    parser.add_argument('source')
    parser.add_argument('output')
    parser.add_argument('--start',type=float,default=0)
    parser.add_argument('--length',type=float,default=15)
    a=parser.parse_args()
    if a.action=='trim':
        trim(a.source,a.output,a.start,a.length)
    elif a.action=='silence':
        remove(a.source,a.output)
    else:
        subtitles(a.source,a.output)
