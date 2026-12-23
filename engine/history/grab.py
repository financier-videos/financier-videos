#!/usr/bin/env python3
"""turn the rotated Chrome zoom captures into upright stills. usage: grab.py DEST name=capture_id ..  (capture_id = part of the file name in /tmp/claude-tool-results)"""
import sys,glob,os
from PIL import Image
d=sys.argv[1]; os.makedirs(d,exist_ok=True)
for a in sys.argv[2:]:
    n,c=a.split('='); f=glob.glob(f'/tmp/claude-tool-results/*/*{c}*')[0]
    im=Image.open(f).convert('RGB').rotate(-90,expand=True); im.save(f'{d}/{n}.png'); print(n,im.size)
