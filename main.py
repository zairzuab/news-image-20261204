"""One day, one front page. Offline, deterministic, Python standard library."""
import math
import os
from pathlib import Path
import struct
import zlib

W = H = 1024
PAPER = (246, 239, 221)
INK = (22, 44, 57)
RED = (177, 49, 39)
TEAL = (17, 102, 108)
GOLD = (226, 164, 63)
WHITE = (255, 252, 242)
PIX = bytearray(bytes(PAPER) * (W * H))
TEXT_BOXES = []
GLYPHS = {}
SCALED = {}


def load_type():
    raw = zlib.decompress(Path(__file__).with_name('type-atlas.bin').read_bytes())
    assert raw[:4] == b'NFA1'
    p = 4
    while p < len(raw):
        face, code, w, h, left, top, advance = struct.unpack_from('<BBHHhhH', raw, p)
        p += struct.calcsize('<BBHHhhH')
        GLYPHS[face, chr(code)] = (w, h, left, top, advance / 64, raw[p:p + w*h])
        p += w*h
    assert len(GLYPHS) == 190 and p == len(raw)


def rectangle(x, y, w, h, color):
    x0, y0 = max(0, int(x)), max(0, int(y))
    x1, y1 = min(W, int(x+w)), min(H, int(y+h))
    if x1 <= x0 or y1 <= y0:
        return
    row = bytes(color) * (x1-x0)
    for yy in range(y0, y1):
        p = (yy*W+x0)*3
        PIX[p:p+len(row)] = row


def polygon(points, color):
    low = max(0, math.floor(min(y for x, y in points)))
    high = min(H-1, math.ceil(max(y for x, y in points)))
    for y in range(low, high+1):
        hits = []
        for (ax, ay), (bx, by) in zip(points, points[1:]+points[:1]):
            if min(ay, by) <= y+.5 < max(ay, by):
                hits.append(ax+(y+.5-ay)*(bx-ax)/(by-ay))
        hits.sort()
        for a, b in zip(hits[::2], hits[1::2]):
            rectangle(math.ceil(a), y, math.floor(b)-math.ceil(a)+1, 1, color)


def ellipse(x, y, rx, ry, color):
    for yy in range(max(0, math.floor(y-ry)), min(H, math.ceil(y+ry+1))):
        q = 1-((yy+.5-y)/ry)**2
        if q >= 0:
            dx = rx*math.sqrt(q)
            rectangle(math.ceil(x-dx), yy, int(2*dx), 1, color)


def line(x1, y1, x2, y2, color, width=2):
    length = max(1, math.hypot(x2-x1, y2-y1))
    dx, dy = -(y2-y1)*width/length/2, (x2-x1)*width/length/2
    polygon([(x1+dx,y1+dy),(x2+dx,y2+dy),(x2-dx,y2-dy),(x1-dx,y1-dy)],color)


def measure(text, size, bold=True):
    return sum(GLYPHS[int(bold), c][4] for c in text)*size/96


def scaled_mask(face, character, size):
    key = (face, character, size)
    if key in SCALED:
        return SCALED[key]
    w,h,left,top,advance,mask = GLYPHS[face,character]
    scale = size/96
    dw,dh = math.ceil(w*scale), math.ceil(h*scale)
    # Sixteen source samples retain fine serifs in the compact briefs.
    result = bytearray(dw*dh)
    for yy in range(dh):
        ys = [min(h-1,int((yy+(n+.5)/4)/scale)) for n in range(4)]
        for xx in range(dw):
            xs = [min(w-1,int((xx+(n+.5)/4)/scale)) for n in range(4)]
            result[yy*dw+xx] = (sum(mask[sy*w+sx] for sy in ys for sx in xs)+8)//16
    SCALED[key] = (dw,dh,result)
    return SCALED[key]


def text(x, y, content, size, color=INK, bold=True):
    assert all((int(bold), c) in GLYPHS for c in content), content
    start = x
    bounds = []
    for c in content:
        w,h,left,top,advance,mask = GLYPHS[int(bold), c]
        scale = size/96
        gx,gy = x+left*scale, y+size*.70+top*scale
        dw,dh,pixels = scaled_mask(int(bold),c,size)
        if w and h:
            bounds.append((int(gx),int(gy),int(gx)+dw,int(gy)+dh))
            for yy in range(dh):
                py = int(gy)+yy
                if not 0 <= py < H:
                    raise ValueError('text vertically off canvas: '+content)
                for xx in range(dw):
                    px = int(gx)+xx
                    if not 0 <= px < W:
                        raise ValueError('text horizontally off canvas: '+content)
                    alpha = pixels[yy*dw+xx]
                    if alpha:
                        p=(py*W+px)*3
                        for k in range(3):
                            PIX[p+k]=(color[k]*alpha+PIX[p+k]*(255-alpha)+127)//255
        x += advance*scale
    if bounds:
        TEXT_BOXES.append((min(b[0] for b in bounds), min(b[1] for b in bounds),
                           max(b[2] for b in bounds), max(b[3] for b in bounds), content))
    return x-start


def wrapped(x, y, content, size, width, color=INK, bold=False, leading=None, limit=8):
    leading = leading or size*1.12
    lines = []
    current = ''
    for word in content.split():
        candidate = (current+' '+word).strip()
        if current and measure(candidate,size,bold)>width:
            lines.append(current)
            current=word
        else:
            current=candidate
    if current:
        lines.append(current)
    assert len(lines)<=limit, (content,lines,limit)
    for i,s in enumerate(lines):
        assert measure(s,size,bold)<=width, s
        text(x,y+i*leading,s,size,color,bold)
    return y+len(lines)*leading


# Original, deliberately simplified locator outlines; not political boundary maps.
MAPS = {
    'russia': [(0,25),(12,13),(27,18),(36,6),(50,12),(61,0),(70,15),(88,12),(100,28),(92,40),(74,43),(70,55),(52,45),(42,52),(25,44),(10,47),(14,35)],
    'india': [(30,0),(47,6),(50,18),(66,21),(78,16),(92,25),(70,35),(62,49),(55,70),(43,100),(32,77),(24,60),(15,42),(2,35),(12,22),(26,25)],
    'china': [(13,24),(29,25),(37,12),(50,17),(61,7),(75,13),(85,0),(96,18),(88,38),(100,45),(87,57),(80,73),(66,76),(55,91),(45,78),(33,80),(23,67),(8,64),(0,48)],
    'australia': [(5,42),(20,31),(31,13),(43,17),(48,5),(62,14),(68,4),(77,29),(89,32),(100,60),(93,81),(77,87),(58,73),(43,81),(29,77),(14,83),(0,66)],
    'indonesia': [(0,39),(15,35),(27,49),(37,55),(44,69),(33,68),(17,52),(8,50)],
    'uruguay': [(33,0),(70,17),(100,61),(81,89),(48,100),(7,80),(0,42)],
}


def locator(name,x,y,w,h,color):
    pts=MAPS[name]
    polygon([(x+a*w/100,y+b*h/100) for a,b in pts],color)
    if name=='indonesia':
        polygon([(x+w*.40,y+h*.80),(x+w*.67,y+h*.83),(x+w*.72,y+h*.92),(x+w*.47,y+h*.91)],color)
        polygon([(x+w*.48,y+h*.24),(x+w*.70,y+h*.28),(x+w*.65,y+h*.63),(x+w*.48,y+h*.59)],color)
        polygon([(x+w*.80,y+h*.36),(x+w,y+h*.40),(x+w,y+h*.70),(x+w*.88,y+h*.66)],color)


def factory():
    # A contained industrial fire, not a reactor or a mushroom cloud.
    rectangle(415,151,246,211,(29,60,72))
    for i in range(6):
        line(420,173+i*27,653,173+i*27,(44,77,84),1)
    locator('russia',442,171,194,75,(91,124,124))
    ellipse(475,210,5,5,GOLD)
    line(475,211,465,247,GOLD,2)
    text(488,213,'SAROV',17,WHITE)
    rectangle(431,295,213,49,(12,34,46))
    polygon([(431,296),(466,270),(466,295),(500,270),(500,295),(535,270),(535,295),(573,269),(573,296)],(12,34,46))
    rectangle(590,253,19,55,(12,34,46))
    rectangle(594,246,11,9,(12,34,46))
    for xx in range(441,635,24):
        rectangle(xx,310,11,13,(209,166,83))
    polygon([(547,312),(537,296),(546,280),(544,261),(559,279),(571,289),(565,312)],RED)
    polygon([(548,311),(548,293),(555,283),(561,299),(557,311)],GOLD)
    rectangle(431,346,213,2,GOLD)
    text(439,351,'NON-NUCLEAR INDUSTRIAL SITE',11,WHITE)


def train_icon(x,y):
    rectangle(x,y,70,12,TEAL)
    rectangle(x+3,y+3,14,5,WHITE)
    rectangle(x+23,y+3,14,5,WHITE)
    rectangle(x+43,y+3,14,5,WHITE)
    for dx in [12,52]:
        ellipse(x+dx,y+15,3,3,INK)
    line(x-7,y+21,x+81,y+21,INK,2)
    polygon([(x+77,y+3),(x+87,y+3),(x+87,y-1),(x+99,y+7),(x+87,y+15),(x+87,y+11),(x+77,y+11)],RED)


def major_card(x,y,w,h,number,region,headline,body,color,mapname):
    rectangle(x,y,w,h,WHITE)
    rectangle(x,y,w,5,color)
    text(x+12,y+15,f'{number:02d} / {region}',14,color)
    locator(mapname,x+w-79,y+125,64,43,color)
    end=wrapped(x+12,y+43,headline,31,w-24,color,True,31,limit=3)
    wrapped(x+12,end+9,body,17,w-24,INK,False,19,limit=3)
    if number == 4:
        text(x+13,y+135,'+0.50',29,color)
        text(x+108,y+146,'PERCENTAGE POINTS',11,color)
    elif number == 5:
        rectangle(x+14,y+137,27,24,color)
        line(x+18,y+139,x+18,y+128,color,4)
        line(x+18,y+128,x+36,y+128,color,4)
        line(x+36,y+128,x+36,y+139,color,4)
        text(x+51,y+143,'DISCLOSED TODAY',14,color)
    else:
        for i in range(3):
            rectangle(x+14+i*35,y+139,29,19,color)
            line(x+19+i*35,y+142,x+19+i*35,y+155,WHITE,1)
        text(x+126,y+144,'TRADE TALKS',13,color)


BRIEFS = [
    (7,'SWEDEN','Growth tops new agenda','Kristersson sets out governing priorities.'),
    (8,'JAPAN / RIGHTS','Overseas union recognised','Tuesday same-sex ruling reported today.'),
    (9,'JAPAN / DEFENCE','70tn yen plan weighed','Five-year spending proposal: sources.'),
    (10,'SENEGAL / TECH','TikTok removes boat posts','Response to police migration complaint.'),
    (11,'INDIA / HEALTH','25 dead in Odisha','Suspected fake liquor; officials report toll.'),
    (12,'PHILIPPINES','Sara Duterte testifies','VP contests allegations at impeachment trial.'),
    (13,'PHILIPPINES / PRICES','Inflation eases to 7.4%','November rate released today; was 7.8%.'),
    (14,'WORLD / ECONOMY','OECD raises outlook','Forecast: 3.2% global growth in 2026.'),
    (15,'ASIA / MARKETS','AI jitters hit shares','Asian stocks reverse early gains.'),
    (16,'GLOBAL / CURRENCIES','Dollar at 21-month high','Tightening bets lift the US currency.'),
    (17,'ENERGY','Oil extends losses','Rising US inventories weigh on prices.'),
    (18,'MALAYSIA / CLIMATE','AirAsia adds carbon fee','Announced today; starts 15 Jan 2027.'),
    (19,'AUSTRALIA / WEATHER','Sydney under fire bans','Summer heatwave grips the southeast.'),
    (20,'CHINA / TRADE','PBOC defends exports','Official challenges focus on surpluses.'),
    (21,'EUROPE / UKRAINE','Russia fuel curbs proposed','France seeks talks on inbound supplies.'),
    (22,'EUROPE / DIPLOMACY','France summons envoy','UK calls alleged call transcript fake.'),
    (23,'KOREA / CULTURE','Taekwondo heritage bid','Seoul seeks UNESCO recognition.'),
    (24,'VANUATU / SCIENCE','Deep-sea study planned','Assessment to inform mining decisions.'),
    (25,'PACIFIC / OCEANS','Fishing waste rules debated','WCPFC considers tighter gear controls.'),
    (26,'SOUTH AFRICA / BUSINESS','SPAR earnings halve','Annual comparable EPS down 50.1%.'),
    (27,'CANADA / BANKING','National Bank profit rises','Adjusted quarterly net: C$1.32bn.'),
    (28,'US / TAIWAN / CHIPS','TSMC ceremony due today','Phoenix expansion groundbreaking planned.'),
    (29,'US / MARKETS','Nasdaq futures fall >2%','AI concerns weigh ahead of jobs data.'),
    (30,'KOREA / FOOTBALL','FIFA-AFC inspection starts','Review of KFA governance and elections.'),
]


def draw_page():
    rectangle(0,0,W,9,RED)
    text(26,25,'THE WORLD',68,INK)
    text(466,33,'IN ONE DAY',35,TEAL)
    text(468,73,'A VISUAL NEWS BRIEFING',15,INK)
    rectangle(731,22,267,74,INK)
    text(744,32,'4 DECEMBER 2026',28,WHITE)
    text(746,72,'FRIDAY / WORLD EDITION',16,GOLD)
    rectangle(26,105,972,3,INK)
    text(27,117,'30 DISPATCHES / EVENTS & DISCLOSURES DATED TODAY',14,TEAL)
    text(747,117,'REPORTS, NOT PREDICTIONS',13,RED)

    rectangle(26,143,650,238,WHITE)
    rectangle(26,143,6,238,RED)
    text(42,155,'01 / RUSSIA / REPORTED TODAY',16,RED)
    text(42,183,'SAROV FIRE:',44,INK)
    text(42,232,'FIVE DEAD',48,RED)
    wrapped(43,289,'Thursday fire at nuclear research centre disclosed.',22,350,INK,False,25,limit=2)
    wrapped(43,346,'Officials: radiation normal; cause unclear.',17,350,TEAL,True,19,limit=2)
    factory()

    rectangle(690,143,308,114,TEAL)
    locator('indonesia',916,153,67,22,GOLD)
    text(703,154,'02 / INDONESIA',14,GOLD)
    text(703,181,'PAPUA: 62 DEAD',29,WHITE)
    wrapped(704,220,'Police update toll after days of unrest.',17,279,WHITE,False,18,limit=2)
    rectangle(690,268,308,113,(235,218,181))
    text(703,280,'03 / NORTH KOREA - CHINA',14,RED)
    text(703,306,'KIM RETURNS HOME',26,INK)
    text(704,343,'Friday train arrival after Xi talks.',16,INK,False)
    train_icon(882,359)

    major_card(26,394,316,178,4,'INDIA','Rate raised to 6%','RBI delivers a 50-basis-point hike as inflation risks persist.',RED,'india')
    major_card(354,394,316,178,5,'AUSTRALIA','14m-record database','Woolworths reports breach; impact still being assessed.',TEAL,'australia')
    major_card(682,394,316,178,6,'SOUTH AMERICA','Mercosur gathers','Montevideo summit amid disputes over trade strategy.',INK,'uruguay')

    rectangle(26,584,972,25,INK)
    text(37,589,'ALSO TODAY',17,WHITE)
    text(240,590,'POLITICS / ECONOMY / CLIMATE / TECHNOLOGY / CULTURE / SPORT',14,WHITE)
    for i,(number,region,headline,body) in enumerate(BRIEFS):
        col,row=divmod(i,6)
        x,y=26+col*246,621+row*59
        color=[RED,TEAL,INK,TEAL][col]
        text(x,y,f'{number:02d}  {region}',10.5,color)
        text(x,y+15,headline,17,color)
        wrapped(x,y+34,body,12.5,232,INK,False,13,limit=2)
        if row<5:
            rectangle(x,y+55,232,1,(206,194,171))
    for xx in [265,511,757]:
        rectangle(xx,621,1,351,(206,194,171))
    rectangle(26,983,972,2,INK)
    text(27,995,'4 DEC 2026 / Sources: Reuters, AP, AFP, Jiji, Philstar, PINA, SBS. Details and dates: research ledger.',13,INK,False)


def validate_layout():
    for i,a in enumerate(TEXT_BOXES):
        assert 0 <= a[0] < a[2] <= W and 0 <= a[1] < a[3] <= H, a
        for b in TEXT_BOXES[i+1:]:
            overlap = max(a[0],b[0]) < min(a[2],b[2]) and max(a[1],b[1]) < min(a[3],b[3])
            assert not overlap, ('Overlapping text',a,b)
    # Decorative locator silhouettes must not cross any typography.
    exclusion_boxes = [(916,153,983,175), (875,358,981,381)]
    exclusion_boxes += [(x+237,519,x+301,562) for x in (26,354,682)]
    for box in exclusion_boxes:
        for t in TEXT_BOXES:
            overlap = max(box[0],t[0]) < min(box[2],t[2]) and max(box[1],t[1]) < min(box[3],t[3])
            assert not overlap, ('Illustration crosses text',box,t)
    assert sorted([1,2,3,4,5,6]+[b[0] for b in BRIEFS]) == list(range(1,31))


def png_bytes():
    def chunk(kind,data):
        return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data)&0xffffffff)
    scan=bytearray()
    for y in range(H):
        scan.append(0)
        scan.extend(PIX[y*W*3:(y+1)*W*3])
    return (b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))
            +chunk(b'IDAT',zlib.compress(scan,9))+chunk(b'IEND',b''))


def main():
    load_type()
    draw_page()
    validate_layout()
    data=png_bytes()
    assert len(data)<=1048576
    output=Path(os.environ.get('MAKEFUN_OUTPUT_DIR','/output'))
    output.mkdir(parents=True,exist_ok=True)
    (output/'entry.png').write_bytes(data)
    print(f'Wrote {output / "entry.png"}: {W}x{H}, {len(data)} bytes')


if __name__=='__main__':
    main()
