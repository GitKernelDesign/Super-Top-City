#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extraction des graphismes de SuperTopCity.html vers assets/.

Le jeu dessine tous ses sprites au pixel, en JS. On recharge donc son propre
code dans V8 (mini-racer) avec un canvas rasterise (cv_shim.js), on rejoue les
memes fonctions de dessin, puis on encode les resultats en PNG.
"""
import base64, json, os, re, sys
ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
sys.path.insert(0, ICI)
from py_mini_racer import MiniRacer            # pip install mini-racer
from pngtool import save_png, crop, scale, compose_frames

HTML = os.path.join(RACINE, 'SuperTopCity.html')
ROOT = os.path.join(RACINE, 'assets')

# ---------------------------------------------------------------- chargement
html = open(HTML, encoding='utf-8').read()
code = re.search(r'<script>(.*)</script>', html, re.S).group(1)
ctx = MiniRacer()
ctx.eval(open(os.path.join(ICI, 'cv_shim.js')).read())
ctx.eval(code)


def dump(expr):
    return base64.b64decode(ctx.eval(expr))


def out(rel):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    return p


def save(rel, w, h, rgba, level=9):
    p = out(rel)
    save_png(p, w, h, rgba, level)
    return p


def canvas(expr, w, h, rel):
    return save(rel, w, h, dump(expr))


def sheet(expr, fw, fh, n, rel):
    raw = dump(expr)
    frames = [raw[i*fw*fh*4:(i+1)*fw*fh*4] for i in range(n)]
    W, H, img = compose_frames(frames, fw, fh)
    return save(rel, W, H, img)


# ---------------------------------------------------------------- vehicules
CAR = 24   # taille d'une image de rotation (12x18 + marge)
TRK = 36
MTO = 18

# (nom, appel paintCar, index de sprite)
CARS = [
    ('berline_bleue',    "paintCar(g,'#0058f8','#003cb0')",                'SPR.civ[0]'),
    ('berline_verte',    "paintCar(g,'#00a800','#005800')",                'SPR.civ[1]'),
    ('berline_violette', "paintCar(g,'#7458f8','#3c2890',{stripes:true})", 'SPR.civ[2]'),
    ('berline_grise',    "paintCar(g,'#bcbcbc','#686868')",                'SPR.civ[3]'),
    ('berline_orange',   "paintCar(g,'#e45c10','#883000',{spoiler:true})", 'SPR.civ[4]'),
    ('berline_cyan',     "paintCar(g,'#20b8d8','#006880')",                'SPR.civ[5]'),
    ('taxi',             "paintCar(g,'#f8b800','#a87800',{taxi:true})",    'SPR.taxi'),
    ('police_gyro_a',    "paintCar(g,'#fcfcfc','#909090',{police:true,light:0})", 'SPR.pol0'),
    ('police_gyro_b',    "paintCar(g,'#fcfcfc','#909090',{police:true,light:1})", 'SPR.pol1'),
    ('voiture_joueur',   "paintCar(g,'#f83800','#901c00',{stripes:true,spoiler:true})", 'SPR.hero'),
]
TRUCKS = [
    ('camion_blanc', "paintTruck(g,'#fcfcfc','#909090')", 'SPR.truck[0]'),
    ('camion_bleu',  "paintTruck(g,'#0058f8','#003cb0')", 'SPR.truck[1]'),
    ('camion_rouge', "paintTruck(g,'#f83800','#901c00')", 'SPR.truck[2]'),
    ('camion_jaune', "paintTruck(g,'#f8b800','#a87800')", 'SPR.truck[3]'),
]
MOTO_COLS = [('rouge', '#f83800', '#901c00'), ('bleue', '#0058f8', '#003cb0'),
             ('verte', '#00a800', '#005800'), ('jaune', '#f8d878', '#a88830')]

print('vehicules...')
for name, painter, sprite in CARS:
    sheet('__pack(%s.f)' % sprite, CAR, CAR, 32, 'vehicules/%s.png' % name)
    canvas("(function(){var c=__mk(12,18);var g=c.getContext('2d');%s;return __dump(c);})()" % painter,
           12, 18, 'vehicules/sprites_base/%s.png' % name)

for name, painter, sprite in TRUCKS:
    sheet('__pack(%s.f)' % sprite, TRK, TRK, 32, 'vehicules/%s.png' % name)
    canvas("(function(){var c=__mk(16,28);var g=c.getContext('2d');%s;return __dump(c);})()" % painter,
           16, 28, 'vehicules/sprites_base/%s.png' % name)

# camion de pompier : caisse 16 x 30, comme les autres camions mais peinte a part
CELL_P = int(ctx.eval('SPR.pompier.f[0].width'))
sheet('__pack(SPR.pompier.f)', CELL_P, CELL_P, 32, 'vehicules/camion_pompier.png')
canvas("(function(){var c=__mk(16,30);paintPompier(c.getContext('2d'));return __dump(c);})()",
       16, 30, 'vehicules/sprites_base/camion_pompier.png')

# ambulance : caisse 16 x 30, blanche a bande rouge, croix et gyrophare bleu
CELL_A = int(ctx.eval('SPR.ambulance.f[0].width'))
sheet('__pack(SPR.ambulance.f)', CELL_A, CELL_A, 32, 'vehicules/ambulance.png')
canvas("(function(){var c=__mk(16,30);paintAmbulance(c.getContext('2d'));return __dump(c);})()",
       16, 30, 'vehicules/sprites_base/ambulance.png')

# tramway : la caisse fait 13 x 36, la planche utilise la taille de cellule du jeu
CELL = int(ctx.eval('SPR.tram.f[0].width'))
sheet('__pack(SPR.tram.f)', CELL, CELL, 32, 'vehicules/tramway.png')
canvas("(function(){var c=__mk(13,36);paintTram(c.getContext('2d'));return __dump(c);})()",
       13, 36, 'vehicules/sprites_base/tramway.png')

# train : locomotive 13 x 40 et wagon 13 x 36, memes planches de 32 rotations
for nom, spr, painter, bw, bh in (('locomotive', 'SPR.loco', 'paintLoco', 13, 40),
                                  ('wagon', 'SPR.wagon', 'paintWagon', 13, 36)):
    cell = int(ctx.eval('%s.f[0].width' % spr))
    sheet('__pack(%s.f)' % spr, cell, cell, 32, 'vehicules/%s.png' % nom)
    canvas("(function(){var c=__mk(%d,%d);%s(c.getContext('2d'));return __dump(c);})()"
           % (bw, bh, painter), bw, bh, 'vehicules/sprites_base/%s.png' % nom)

NPILOTES = int(ctx.eval('MOTO_PILOTES.length'))
for i, (col, body, dark) in enumerate(MOTO_COLS):
    for suffix, arr in (('', 'moto'), ('_stationnee', 'motoPark'), ('_joueur', 'motoHero')):
        k = i * NPILOTES if arr == 'moto' else i     # 1er pilote de ce coloris
        sheet('__pack(SPR.%s[%d].f)' % (arr, k), MTO, MTO, 32,
              'vehicules/moto_%s%s.png' % (col, suffix))
        canvas("(function(){var c=__mk(8,12);var g=c.getContext('2d');"
               "paintMoto(g,'%s','%s',%s);return __dump(c);})()"
               % (body, dark, "{rider:false}" if arr == 'motoPark' else
                  "{hero:true}" if arr == 'motoHero' else "MOTO_PILOTES[0]"),
               8, 12, 'vehicules/sprites_base/moto_%s%s.png' % (col, suffix))

# tous les pilotes de la circulation, cote a cote (veste, carnation, casque)
NL = NPILOTES
canvas("(function(){var c=__mk(%d,12);var g=c.getContext('2d');"
       "for(var i=0;i<MOTO_PILOTES.length;i++){"
       "var b=MOTO_COLS[i%%MOTO_COLS.length];g.save();g.translate(i*12,0);"
       "paintMoto(g,b[0],b[1],MOTO_PILOTES[i]);g.restore();}"
       "return __dump(c);})()" % (NL * 12),
       NL * 12, 12, 'vehicules/sprites_base/motos_pilotes.png')

# --------------------------------------------------------------- personnages
print('personnages...')
for i, shirt in enumerate(['#f83800', '#0058f8', '#00a800', '#f8b800', '#f878f8', '#20e8d8', '#fcfcfc']):
    noms = ['rouge', 'bleu', 'vert', 'jaune', 'rose', 'turquoise', 'blanc']
    for f in (0, 1):
        canvas("(function(){var c=__mk(9,12);drawPed(c.getContext('2d'),"
               "{x:4,y:6,shirt:'%s',frame:%d});return __dump(c);})()" % (shirt, f),
               9, 12, 'personnages/pieton_%s_%d.png' % (noms[i], f + 1))

# agents en uniforme : policier (marche, radio) et pompier
for f in (0, 1):
    canvas("(function(){var c=__mk(9,12);drawPed(c.getContext('2d'),"
           "{x:4,y:6,metier:'flic',skin:'#8c5a2c',frame:%d});return __dump(c);})()" % f,
           9, 12, 'personnages/policier_%d.png' % (f + 1))
canvas("(function(){var c=__mk(13,18);drawPed(c.getContext('2d'),"
       "{x:6,y:12,metier:'flic',skin:'#8c5a2c',radio:1,frame:0});return __dump(c);})()",
       13, 18, 'personnages/policier_renfort.png')
for f in (0, 1):
    canvas("(function(){var c=__mk(9,12);drawPed(c.getContext('2d'),"
           "{x:4,y:6,metier:'pompier',skin:'#fcb888',frame:%d});return __dump(c);})()" % f,
           9, 12, 'personnages/pompier_%d.png' % (f + 1))
# les cinq carnations de policier, cote a cote (le jeu en tire une au hasard)
SKINS_FLIC = ['#4a2c18', '#6c4020', '#8c5a2c', '#b8804c', '#fcb888']
canvas("(function(){var c=__mk(47,12);var g=c.getContext('2d');var S=%s;"
       "for(var i=0;i<S.length;i++) drawPed(g,{x:4+i*9,y:6,metier:'flic',skin:S[i],frame:0});"
       "return __dump(c);})()" % json.dumps(SKINS_FLIC),
       47, 12, 'personnages/policiers_carnations.png')
# conducteur jete hors de sa voiture : il est au sol, etourdi
canvas("(function(){var c=__mk(11,17);drawPed(c.getContext('2d'),"
       "{x:5,y:10,shirt:'#f83800',skin:'#8c5a2c',hair:'#202020',jete:0.6,frame:0});"
       "return __dump(c);})()", 11, 17, 'personnages/conducteur_ejecte.png')

for f in (0, 1):
    canvas("(function(){player.walk=%d;punchT=0;player.ang=0;var c=__mk(14,13);"
           "drawPlayerFoot(c.getContext('2d'),{x:5,y:7});return __dump(c);})()" % f,
           14, 13, 'personnages/joueur_a_pied_%d.png' % (f + 1))

canvas("(function(){player.walk=0;punchT=9;player.ang=0;var c=__mk(14,13);"
       "drawPlayerFoot(c.getContext('2d'),{x:5,y:7});punchT=0;return __dump(c);})()",
       14, 13, 'personnages/joueur_coup_de_poing.png')

for i, t in ((1, 0.70), (2, 0.20)):
    canvas("(function(){var c=__mk(13,13);drawClient(c.getContext('2d'),6,6,%s);"
           "return __dump(c);})()" % t, 13, 13, 'personnages/client_taxi_%d.png' % i)

# ---------------------------------------------------------------------- monde
print('monde (les trois cartes, 2016x2016)...')
MW_T = 2016
SLUGS = ['liberty_heights', 'vieux_port', 'neo_kowloon']
worlds = {}
for i, slug in enumerate(SLUGS):
    ctx.eval('buildWorld(MAPS[%d]);' % i)
    strips = []
    for y0 in range(0, MW_T, 126):
        strips.append(dump('__rows(mapCv,%d,126)' % y0))
    worlds[slug] = b''.join(strips)
    save('monde/cartes/carte_%s.png' % slug, MW_T, MW_T, worlds[slug], level=9)
    save('monde/cartes/mini_%s.png' % slug, 72, 72, dump('__dump(miniCv)'))
ctx.eval('buildWorld(MAPS[0]);')
world = worlds[SLUGS[0]]

# ---- tuiles : on repere des tuiles "propres" (hors toits et hors ombres)
#      et on les cherche dans les trois villes (certaines n'existent que sur une)
print('tuiles...')


def tuiles_propres(i):
    ctx.eval('buildWorld(MAPS[%d]);' % i)
    info = json.loads(ctx.eval(r"""
      (function(){
        const T = 16;
        const ombre = roofs.map(R => [R.x+4, R.y+5, R.w, R.h]);
        const bati  = roofs.map(R => [R.x, R.y, R.w, R.h]).concat(ombre);
        const arm   = armories.map(A => [Math.round(A.x)-12, Math.round(A.y)-12, 24, 24]);
        const tous  = bati.concat(arm);
        const propre = (tx,ty) => {
          const x0=tx*T, y0=ty*T, x1=x0+T, y1=y0+T;
          for(const r of tous)
            if(x0 < r[0]+r[2] && x1 > r[0] && y0 < r[1]+r[3] && y1 > r[1]) return false;
          return true;
        };
        const parType = {};
        for(let ty=0; ty<MH; ty++) for(let tx=0; tx<MW; tx++){
          const t = map[ty*MW+tx];
          if(!propre(tx,ty)) continue;
          (parType[t] = parType[t] || []);
          if(parType[t].length < 400) parType[t].push([tx,ty]);
        }
        return J({types:parType,
                  names:{0:'road',1:'side',2:'bld',3:'grass',4:'tree',5:'yard',6:'water',7:'path',
                         8:'sakura',9:'plaza',10:'vend',11:'quai',12:'ponton'}});
      })()
    """))
    return {info['names'][k]: v for k, v in info['types'].items()}, worlds[SLUGS[i]]


sources = [tuiles_propres(i) for i in range(3)]


def tile_colors(buf, tx, ty):
    s = set()
    for y in range(ty*16, ty*16+16):
        for x in range(tx*16, tx*16+16):
            i = (y * MW_T + x) * 4
            s.add(bytes(buf[i:i+3]))
    return s


rgb = lambda h: bytes(int(h[i:i+2], 16) for i in (1, 3, 5))
MARQUAGE, ZEBRE, EGOUT = rgb('#c0c0c0'), rgb('#b8b8b8'), rgb('#828282')
BORDURE = rgb('#c8c8c8')

voulu = {
    'asphalte':         ('road', lambda c: MARQUAGE not in c and ZEBRE not in c and EGOUT not in c),
    'asphalte_egout':   ('road', lambda c: EGOUT in c),
    'route_marquage':   ('road', lambda c: MARQUAGE in c),
    'passage_pieton':   ('road', lambda c: ZEBRE in c),
    'trottoir':         ('side', lambda c: BORDURE not in c),
    'trottoir_bordure': ('side', lambda c: BORDURE in c),
    'pelouse':          ('grass', lambda c: rgb('#684400') not in c),
    'arbre':            ('tree', lambda c: rgb('#684400') in c),
    'cour':             ('yard', lambda c: rgb('#6c6c6c') in c),
    'allee':            ('path', lambda c: rgb('#b0a48c') in c),
    'bassin':           ('water', lambda c: rgb('#0058a8') in c),
    'cerisier':         ('sakura', lambda c: rgb('#f8b8d0') in c),
    'parvis':           ('plaza', lambda c: rgb('#a8a8b8') in c and rgb('#9494a4') in c),
    'quai':             ('quai',  lambda c: rgb('#d8c840') not in c and rgb('#9c9c98') in c),
    'quai_bordure':     ('quai',  lambda c: rgb('#d8c840') in c and rgb('#b8b8b4') in c),
    'ponton':           ('ponton', lambda c: rgb('#a07040') in c and rgb('#c8a060') in c),
}
for nom, (typ, pred) in voulu.items():
    trouve = False
    for types, buf in sources:
        for (tx, ty) in types.get(typ, []):
            if pred(tile_colors(buf, tx, ty)):
                save('monde/tuiles/%s.png' % nom, 16, 16,
                     crop(buf, MW_T, tx*16, ty*16, 16, 16))
                trouve = True
                break
        if trouve:
            break
    if not trouve:
        print('  ! tuile introuvable :', nom)
ctx.eval('buildWorld(MAPS[0]);')

# le distributeur est toujours colle a un mur : aucune tuile n'en est "propre",
# on rejoue donc directement son dessin (tuileVend est deterministe).
canvas("(function(){var c=__mk(16,16);tuileVend(c.getContext('2d'),0,0);return __dump(c);})()",
       16, 16, 'monde/tuiles/distributeur.png')

# ---- toits (immeubles, maisons, magasins, enseigne d'armurerie)
print('toits...')
ROOF_COLS = json.loads(ctx.eval('J(ROOF_COLS)'))
HOUSE_COLS = json.loads(ctx.eval('J(HOUSE_COLS)'))
SHOP_COLS = json.loads(ctx.eval('J(SHOP_COLS)'))

for style, cols, nom in (('tower', ROOF_COLS, 'immeuble'),
                         ('house', HOUSE_COLS, 'maison'),
                         ('shop', SHOP_COLS, 'magasin')):
    for i, col in enumerate(cols[:4]):
        js = ("(function(){var c=__mk(78,78);var g=c.getContext('2d');"
              "var R={x:6,y:6,w:64,h:64,style:'%s',col:%s,front:0,seed:%d};"
              "g.fillStyle='rgba(0,0,0,0.32)';g.fillRect(R.x+4,R.y+5,R.w,R.h);"
              "drawRoof(g,R);return __dump(c);})()" % (style, json.dumps(col), 137 + 31 * i))
        canvas(js, 78, 78, 'monde/toits/%s_%d.png' % (nom, i + 1))

# caserne des pompiers : toit complet, portes de garage vers la rue
for front, nom in ((1, 'caserne_1'), (2, 'caserne_2')):
    canvas("(function(){var c=__mk(78,78);var g=c.getContext('2d');"
           "var R={x:6,y:6,w:64,h:64,style:'caserne',col:['#b02418','#5c1008'],"
           "front:%d,seed:17};"
           "g.fillStyle='rgba(0,0,0,0.32)';g.fillRect(R.x+4,R.y+5,R.w,R.h);"
           "drawRoof(g,R);return __dump(c);})()" % front, 78, 78,
           'monde/toits/%s.png' % nom)

# hopital : toit complet, heliport et entree des urgences vers la rue
for front, nom in ((1, 'hopital_1'), (2, 'hopital_2')):
    canvas("(function(){var c=__mk(78,78);var g=c.getContext('2d');"
           "var R={x:6,y:6,w:64,h:64,style:'hopital',col:['#e4e4ec','#8c8ca0'],"
           "front:%d,seed:23};"
           "g.fillStyle='rgba(0,0,0,0.32)';g.fillRect(R.x+4,R.y+5,R.w,R.h);"
           "drawRoof(g,R);return __dump(c);})()" % front, 78, 78,
           'monde/toits/%s.png' % nom)

# hangars industriels : planche de 4 teintes, toit 64x48 (le reste est la cour)
for i, col in enumerate(['#70707a', '#7c6a5a', '#616b78', '#6d6558']):
    js = ("(function(){var c=__mk(78,78);var g=c.getContext('2d');"
          "var R={x:6,y:6,w:64,h:48,style:'usine',col:'%s',front:0,seed:%d};"
          "g.fillStyle='rgba(0,0,0,0.32)';g.fillRect(R.x+4,R.y+5,R.w,R.h);"
          "drawRoof(g,R);return __dump(c);})()" % (col, 137 + 31 * i))
    canvas(js, 78, 78, 'monde/toits/usine_%d.png' % (i + 1))

canvas("(function(){var c=__mk(14,9);var g=c.getContext('2d');"
       "var R={x:4,y:2,w:6,h:6,style:'shop',col:['#f8d878','#a88830'],front:0,seed:5};"
       "drawArmory(g,{x:-99,y:-99,roof:R});return __dump(c);})()",
       14, 9, 'monde/toits/enseigne_armurerie.png')
canvas("(function(){var c=__mk(12,5);var g=c.getContext('2d');"
       "var R={x:100,y:100,w:6,h:6,style:'shop',col:['#f8d878','#a88830'],front:0,seed:5};"
       "drawArmory(g,{x:6,y:2,roof:R});return __dump(c);})()",
       12, 5, 'monde/toits/porte_armurerie.png')

# ---- quartiers : 4 pates de maisons representatifs
print('quartiers (un par carte)...')
for i, slug in enumerate(SLUGS):
    ctx.eval('buildWorld(MAPS[%d]);' % i)
    b = json.loads(ctx.eval(r"""
      (function(){
        let best=null;
        for(const R of roofs){
          const bx=Math.floor(R.x/(BLOCK*TILE)), by=Math.floor(R.y/(BLOCK*TILE));
          if(bx<1||by<1||bx>NB-2||by>NB-2) continue;
          if(R.w>=48 && R.h>=32 && (!best || R.w*R.h > best[2]))
            best=[bx,by,R.w*R.h];
        }
        return J(best);
      })()
    """))
    if not b:
        print('  ! quartier introuvable pour', slug)
        continue
    strips = []
    for y0 in range(0, MW_T, 126):
        strips.append(dump('__rows(mapCv,%d,126)' % y0))
    carte = b''.join(strips)
    save('monde/quartiers/quartier_%s.png' % slug, 144, 144,
         crop(carte, MW_T, b[0]*144, b[1]*144, 144, 144))


# ---- industrie : 2 x 2 patés autour d'une grappe de hangars, par carte
print('industrie (les grappes de hangars)...')
for i, slug in enumerate(SLUGS):
    ctx.eval('buildWorld(MAPS[%d]);' % i)
    q = json.loads(ctx.eval(
        "(function(){ for(const k of INDUSTRIEL){ return J(k.split(',').map(Number)); }"
        " return J(null); })()"))
    if not q:
        print('  ! aucune zone industrielle pour', slug)
        continue
    strips = []
    for y0 in range(0, MW_T, 126):
        strips.append(dump('__rows(mapCv,%d,126)' % y0))
    carte = b''.join(strips)
    x0 = max(0, min(MW_T - 288, q[0] * 144))
    y0 = max(0, min(MW_T - 288, q[1] * 144))
    save('monde/industrie/grappe_%s.png' % slug, 288, 288,
         crop(carte, MW_T, x0, y0, 288, 288))


# ---- le port industriel de LE VIEUX PORT : quatre morceaux de la rangée du haut
print('port (LE VIEUX PORT)...')
ctx.eval('buildWorld(MAPS[1]);')
carte = worlds['vieux_port']
PORT_CROPS = (('ponton_peche',         96,   0, 384, 152),
              ('terminal_conteneurs', 576,   0, 384, 152),
              ('porte_conteneurs',    608,  20, 352, 112),
              ('grue_et_phare',      1440,   0, 560, 152))
for nom, x, y, w, h in PORT_CROPS:
    save('monde/port/%s.png' % nom, w, h, crop(carte, MW_T, x, y, w, h))


# ---- monuments de NEO-KOWLOON (Tokyo) : chaque dessin est rejoue tel quel
print('monuments...')
MONUMENTS = [
    ('tour_de_tokyo',   'drawTokyoTower'),
    ('pagode_sensoji',  'drawPagode'),
    ('hall_sensoji',    'drawTemple'),
    ('tour_vitree_shinjuku', 'drawGlassTower'),
    ('boutique_neon_akihabara', 'drawNeonShop'),
    ('sanctuaire',      'drawShrine'),
]
for nom, fn in MONUMENTS:
    canvas("(function(){var c=__mk(78,78);var g=c.getContext('2d');"
           "var R={x:7,y:7,w:64,h:64,style:'%s',col:['#b04018','#582008'],front:0,seed:91};"
           "%s(g,R);return __dump(c);})()" % (nom, fn), 78, 78,
           'monde/monuments/%s.png' % nom)

# pont rouge sur la Sumida : 48 x 80 px en jeu
canvas("(function(){var c=__mk(48,80);var g=c.getContext('2d');"
       "g.save();g.translate(0,-64);drawBridge(g,0,0);g.restore();return __dump(c);})()",
       48, 80, 'monde/monuments/pont_rouge_sumida.png')

# carrefour de Shibuya : 48 x 48 px, le damier piéton complet
canvas("(function(){var c=__mk(48,48);var g=c.getContext('2d');"
       "g.fillStyle='#4c4c4c';g.fillRect(0,0,48,48);"          # l'asphalte, sinon le
       "g.save();g.translate(-1152,-1296);drawShibuya(g);g.restore();"   # damier blanc
       "return __dump(c);})()",                                # serait invisible
       48, 48, 'monde/monuments/carrefour_shibuya.png')

# ---------------------------------------------------------------- tramway
# (LIBERTY HEIGHTS n'a ni tramway ni train : on illustre NEO-KOWLOON)
print('tramway...')
ctx.eval('buildWorld(MAPS[2]);')
tr = json.loads(ctx.eval(r"""(function(){
  const a = TRAM.arrets[0], sp = TRAM.spans[0], r = TRAM.rampes[0];
  return J({quai:[Math.round(TRAM.pts[a.i].x), Math.round(TRAM.pts[a.i].y)],
            viaduc:[sp.boite.x, sp.boite.y, sp.boite.w, sp.boite.h],
            rampe:[r.boite.x, r.boite.y, r.boite.w, r.boite.h]});
})()"""))
t0 = worlds['neo_kowloon']


def cadre(cx, cy, w, h):
    x = max(0, min(MW_T - w, cx - w // 2))
    y = max(0, min(MW_T - h, cy - h // 2))
    return x, y


qx, qy = tr['quai']
x, y = cadre(qx, qy, 112, 88)
save('monde/tramway/quai.png', 112, 88, crop(t0, MW_T, x, y, 112, 88))

vx, vy, vw, vh = tr['viaduc']
x, y = cadre(vx + vw // 2, vy + vh // 2, max(120, vw + 70), max(96, vh + 70))
save('monde/tramway/viaduc.png', max(120, vw + 70), max(96, vh + 70),
     crop(t0, MW_T, x, y, max(120, vw + 70), max(96, vh + 70)))

rx, ry, rw, rh = tr['rampe']
x, y = cadre(rx + rw // 2 + (16 if rw < rh else 0), ry + rh // 2 + (16 if rw >= rh else 0), 120, 120)
save('monde/tramway/rampe.png', 120, 120, crop(t0, MW_T, x, y, 120, 120))

# --------------------------------------------------------------------- train
print('train...')
ctx.eval('buildWorld(MAPS[2]);')
trn = json.loads(ctx.eval(r"""(function(){
  const M = TRAIN.pts.length;
  const a = TRAIN.arrets[0];
  // un point de voie bien droit et loin de toute gare, pour montrer le ballast
  let k = a.i;
  for (let d = 40; d < M; d++) {
    const m = (a.i + d) % M, n = trainNorm(m);
    if (Math.abs(n.tx) < 0.99 && Math.abs(n.ty) < 0.99) continue;
    let loin = true;
    for (const g of TRAIN.arrets) {
      const dd = Math.abs(trainMod((m - g.i) * TRAIN.pas));
      if (Math.min(dd, TRAIN.total - dd) < 260) loin = false;
    }
    if (loin) { k = m; break; }
  }
  const p = TRAIN.pts[a.i];
  return J({voie: [Math.round(TRAIN.pts[k].x), Math.round(TRAIN.pts[k].y)],
            gare: [Math.round(p.x), Math.round(p.y)]});
})()"""))

vx, vy = trn['voie']
x, y = cadre(vx, vy, 128, 112)
save('monde/train/voie.png', 128, 112, crop(t0, MW_T, x, y, 128, 112))

gx, gy = trn['gare']
x, y = cadre(gx, gy, 128, 112)
save('monde/train/gare.png', 128, 112, crop(t0, MW_T, x, y, 128, 112))

# ---------------------------------------------------------------- interface
print('interface...')
gl = json.loads(ctx.eval(r"""
(function(){
  const chars = " ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
              + "0123456789.,:;!?()+-*/$%&#@'\"=<>[]_—’★ÉÈÊËÀÂÔÖÎÏÛÙÜÇÍÓ";
  const COLS = 12, CW = 8, CH = 14;
  const rows = Math.ceil(chars.length/COLS);
  const c = __mk(COLS*CW, rows*CH);
  const g = c.getContext('2d');
  g.imageSmoothingEnabled = false;
  for(let i=0;i<chars.length;i++){
    const gx = (i%COLS)*CW, gy = Math.floor(i/COLS)*CH;
    g.drawImage(glyphCanvas(chars[i], '#fcfcfc'), gx, gy);
  }
  return J({w:c.width, h:c.height, n:chars.length});
})()
"""))
# la planche de police est rejouee une seconde fois pour recuperer ses pixels
glyph_js = r"""
(function(){
  const chars = " ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
              + "0123456789.,:;!?()+-*/$%&#@'\"=<>[]_—’★ÉÈÊËÀÂÔÖÎÏÛÙÜÇÍÓ";
  const COLS = 12, CW = 8, CH = 14;
  const rows = Math.ceil(chars.length/COLS);
  const c = __mk(COLS*CW, rows*CH);
  const g = c.getContext('2d');
  g.imageSmoothingEnabled = false;
  for(let i=0;i<chars.length;i++){
    const gx = (i%COLS)*CW, gy = Math.floor(i/COLS)*CH;
    g.drawImage(glyphCanvas(chars[i], '#fcfcfc'), gx, gy);
  }
  return __dump(c);
})()
"""
save('interface/police_5x7.png', gl['w'], gl['h'], dump(glyph_js))

canvas("(function(){var c=__mk(160,20);text(c.getContext('2d'),'SUPER TOP-CITY 1987',2,12,'#f8b800');"
       "return __dump(c);})()", 160, 20, 'interface/exemple_texte.png')

ctx.eval('wanted=5;')
canvas("(function(){var c=__mk(44,10);drawWanted(c.getContext('2d'),22,8);return __dump(c);})()",
       44, 10, 'interface/etoiles_recherche_allumees.png')
ctx.eval('wanted=2;')
canvas("(function(){var c=__mk(44,10);drawWanted(c.getContext('2d'),22,8);return __dump(c);})()",
       44, 10, 'interface/etoiles_recherche_2sur5.png')
ctx.eval('wanted=0;')

# ------------------------------------------------------------------- effets
print('effets...')
canvas("(function(){var c=__mk(10,10);drawPuff(c.getContext('2d'),4,4);return __dump(c);})()",
       10, 10, 'effets/fumee.png')
canvas("(function(){var c=__mk(20,20);drawScorch(c.getContext('2d'),{x:10,y:10,s:5});return __dump(c);})()",
       20, 20, 'effets/trace_brulure.png')
canvas("(function(){var c=__mk(20,20);drawBlood(c.getContext('2d'),{x:10,y:10,s:7});return __dump(c);})()",
       20, 20, 'effets/flaque_sang.png')
for i, t in enumerate((0.06, 0.20, 0.34)):
    canvas("(function(){blasts.length=0;blasts.push({x:0,y:0,t:%s});"
           "var c=__mk(44,44);drawBlasts(c.getContext('2d'),-22,-22);blasts.length=0;"
           "return __dump(c);})()" % t, 44, 44, 'effets/explosion_%d.png' % (i + 1))
canvas("(function(){T=0;var c=__mk(28,26);drawMarker(c.getContext('2d'),14,13,'P','#f8b800');return __dump(c);})()",
       28, 26, 'effets/marqueur_pickup.png')
canvas("(function(){T=0;var c=__mk(28,26);drawMarker(c.getContext('2d'),14,13,'$','#20e8d8');return __dump(c);})()",
       28, 26, 'effets/marqueur_livraison.png')


# ------------------------------------------------------------------ apercus
print('apercus (rendus reels du jeu)...')


def ecran(js, nom):
    r = ctx.eval("(function(){try{%s}catch(e){return String(e);}return 'ok';})()" % js)
    if r == 'ok':
        save('apercus/%s.png' % nom, 256, 224, dump('__dump(cv)'))
    else:
        print('  !', nom, r)


ecran("buildWorld(MAPS[0]); state='title'; menuIdx=0; draw();", 'ecran_menu')
ecran("menuIdx=2; draw();", 'ecran_menu_carte')
ecran("state='rules'; draw();", 'ecran_regles')
ecran("state='maps'; carteIdx=1; draw();", 'ecran_choix_carte')
# on roule quelques secondes : la rue se garnit de circulation et le joueur
# n'est plus planté au milieu du carrefour (sinon le trafic attend hors champ)
for i, slug in enumerate(SLUGS):
    ecran("setMap(%d); state='play'; msgT=0; keys.ArrowUp=true;"
          "for(let n=0;n<220;n++){ T+=1/60; update(1/60);"
          "  if(n===120) keys.ArrowLeft=true; if(n===130) keys.ArrowLeft=false; }"
          "keys.ArrowUp=false; keys.ArrowLeft=false; msgT=0; draw();" % i,
          'ecran_jeu_%s' % slug)
# la police saute de la voiture et poursuit le joueur a pied
ecran("setMap(0); state='play'; player.mode='foot'; player.car=null; player.z=0;"
      "crime(1);"
      "const cp=mkCop(player.x+76,player.y,Math.PI); cp.spd=110; cars.push(cp);"
      "for(let n=0;n<44;n++){ T+=1/60; update(1/60); }"
      "msgT=0; draw();", 'ecran_police')
for etat, nom, extra in (('pause', 'ecran_pause', "msgT=0;"),
                         ('arrest', 'ecran_arrestation', "msgT=0; arrestT=0; arrestLose=50; arrestGun=true;"),
                         ('gameover', 'ecran_game_over', "msgT=0; gameOverT=0; T=0.75;")):
    ecran("%s state='%s'; draw();" % (extra, etat), nom)

# le menu dans les trois autres langues du jeu (le français reste la référence)
for code, nom in (('en', 'ecran_menu_anglais'), ('es', 'ecran_menu_espagnol'),
                  ('de', 'ecran_menu_allemand')):
    ecran("state='title'; menuIdx=3; lang='%s'; draw(); lang='fr';" % code, nom)

print('termine :', ROOT)
