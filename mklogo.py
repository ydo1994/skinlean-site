import glob
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import uharfbuzz as hb,io
def logo(n,out,color='#1C2B5A'):
    f=TTFont(glob.glob(f'fonts/node_modules/@fontsource/{n}/files/{n}-latin-400-normal.woff2')[0]); f.flavor=None; bio=io.BytesIO(); f.save(bio)
    font=hb.Font(hb.Face(bio.getvalue())); b=hb.Buffer(); b.add_str('skinlean'); b.guess_segment_properties(); hb.shape(font,b)
    gs=f.getGlyphSet(); go=f.getGlyphOrder(); x=0; d=''; bp=BoundsPen(gs)
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        T=(1,0,0,-1,x+p.x_offset,0); s=SVGPathPen(gs,lambda v:str(round(v))); gs[go[i.codepoint]].draw(TransformPen(s,T)); gs[go[i.codepoint]].draw(TransformPen(bp,T)); d+=f'<path d="{s.getCommands()}"/>'; x+=p.x_advance
    a,t,c,e=bp.bounds; m=12
    open(out,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{a-m:.0f} {t-m:.0f} {c-a+2*m:.0f} {e-t+2*m:.0f}" fill="{color}">{d}</svg>'); print(out,round((c-a)/(e-t),2))
for n in('allura','parisienne','sacramento','petit-formal-script'): logo(n,f'logo-{n}.svg')
