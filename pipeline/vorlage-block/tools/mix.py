#!/usr/bin/env python3
"""Frames + Stimme + Musik -> out.mp4 (1080x1920, 24 fps). Aufruf im Arbeitsordner: mix.py [ausgabe.mp4]"""
import json,subprocess,sys,os
out=sys.argv[1] if len(sys.argv)>1 else 'out.mp4';FPS=24
t=json.load(open('assets/vo/timing.json'));st=json.load(open('story.json',encoding='utf-8'));ids=[s['id'] for s in st['scenes']]
total=sum(t[i]['slot'] for i in ids);root=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
bgm=os.path.join(root,'sound','bgm-in-this-town.mp3')
ins=''.join(f' -i assets/vo/{i}.mp3' for i in ids);n=len(ids)
fl=''.join(f'[{k+1}:a]adelay={int(t[i]["start"]*1000)}|{int(t[i]["start"]*1000)},volume=1.3[v{k}];' for k,i in enumerate(ids))
fl+=''.join(f'[v{k}]' for k in range(n))+f'amix=inputs={n}:normalize=0[voice];[{n+1}:a]loudnorm=I=-16,volume=0.18[bg];[voice][bg]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.5:level=false,loudnorm=I=-15:TP=-2:LRA=11,volume=-1dB,atrim=0:{total:.2f}[a]'
cmd=f'ffmpeg -v error -y -framerate {FPS} -i frames/f%05d.jpg{ins} -stream_loop -1 -i "{bgm}" -filter_complex "{fl}" -map 0:v -map "[a]" -vf "scale=1080:1920:flags=lanczos,format=yuv420p" -c:v libx264 -preset veryfast -crf 23 -c:a aac -b:a 192k -movflags +faststart -t {total:.2f} "{out}"'
subprocess.run(cmd,shell=True,check=True);print('fertig',out,round(total,1),'s')
