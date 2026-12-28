"""Draws every pixel-art SVG in this folder. Edit the text below, then run:
    python3 build.py        (needs: pip install pillow)
"""
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
NAME = "SREE"                                  # letter() draws S, R and E
TAGLINE = ["AI ENGINEER. I BUILD TOOLS", "THAT SHOW THEIR SOURCES."]
WEBSITE = "SREEVXM.COM"
RAG_STEPS = ["SEARCH", "RERANK", "ANSWER", "CITE"]   # shown on the wide RAG tile
TOOLS = ["PYTHON", "LANGGRAPH", "FASTAPI", "PYDANTIC", "EMBEDDINGS", "CLAUDE API",
         "SQLITE", "STREAMLIT", "REACT"]

RED, BLACK, SLATE = "#ac3b25", "#0a0a0a", "#1c242c"   # oxide red, jet black
SKIN, SHADE, WHITE, GREY = "#fac06a", "#e28e4c", "#ffffff", "#cdcbd0"

FONT = {k: v.split("/") for k, v in {
"A":".###./#...#/#...#/#####/#...#/#...#/#...#","B":"####./#...#/#...#/####./#...#/#...#/####.",
"C":".####/#..../#..../#..../#..../#..../.####","D":"####./#...#/#...#/#...#/#...#/#...#/####.",
"E":"#####/#..../#..../####./#..../#..../#####","F":"#####/#..../#..../####./#..../#..../#....",
"G":".####/#..../#..../#..##/#...#/#...#/.####","H":"#...#/#...#/#...#/#####/#...#/#...#/#...#",
"I":"###/.#./.#./.#./.#./.#./###","J":"..###/...#./...#./...#./...#./#..#./.##..",
"K":"#...#/#..#./#.#../##.../#.#../#..#./#...#","L":"#..../#..../#..../#..../#..../#..../#####",
"M":"#...#/##.##/#.#.#/#.#.#/#...#/#...#/#...#","N":"#...#/##..#/#.#.#/#..##/#...#/#...#/#...#",
"O":".###./#...#/#...#/#...#/#...#/#...#/.###.","P":"####./#...#/#...#/####./#..../#..../#....",
"Q":".###./#...#/#...#/#...#/#.#.#/#..#./.##.#","R":"####./#...#/#...#/####./#.#../#..#./#...#",
"S":".####/#..../#..../.###./....#/....#/####.","T":"#####/..#../..#../..#../..#../..#../..#..",
"U":"#...#/#...#/#...#/#...#/#...#/#...#/.###.","V":"#...#/#...#/#...#/#...#/#...#/.#.#./..#..",
"W":"#...#/#...#/#...#/#.#.#/#.#.#/##.##/#...#","X":"#...#/#...#/.#.#./..#../.#.#./#...#/#...#",
"Y":"#...#/#...#/.#.#./..#../..#../..#../..#..","Z":"#####/....#/...#./..#../.#.../#..../#####",
"2":".###./#...#/....#/..##./.#.../#..../#####","5":"#####/#..../####./....#/....#/#...#/.###.",
".":"./././././#/#",",":"../../../../../.#/#.","-":".../.../.../###/.../.../...",
" ":".../.../.../.../.../.../...",
}.items()}

ICONS = {
"LINKEDIN":["..............",".##...........",".##...........","..............",".##.##.####...",".##.#########.",".##.###...###.",".##.##.....##.",".##.##.....##.",".##.##.....##.",".##.##.....##.",".##.##.....##.",".##.##.....##.",".............."],
"WEB":["....######....","..##..##..##..",".#...#..#...#.",".#...#..#...#.","#...#....#...#","#...#....#...#","##############","##############","#...#....#...#","#...#....#...#",".#...#..#...#.",".#...#..#...#.","..##..##..##..","....######...."],
"RAG":["#########.....","#.......#.....","#.#####.#.....","#.......#.....","#.###.####....","#....#....#...","#.#.#......#..","#...#......#..","#.#.#......#..","#....#....#...","#.....#####...","#.......#.##..","#########..##.","............##"],
"PYTHON":["....#######...","...##.######..","...#########..","........####..","..##########..",".###########..",".####.........",".####.........",".###########..","..###########.",".........####.","..##########..","..#########...",".............."],
"LANGGRAPH":["####..........","####..........","####..........","##########....","......#.......","......#..####.","......#..####.","......#######.","......#..####.","......#.......","####..#.......","#######.......","####..........","####.........."],
"FASTAPI":["........###...",".......###....","......###.....",".....###......","....###.......","...#########..","..#########...",".......###....","......###.....",".....###......","....###.......","...###........","...#..........",".............."],
"PYDANTIC":["...........##.","..........###.",".#######.###..",".#......###...",".#.....###....",".#.##.###.....",".#.#####..#...",".#..###...#...",".#...#....#...",".#........#...",".#........#...",".##########...","..............",".............."],
"EMBEDDINGS":["#.............","#......##.....","#......##..##.","#..........##.","#...##........","#...##..##....","#.......##....","#.............","#..##.....##..","#..##.....##..","#.............","#.............","##############",".............."],
"CLAUDE API":[".............","..##########..",".############.",".############.",".##..##..####.",".############.",".############.",".##......####.",".############.","..##########..","...###........","...##.........","...#..........",".............."],
"SQLITE":["...########...",".############.",".############.","...########...",".#..........#.",".############.",".############.","...########...",".#..........#.",".############.",".############.","...########...","..............",".............."],
"STREAMLIT":["##############","#.#.#........#","##############","#............#","#..##........#","#.####.#####.#","#..##........#","#............#","#........##..#","#.######.###.#","#........##..#","#............#","##############",".............."],
"REACT":["....##..##....","...#..##..#...","...#..##..#...","...#.#..#.#...",".############.","#...#....#...#","#..#..##..#..#","#..#..##..#..#","#...#....#...#",".############.","...#.#..#.#...","...#..##..#...","...#..##..#...","....##..##...."],
}

class Canvas:
    """A pixel grid that becomes one SVG path per colour."""
    def __init__(s, w, h, bg=None):
        s.w, s.h, s.px, s.bg = w, h, {}, bg
    def dot(s, x, y, c):
        if 0 <= x < s.w and 0 <= y < s.h: s.px[x, y] = c
    def rect(s, x, y, w, h, c):
        for j in range(h):
            for i in range(w): s.dot(x+i, y+j, c)
    def art(s, x, y, rows, c):
        for j, r in enumerate(rows):
            for i, v in enumerate(r):
                if v == "#": s.dot(x+i, y+j, c)
    def text(s, x, y, t, c, big=False):
        for ch in t:
            g = FONT[ch]
            if big: g = double(g)
            s.art(x, y, g, c)
            x += len(g[0]) + (2 if big else 1)
        return x
    def paths(s):
        runs = {}
        for y in range(s.h):
            x = 0
            while x < s.w:
                c = s.px.get((x, y)); n = 1
                if c:
                    while s.px.get((x+n, y)) == c: n += 1
                    runs.setdefault(c, []).append(f"M{x} {y}h{n}v1h-{n}z")
                x += n
        return "".join(f'<path fill="{c}" d="{"".join(d)}"/>' for c, d in runs.items())

def double(g):
    """Scale2x: twice the size, with diagonals redrawn at full resolution."""
    h, w = len(g), len(g[0])
    at = lambda x, y: g[y][x] if 0 <= x < w and 0 <= y < h else "."
    out = [[""]*(2*w) for _ in range(2*h)]
    for y in range(h):
        for x in range(w):
            p, a, b, c, d = at(x,y), at(x,y-1), at(x+1,y), at(x-1,y), at(x,y+1)
            out[2*y][2*x]     = a if c==a and c!=d and a!=b else p
            out[2*y][2*x+1]   = b if a==b and a!=c and b!=d else p
            out[2*y+1][2*x]   = c if d==c and d!=b and c!=a else p
            out[2*y+1][2*x+1] = d if b==d and b!=a and d!=c else p
    return ["".join(r) for r in out]

def save(name, cv, title, extra="", css="", scale=3):
    bg = f'<rect width="{cv.w}" height="{cv.h}" fill="{cv.bg}"/>' if cv.bg else ""
    if css: css = f"<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"
    (HERE/name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{cv.w*scale}" height="{cv.h*scale}" '
        f'viewBox="0 0 {cv.w} {cv.h}" shape-rendering="crispEdges" role="img"><title>{title}</title>'
        f'{css}{bg}{cv.paths()}{extra}</svg>\n')

def letter(ch, W=38, H=38, S=11, T=9):
    """Big block letters: S is the stem width, T the bar thickness."""
    c = Canvas(W, H); R = lambda *a: c.rect(*a, "#"); m = (H-T)//2
    if ch == "S":
        R(3,0,W-3,T); R(0,3,S,m+T-6); R(3,m,W-6,T); R(W-S,m+3,S,H-m-6); R(0,H-T,W-3,T)
    if ch == "E": R(0,0,S,H); R(0,0,W,T); R(0,m,W-6,T); R(0,H-T,W,T)
    if ch == "R":
        R(0,0,S,H); R(0,0,W-3,T); R(W-S,3,S,m+T-6); R(0,m,W-3,T)
        for y in range(m+T, H): R(W-S-6+min(6, (y-m-T)//2), y, S, 1)
    return c.px

def banner():
    W, H = 300, 114
    cv = Canvas(W, H, RED)
    bayer = [[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]
    for y in range(92, H):                       # fade to dark along the bottom
        for x in range(W):
            if (y-92)/18*16 > bayer[y%4][x%4]+.5: cv.dot(x, y, BLACK)
    x = 14
    for ch in NAME:
        for (i, j) in letter(ch): cv.dot(x+i, 17+j, BLACK)
        x += 43
    for i, line in enumerate(TAGLINE): cv.text(14, 64+i*11, line, WHITE)
    im = Image.open(HERE/"avatar.png").convert("RGBA"); ax, ay = 204, H-90
    for y in range(90):
        for x in range(90):
            r, g, b, a = im.getpixel((x, y))
            if a: cv.dot(ax+x, ay+y, BLACK if r+g+b == 0 else f"#{r:02x}{g:02x}{b:02x}")
    look, shut = Canvas(W, H), Canvas(W, H)
    for x0, x1, pupil in ((32, 45, 7), (55, 66, 5)):
        for y in range(52, 58):
            for x in range(x0, x1):
                old = im.getpixel((x, y))[:3]
                shut.dot(ax+x, ay+y, SKIN)
                if old == (250, 192, 106): continue
                on = x0+1 <= x < x0+1+pupil
                look.dot(ax+x, ay+y, BLACK if on else GREY if y == 52 else WHITE)
        for y in (49, 50, 51):                    # lift the open lash line away
            for x in range(x0-3, x1+2):
                if im.getpixel((x, y))[:3] in ((0, 0, 0), (205, 203, 208)): shut.dot(ax+x, ay+y, SKIN)
        shut.rect(ax+x0-1, ay+55, x1-x0+1, 1, BLACK)
    save("banner.svg", cv, "Sree. AI engineer. I build tools that show their sources.",
         f'<g class="look">{look.paths()}</g><g class="shut">{shut.paths()}</g>',
         ".look,.shut{opacity:0;animation:look 8s steps(1) infinite}.shut{animation-name:shut}"
         "@keyframes look{0%,100%{opacity:0}42%{opacity:1}70%{opacity:0}}"
         "@keyframes shut{0%,100%{opacity:0}15%{opacity:1}17%{opacity:0}41%{opacity:1}43%{opacity:0}69%{opacity:1}71%{opacity:0}}")

def card_fca():
    cv = Canvas(300, 64, BLACK)
    cv.text(14, 15, "FCA HANDBOOK", WHITE, True); cv.text(14, 35, "ASSISTANT", WHITE, True)
    cv.rect(212, 8, 74, 56, WHITE)
    for i, w in enumerate((30, 58, 52, 58, 44, 58, 50, 56)):
        cv.rect(220, 15+i*6, w, 2, SLATE if i == 0 else GREY)
    mark = Canvas(300, 64)                       # the rule being cited
    mark.rect(218, 31, 62, 12, RED); mark.rect(220, 33, 58, 2, WHITE); mark.rect(220, 39, 52, 2, WHITE)
    mark.rect(207, 35, 11, 1, RED)
    mark.rect(178, 29, 29, 13, RED); mark.text(181, 32, "2A.5", WHITE)
    save("project-fca.svg", cv, "FCA Handbook Assistant", f'<g class="m">{mark.paths()}</g>',
         ".m{animation:m 6s steps(1) infinite}@keyframes m{0%{opacity:0}12%{opacity:1}100%{opacity:1}}")

def card_datasherlock():
    cv = Canvas(300, 64, BLACK)
    cv.text(14, 25, "DATASHERLOCK", WHITE, True)
    cv.rect(14, 25, 3, 2, WHITE); cv.rect(14, 37, 3, 2, WHITE)   # square corners, so D is not read as O
    cv.rect(180, 56, 106, 1, GREY)
    for i, h in enumerate((18, 23, 20, 38, 24, 21, 27)):   # daily revenue, one day is wrong
        cv.rect(182+i*15, 56-h, 12, h, RED if i == 3 else GREY)
    lens = Canvas(300, 64)
    cx, cy = 233, 20
    for k in range(9): lens.rect(cx+7+k, cy+8+k, 6, 5, BLACK)   # dark edge, so the handle shows on grey
    for y in range(64):
        for x in range(300):
            if 11 <= ((x-cx+.5)**2 + (y-cy+.5)**2)**.5 < 13.5: lens.dot(x, y, WHITE)
    for k in range(9): lens.rect(cx+8+k, cy+8+k, 4, 3, WHITE)
    save("project-datasherlock.svg", cv, "DataSherlock", f'<g class="l">{lens.paths()}</g>',
         ".l{animation:l 6s steps(1) infinite}@keyframes l{0%{transform:translate(-45px,8px)}"
         "8%{transform:translate(-30px,8px)}16%{transform:translate(-15px,8px)}24%,100%{transform:none}}")

def card_invoice():
    cv = Canvas(300, 64, BLACK)
    cv.text(14, 15, "INVOICE", WHITE, True); cv.text(14, 35, "WORKBENCH", WHITE, True)
    for s in range(3):                           # order, delivery, invoice
        x = 156 + s*46
        cv.rect(x, 8, 38, 56, WHITE); cv.rect(x+5, 14, (18, 24, 14)[s], 2, SLATE)
        for i, w in enumerate((18, 14, 16)):
            bad = s == 2 and i == 2              # billed for the wrong item
            cv.rect(x+5, 22+i*12, 5, 5, RED if bad else GREY)
            cv.rect(x+13, 23+i*12, 20 if bad else w, 2, RED if bad else GREY)
    row = Canvas(300, 64)
    for d in (0, 1):
        x, y, w, h = 152+d, 42+d, 138-2*d, 13-2*d
        row.rect(x, y, w, 1, RED); row.rect(x, y+h-1, w, 1, RED); row.rect(x, y, 1, h, RED); row.rect(x+w-1, y, 1, h, RED)
    save("project-invoice.svg", cv, "Invoice Reconciliation Workbench", f'<g class="r">{row.paths()}</g>',
         ".r{animation:r 6s steps(1) infinite}@keyframes r{0%{transform:translate(0,-24px)}"
         "12%{transform:translate(0,-12px)}24%,100%{transform:none}}")

def heading(name, t):
    n = Canvas(400, 14); w = n.text(0, 0, t, RED, True)-2; n.w = w
    save(name, n, t.capitalize(), scale=2)

def button(name, icon, label, title):
    cv = Canvas(300, 27)
    end = Canvas(300, 1).text(0, 0, label, BLACK)
    cv.w = 29 + end + 22
    cv.rect(0, 0, cv.w, 27, BLACK); cv.rect(4, 4, 19, 19, RED)
    cv.art(7, 7, ICONS[icon], BLACK); x = cv.text(29, 10, label, WHITE) + 5
    cv.rect(x, 13, 9, 1, RED)
    for k in range(4): cv.rect(x+6+k, 10+k, 1, 7-2*k, RED)
    save(name, cv, title)

def tools():
    cv = Canvas(300, 120)
    cv.rect(0, 0, 300, 27, BLACK); cv.rect(4, 4, 19, 19, RED)
    cv.art(7, 7, ICONS["RAG"], BLACK); cv.text(29, 10, "RAG", WHITE)
    x = 102+29                                   # lines up with the labels below
    for n, step in enumerate(RAG_STEPS):
        if n:
            cv.rect(x+1, 13, 6, 1, RED)
            for k in range(3): cv.rect(x+5+k, 11+k, 1, 5-2*k, RED)
            x += 11
        x = cv.text(x, 10, step, WHITE)
    for i, t in enumerate(TOOLS):
        x, y = (i % 3)*102, 31 + (i//3)*31
        cv.rect(x, y, 96, 27, BLACK)
        cv.rect(x+4, y+4, 19, 19, RED)
        cv.art(x+7, y+7, ICONS[t], BLACK); cv.text(x+29, y+10, t, WHITE)
    save("tools.svg", cv, "Tools: RAG, " + ", ".join(TOOLS))

banner(); card_fca(); card_datasherlock(); card_invoice(); tools()
button("website.svg", "WEB", WEBSITE, "Visit " + WEBSITE.lower())
button("linkedin.svg", "LINKEDIN", "LINKEDIN", "LinkedIn")
heading("h-projects.svg", "PROJECTS"); heading("h-tools.svg", "TOOLS")
