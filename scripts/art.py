"""Build the profile artwork with Python 3.10+ and no third-party packages."""
from pathlib import Path
from math import sin, cos, pi
from html import escape
import os

ROOT = Path(__file__).resolve().parents[1]
M, V, A = '#41e5c3', '#af99ff', '#ffc46b'
BG, FG, DIM = '#0c1422', '#eff7ff', '#aec0d6'


def save(path, height, title, body, bg=BG):
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {height}" width="1000" height="{height}" role="img">
<title>{escape(title)}</title>
<style>
text{{font-family:'Space Grotesk',Arial,sans-serif}}
.mono{{font-family:'JetBrains Mono',monospace}}
@media (prefers-reduced-motion:no-preference){{
.flow{{stroke-dasharray:8 172;animation:travel 4s linear infinite}}
.reveal{{animation:enter 1.6s ease-out}}
.pulse{{animation:beat 3s ease-in-out infinite alternate}}
}}
@media (prefers-reduced-motion:reduce){{.flow{{display:none}}}}
@keyframes travel{{to{{stroke-dashoffset:-180}}}}
@keyframes enter{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:translateY(0)}}}}
@keyframes beat{{to{{opacity:.35}}}}
</style>
<rect width="100%" height="100%" rx="18" fill="{bg}"/>
{body}
</svg>
"""
    target = ROOT / (path + '.svg')
    if not target.exists() or target.read_text(encoding='utf8') != svg:
        temp = target.with_suffix('.svg.tmp')
        temp.write_text(svg, encoding='utf8', newline='\n')
        os.replace(temp, target)


def label(x, y, value, size=22, color=FG, align='middle', style=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{align}" {style}>{escape(value)}</text>\n'


def dot(x, y, r, color, attrs=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}" {attrs}/>'


def wire(d, color=M, animate=True):
    line = f'<path d="{d}" fill="none" stroke="{color}" '
    return line + 'opacity=".38" stroke-width="2"/>' + (
        line + 'class="flow" stroke-width="3" stroke-linecap="round"/>' if animate else '')


def hero(light):
    bg, ink, teal, purple = ('#f0f7f8', BG, '#00776c', '#6848af') if light else (BG, FG, M, V)
    art = ''
    # Twisted rings form a torus. Cross-links join consecutive slices.
    def point(i, j):
        t, u = i*pi/30, j*pi/6 + i*pi/30
        r = 120 + 48*cos(u)
        return (802 + r*cos(t) + 21*sin(u), 180 + .8*r*sin(t) - 40*sin(u))
    for i in range(60):
        color = purple if i < 30 else teal
        for j in range(12):
            x, y = point(i, j)
            a, b = point(i+1, j)
            c, d = point(i, j+1)
            art += f'<path d="M{a:.0f} {b:.0f}L{x:.0f} {y:.0f} {c:.0f} {d:.0f}" stroke="{color}" opacity=".26" fill="none"/>'
            if (i+j)%4 == 0:
                art += dot(x, y, 2.5 if i%5 else 4, color, 'class="pulse"')
    for j in (2, 8):
        art += wire('M'+' '.join('%.1f,%.1f'%point(i,j) for i in range(61)), teal)
    art += label(48, 74, 'Hari  //  Living AI Lab', 23, teal, 'start', 'class="mono"')
    art += label(46, 173, 'Hari Prasath SM', 73, ink, 'start', 'font-weight="700" letter-spacing="-3" class="reveal"')
    art += label(50, 225, 'AI / ML Engineer', 33, ink, 'start')
    art += wire('M50 266H320Q336 266 348 254L358 244Q370 232 386 232H580Q600 232 625 207L672 160', teal)
    art += dot(50,266,5,teal) + label(50, 316, 'Agents  /  Generative AI  /  ML systems', 21, ink, 'start', 'class="mono"')
    save('assets/hero-'+('light' if light else 'dark'), 360, 'Hari Prasath SM — Living AI Lab', art, bg)


def pipeline(name, stages):
    art = wire('M125 70H875')
    for i, (head, sub) in enumerate(stages):
        x = 125 + 250*i
        color = [M,V,M,A][i]
        art += dot(x,70,37,BG) + dot(x,70,32,'none',f'stroke="{color}" stroke-width="2"')
        if name == 'visioncrafter' and i in (0,2):
            for k in range(25):
                shade = (M,V,A)[(k*k+k//5)%3] if not i else (V,M,A)[k//10]
                art += dot(x-16+k%5*8,54+k//5*8,2 if not i else 3.7,shade)
        else:
            art += label(x,78,f'0{i+1}',22,color,style='class="mono"')
        art += label(x,145,head,26,style='font-weight="bold"') + label(x,179,sub,20,DIM)
    save('projects/'+name,210,' → '.join(s[0] for s in stages),art)


def branches(name, root, nodes):
    h = 72*len(nodes)+36
    art = ''
    for i,(name1,name2) in enumerate(nodes):
        y, color = 54+72*i, (M,V,A)[i%3]
        art += wire(f'M200 {h//2}C290 {h//2} 275 {y} 365 {y}',color)
        art += dot(365,y,6,color) + label(390,y+8,name1,24,color,'start', 'font-weight="bold"')
        art += label(605,y+7,name2,20,FG,'start')
    art += label(36,h//2+10,root,32,FG,'start','font-weight="bold"')
    save(name,h,root+' — '+', '.join(n[0] for n in nodes),art)


def eye():
    art = wire('M45 95Q150 -15 255 95Q150 205 45 95Z')
    art += dot(150,95,42,V) + dot(150,95,25,BG) + dot(162,84,7,FG)
    for x,y in [(45,95),(105,50),(195,50),(255,95),(195,140),(105,140)]:
        art += dot(x,y,6,A)
    art += wire('M265 95H325') + wire('M335 52H695V141H335Z',DIM,False)
    art += '<path d="M335 110H695" stroke="#ffc46b" stroke-dasharray="6 5"/>'
    art += wire('M335 74L370 68 395 72 405 128 418 70 485 74 518 70 545 126 625 126 645 69 695 72')
    art += label(515,36,'Eye aspect ratio',21) + label(515,172,'Illustrative signal',17,DIM)
    art += wire('M705 95H765',A) + label(867,88,'Alert',29,A) + label(867,119,'Sound + visual',20)
    save('projects/blinksense',190,'Eye landmarks, closure threshold and alert',art)


if __name__ == '__main__':
    hero(True)
    hero(False)
    pipeline('agentscholar',[('Plan','Research questions'),('Search','Score sources'),('Synthesize','Compare evidence'),('Write','Cited report')])
    pipeline('visioncrafter',[('Noise','100 dimensions'),('Generator','DCGAN style'),('RGB image','64 × 64 pixels'),('Discriminator','GoogLeNet')])
    branches('projects/healops','FastAPI',[('PostgreSQL','Persistent records'),('Redis','Response cache'),('RabbitMQ','Notification queue')])
    branches('assets/knowledge-graph','Python',[('AgentScholar','LangGraph · LangChain · SQLite'),('VisionCrafter','PyTorch · TensorBoard · Gradio'),('HealOPS','FastAPI · PostgreSQL · Docker'),('BlinkSense','OpenCV · dlib · NumPy')])
    eye()
    save('assets/footer',70,'End of lab notes',wire('M30 35H425L444 20 465 50 490 10 510 60 535 20 555 35H970')+dot(30,35,5,M)+dot(970,35,5,V))
