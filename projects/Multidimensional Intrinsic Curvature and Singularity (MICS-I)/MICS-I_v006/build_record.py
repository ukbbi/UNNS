"""UTF-8 manuscript renderer: vector PDF and corresponding LaTeX and HTML."""
from pathlib import Path
import io,re,functools,html,base64
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams.update({'mathtext.fontset':'stix','pdf.fonttype':42})
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
import pymupdf as fitz
R=Path(__file__).resolve().parent
raw=(R/'record.txt').read_text(encoding='utf-8').strip().splitlines()
base='mics_i_v006'
fonts=Path(matplotlib.get_data_path())/'fonts'/'ttf'
body=fitz.Font(fontfile=str(fonts/'STIXGeneral.ttf'))
bold=fitz.Font(fontfile=str(fonts/'STIXGeneralBol.ttf'))
sans=fitz.Font(fontfile=str(fonts/'DejaVuSans.ttf'))
sans_bold=fitz.Font(fontfile=str(fonts/'DejaVuSans-Bold.ttf'))
ink=(.12,.15,.19)
W,H=595,842
LEFT,RIGHT,TOP,BOTTOM=51,544,46,794
WIDTH=RIGHT-LEFT
doc=fitz.open()
pat=re.compile(r'\$([^$]+)\$')
@functools.lru_cache(maxsize=None)
def formula(tex,size):
    b=io.BytesIO()
    try:depth=math_to_image('$'+tex+'$',b,prop=FontProperties(size=size),format='pdf')
    except Exception as e:raise ValueError(f'Invalid formula {tex!r}: {e}') from e
    m=fitz.open(stream=b.getvalue(),filetype='pdf')
    rec=m[0].rect
    return m,rec.width,rec.height,depth
def item(s,font,size,is_math=False):
    if is_math:
        m,w,h,d=formula(s,size)
        return (s,font,size,w,h-d,d,m)
    return (s,font,size,font.text_length(s,fontsize=size),.84*size,.24*size,None)
def tokenize(s,font,size):
    groups=[];current=[]
    for i,part in enumerate(re.split(pat,s)):
        if i%2:current.append(item(part,font,size,True))
        else:
            for tok in re.findall(r'\S+|\s+',part):
                if tok.isspace():
                    if current:groups.append(current);current=[]
                else:current.append(item(tok,font,size))
    if current:groups.append(current)
    return groups
page=None;writer=None;y=TOP
def flush():
    # Preserve the logical text order around embedded vector formula objects.
    global writer
    if writer is not None:
        writer.write_text(page,color=ink)
        writer=fitz.TextWriter(page.rect)
def newpage():
    global page,writer,y
    if page is not None:flush()
    page=doc.new_page(width=W,height=H)
    writer=fitz.TextWriter(page.rect);y=TOP
    page.draw_line((LEFT,807),(RIGHT,807),color=(.65,.70,.74),width=.5)
    writer.append((LEFT,821),'MICS-I  |  v006',font=sans,fontsize=8)
    writer.append((RIGHT-13,821),str(len(doc)),font=sans,fontsize=8)
def ensure(h):
    if y+h>BOTTOM:newpage()
def draw_line(items,space,size,center=False):
    global y
    a=max([.84*size]+[t[4] for group in items for t in group])
    d=max([.24*size]+[t[5] for group in items for t in group])
    lineh=max(size*1.34,a+d+2.8)
    ensure(lineh);baseline=y+a+1.1
    tot=sum(t[3] for group in items for t in group)+space*(len(items)-1)
    start=LEFT+(WIDTH-tot)/2 if center else LEFT
    for group in items:
        for s,font,sz,w,ascent,descent,m in group:
            if m is None:writer.append((start,baseline),s,font=font,fontsize=sz)
            else:
                flush()
                page.show_pdf_page(fitz.Rect(start,baseline-ascent,start+w,baseline+descent),m,0)
            start+=w
        start+=space
    y+=lineh
def paragraph(s,size=12,font=body,after=6,center=False):
    global y
    # Avoid stranding a single introductory line of a paragraph at page end.
    if len(s)>85:ensure(size*2.9)
    groups=tokenize(s,font,size);line=[];length=0
    space=font.text_length(' ',fontsize=size)
    for group in groups:
        w=sum(t[3] for t in group)
        if line and length+space+w>WIDTH:
            draw_line(line,space,size,center);line=[];length=0
        if w>WIDTH:
            if len(group)!=1 or group[0][-1] is not None:raise ValueError('Overwide expression: '+str(group))
            token=group[0][0];chunk=''
            for c in token:
                if font.text_length(chunk+c,fontsize=size)>WIDTH:
                    draw_line([[item(chunk,font,size)]],space,size,center);chunk=c
                else:chunk+=c
            group=[item(chunk,font,size)];w=group[0][3]
        length+=w+(space if line else 0);line.append(group)
    if line:draw_line(line,space,size,center)
    y+=after
def display(tex):
    global y
    m,w,h,d=formula(tex,14);scale=min(1,WIDTH/w)
    ensure(h*scale+16);y+=6
    flush()
    page.show_pdf_page(fitz.Rect(LEFT+(WIDTH-w*scale)/2,y,LEFT+(WIDTH+w*scale)/2,y+h*scale),m,0)
    y+=h*scale+10
def figure(n,cap):
    global y
    with fitz.open(R/'figures'/f'{n}.pdf') as f:
        r=f[0].rect;w=min(WIDTH*.91,r.width);h=w*r.height/r.width
        ensure(h+62);y+=5
        flush()
        page.show_pdf_page(fitz.Rect(LEFT+(WIDTH-w)/2,y,LEFT+(WIDTH+w)/2,y+h),f,0)
        y+=h+5
    paragraph(cap,10.1,body,after=10)
newpage()
paragraph(raw[0][2:],24,sans_bold,after=10)
paragraph(raw[1],10.2,sans,after=10)
page.draw_line((LEFT,y),(RIGHT,y),color=(.65,.70,.74),width=.7);y+=12
escmap={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','#':r'\#','_':r'\_','{':r'\{','}':r'\}',
        '–':'--','—':'---','−':'-','≤':r'\(\leq\)','≥':r'\(\geq\)','×':r'\(\times\)','’':"'",'′':"'"}
def escape(x):return ''.join(escmap.get(c,c) for c in x)
def tx(s):return ''.join(r'\('+part+r'\)' if i%2 else escape(part) for i,part in enumerate(re.split(pat,s)))
T=[r'\documentclass[12pt,a4paper]{article}',r'\usepackage[T1]{fontenc}',r'\usepackage[utf8]{inputenc}',
   r'\usepackage{amsmath,amssymb,graphicx,geometry,hyperref}',r'\geometry{margin=23mm}',
   r'\setlength{\parindent}{0pt}\setlength{\parskip}{5pt}',r'\begin{document}',
   r'\begin{center}\LARGE\bfseries '+tx(raw[0][2:])+r'\end{center}',
   r'\begin{center}'+tx(raw[1])+r'\end{center}']
@functools.lru_cache(maxsize=None)
def svgmath(tex,size=14):
    b=io.BytesIO()
    d=math_to_image('$'+tex+'$',b,prop=FontProperties(size=size),format='svg')
    _,w,h,_=formula(tex,size)
    return f'<img alt="{html.escape(tex,quote=True)}" style="width:{w}pt;height:{h}pt;vertical-align:-{d}pt" src="data:image/svg+xml;base64,{base64.b64encode(b.getvalue()).decode()}">'
def hx(s):return ''.join(svgmath(part) if i%2 else html.escape(part) for i,part in enumerate(re.split(pat,s)))
out=['<!doctype html><html lang="en"><meta charset="utf-8"><title>'+html.escape(raw[0][2:])+'</title>',
     '<style>body{font:18px Georgia,serif;max-width:820px;margin:35px auto;padding:0 20px;line-height:1.5;color:#1f2933} h1,h2{font-family:system-ui} figure{margin:24px auto;text-align:center} figure img{max-width:95%} figcaption{font-size:15px;text-align:left} .display{text-align:center;overflow:auto}</style>',
     '<h1>'+hx(raw[0][2:])+'</h1><p>'+hx(raw[1])+'</p>']
for s in raw[2:]:
    if not s.strip():continue
    if s.startswith('## '):
        ensure(66);y+=7;paragraph(s[3:],15,sans_bold,after=6)
        T.append(r'\section*{'+tx(s[3:])+'}');out.append('<h2>'+hx(s[3:])+'</h2>')
    elif s.startswith('@fig '):
        n,cap=s[5:].split('|',1);figure(n,cap)
        T.append(r'\begin{center}\includegraphics[width=.91\linewidth]{figures/'+n+r'.pdf}\\ '+r'\small '+tx(cap)+r'\end{center}')
        out.append(f'<figure><img src="figures/{n}.png"><figcaption>{hx(cap)}</figcaption></figure>')
    elif s.startswith('$$') and s.endswith('$$'):
        display(s[2:-2]);T.append(r'\['+s[2:-2]+r'\]');out.append('<p class="display">'+svgmath(s[2:-2],17)+'</p>')
    elif s.startswith(('Theorem','Corollary')):
        ensure(52);paragraph(s,12,bold,after=6)
        T.append(r'\textbf{'+tx(s)+'}\n');out.append('<p><strong>'+hx(s)+'</strong></p>')
    else:
        paragraph(s);T.append(tx(s)+'\n');out.append('<p>'+hx(s)+'</p>')
T.append(r'\end{document}');out.append('</html>')
writer.write_text(page,color=ink)
doc.set_metadata({'title':raw[0][2:],'author':'UNNS Research Collective','subject':'MICS-I v006 - typesetting correction'})
doc.save(R/(base+'.pdf'),garbage=4,deflate=True)
print(base,len(doc),'pages; vector formulas:',formula.cache_info());doc.close()
(R/(base+'.tex')).write_text('\n'.join(T)+'\n',encoding='utf-8')
(R/(base+'.html')).write_text('\n'.join(out),encoding='utf-8')
