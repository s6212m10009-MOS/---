"""โลโก้ขนานไฟ 168 -> khananfai168-*.svg (ตัวอักษรเป็นเส้นแล้ว ไม่ต้องมีฟอนต์)

ต้องมี: pip install uharfbuzz fonttools brotli และแตก npm pack @fontsource/prompt ไว้ที่ pf/
"""
import math,re,os,sys
import uharfbuzz as hb
from fontTools.ttLib import TTFont
F={}
for s in('thai','latin'):
    for w in(600,700,800):
        f=TTFont(f'pf/package/files/prompt-{s}-{w}-normal.woff2'); f.flavor=None; p=f'{s}{w}.ttf'; f.save(p)
        face=hb.Face(hb.Blob.from_file_path(p)); F[s,w]=(hb.Font(face),face.upem)
def shape(t,w,z):
    """-> [(pathfn,x,adv)], width"""
    x=0;out=[]
    t=t.replace('·','•')
    for run in re.findall(r'[\u0E00-\u0E7F]+|[^\u0E00-\u0E7F]+',t):
        fo,u=F['thai' if '\u0E00'<=run[0]<='\u0E7F' else 'latin',w]; k=z/u
        b=hb.Buffer(); b.add_str(run); b.guess_segment_properties(); hb.shape(fo,b)
        for i,p in zip(b.glyph_infos,b.glyph_positions):
            assert i.codepoint,(run,'missing glyph')
            out.append((fo.glyph_to_svg_path(i.codepoint) if hasattr(fo,'glyph_to_svg_path') else pen(fo,i.codepoint),x+p.x_offset*k,p.y_offset*k,p.x_advance*k,k)); x+=p.x_advance*k
    return out,x
def pen(fo,g):
    r=[]; d=hb.DrawFuncs()
    d.set_move_to_func(lambda x,y,u:u.append(f'M{x} {y}')); d.set_line_to_func(lambda x,y,u:u.append(f'L{x} {y}'))
    d.set_cubic_to_func(lambda a,b,c,e,x,y,u:u.append(f'C{a} {b} {c} {e} {x} {y}')); d.set_quadratic_to_func(lambda a,b,x,y,u:u.append(f'Q{a} {b} {x} {y}')); d.set_close_path_func(lambda u:u.append('Z'))
    fo.draw_glyph(g,d,r); return ''.join(r)
def text(t,cx,y,z,w,fill,ls=0,extra=''):
    gs,W=shape(t,w,z); W+=ls*(len(gs)-1); x0=cx-W/2
    return f'<g fill="{fill}" {extra}>'+''.join(f'<path d="{d}" transform="translate({x0+x+i*ls:.2f} {y-dy:.2f}) scale({k:.5f} {-k:.5f})"/>' for i,(d,x,dy,a,k) in enumerate(gs) if d)+'</g>'
def arc(t,cx,cy,r,z,w,fill,ls,bottom=False):
    gs,W=shape(t,w,z); W+=ls*(len(gs)-1); o=[]
    for i,(d,x,dy,a,k) in enumerate(gs):
        th=(x+i*ls+a/2-W/2)/r
        if bottom: px,py,ro=cx+r*math.sin(th),cy+r*math.cos(th),-math.degrees(th)
        else: px,py,ro=cx+r*math.sin(th),cy-r*math.cos(th),math.degrees(th)
        if d:o.append(f'<path d="{d}" transform="translate({px:.2f} {py:.2f}) rotate({ro:.2f}) translate({-a/2:.2f} 0) scale({k:.5f} {-k:.5f})"/>')
    return f'<g fill="{fill}">'+''.join(o)+'</g>'
def emblem(BK,GR,GO,RAY,DISC,HALO,NUM):
    s=''
    for rx,ry,w in((473,678,5),(452,657,2.2)): s+=f'<path d="M{540-rx} 760A{rx} {ry} 0 0 1 {540+rx} 760" fill="none" stroke="{GR}" stroke-width="{w}"/>'
    for i in range(24):
        a=i*15
        if a in(255,270,285):continue            # ตรงกับหลังคา
        r1=285 if i%2==0 else 242; h=8 if i%2==0 else 7
        s+=f'<path d="M195 {-h}L{r1} 0L195 {h}Z" fill="{RAY}" transform="translate(540 550) rotate({a})"/>'
    s+=f'<g fill="{BK}"><path d="M540 103L542.5 130L544 195H536L537.5 130Z"/><circle cx="540" cy="135" r="4.3"/><circle cx="540" cy="153" r="5.3"/><circle cx="540" cy="171" r="6.3"/><path d="M430 281Q500 222 540 200Q580 222 650 281Z"/><rect x="415" y="280" width="250" height="13"/></g><rect x="445" y="296" width="190" height="34" fill="{GO}"/><rect x="454" y="322" width="172" height="2.4" fill="{BK}"/>'
    s+=f'<circle cx="540" cy="550" r="179" fill="{DISC}" stroke="{GO}" stroke-width="3"/><circle cx="540" cy="550" r="167" fill="none" stroke="{GR}" stroke-width="2.2"/>'
    s+=f'<path d="M573 412L460 546H514L507 670L620 534H565Z" fill="{GO}" transform="translate(540 550) scale(1.06 .83) translate(-540 -541)"/>'
    s+=arc('SOLAR · ELECTRIC',540,550,137,21,600,NUM,2.2)+arc('PERMIT SERVICE',540,550,151,21,600,NUM,2.2,True)
    s+=text('168',540,575,72,800,NUM,0,f'stroke="{HALO}" stroke-width="135" stroke-linejoin="round" paint-order="stroke"')
    return s
C=dict(BK='#1A1A1A',GR='#285A38',GO='#A57A2C',RAY='#E0D0B4',DISC='#FAF7EE',HALO='#FAF7EE',NUM='#1D4427')
D=dict(BK='#FAF7EE',GR='#8CC29B',GO='#D9A441',RAY='#6B5A34',DISC='#FAF7EE',HALO='#FAF7EE',NUM='#1D4427')
def full(c,title,tag,bg=None):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080">'+(f'<rect width="1080" height="1080" fill="{bg}"/>' if bg else '')+'<g transform="translate(540 70) scale(.93) translate(-540 -82)">'+emblem(**c)+'</g>'+text('ขนานไฟ 168',540,905,100,700,title)+text('รับขออนุญาตขนานไฟ · โซลาร์เซลล์ · เขียนแบบ-เซ็นแบบ',540,978,29,600,tag)+'</svg>'
open('khananfai168-logo.svg','w').write(full(C,'#1A1A1A','#285A38'))
open('khananfai168-logo-dark.svg','w').write(full(D,'#FAF7EE','#8CC29B'))
open('khananfai168-emblem.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="40 40 1000 1000">'+f'<g transform="translate(0 78)">{emblem(**C)}</g></svg>')
