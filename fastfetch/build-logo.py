#!/usr/bin/env python3
# Builds unit01.ans (truecolor half-block logo) from unit01.pix.
# unit01.pix is the LEFT half of the pixel map; it is mirrored. Letters = palette below, . = empty.
# Usage: ./build-logo.py              writes unit01.ans (the original Unit-01 colours)
#        ./build-logo.py --template   writes the pattern template (colours = palette tokens), so the
#                                     head takes on whatever theme pattern (SUPER+ALT+P) applies
import sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PAL={'K':(30,20,56),'V':(155,93,229),'D':(94,53,168),'L':(200,160,255),'G':(158,240,26),'g':(95,160,16),'Y':(232,255,106),'P':(241,91,181),'p':(150,50,120)}
# armour = accent family, the berserk-green trim = accent2, eyes = a bright accent2
TOK={'K':'mix(bg,deep,0.3)','V':'accent','D':'deep','L':'soft','G':'accent2','g':'mix(accent2,bg,0.4)',
     'Y':'mix(accent2,white,0.55)','P':'alert','p':'mix(alert,bg,0.4)'}
template = '--template' in sys.argv
if template:
    out_path = os.path.expanduser('~/.config/pattern/templates/fastfetch-logo.ans')
    C = {k: '{{%s.ansi}}' % v for k, v in TOK.items()}
else:
    out_path = 'unit01.ans'
    C = {k: '%d;%d;%d' % v for k, v in PAL.items()}
L=[l.rstrip('\n') for l in open('unit01.pix') if not l.startswith('#')]
HW=max(len(l) for l in L); rows=[]
for l in L:
    l=l.ljust(HW,".")[:HW]; rows.append(l+l[::-1])
H=len(rows); W=2*HW
grid=[list(r) for r in rows]
if H%2: grid.append(['.']*W); H+=1
out=[]
for y in range(0,H,2):
    s=''
    for x in range(W):
        a,b=grid[y][x],grid[y+1][x]
        if a=='.' and b=='.': s+='\x1b[0m '
        elif a=='.': s+='\x1b[0m\x1b[38;2;%sm▄'%C[b]
        elif b=='.': s+='\x1b[0m\x1b[38;2;%sm▀'%C[a]
        elif a==b: s+='\x1b[0m\x1b[38;2;%sm█'%C[a]
        else: s+='\x1b[38;2;%sm\x1b[48;2;%sm▀'%(C[a],C[b])
    out.append(s+'\x1b[0m')
open(out_path,'w').write('\n'.join(out)+'\n')
