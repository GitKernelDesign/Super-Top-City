#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Planche des nouveautes : une image unique qui rassemble les elements
ajoutes recemment (policiers a pied, conducteur ejecte, pompiers, camion de
pompier, hangars industriels, caserne, hopital et ambulance).

Comme le reste du dossier assets, tout est redessine par le code du jeu :
on recharge SuperTopCity.html dans V8 avec le canvas rasterise (cv_shim.js)
et on appelle les memes fonctions de dessin (drawPed, drawRoof, text).
"""
import base64, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
sys.path.insert(0, ICI)
from py_mini_racer import MiniRacer
from pngtool import save_png

HTML = os.path.join(RACINE, 'SuperTopCity.html')
html = open(HTML, encoding='utf-8').read()
code = re.search(r'<script>(.*)</script>', html, re.S).group(1)
ctx = MiniRacer()
ctx.eval(open(os.path.join(ICI, 'cv_shim.js')).read())
ctx.eval(code)

JS = r"""
(function(){
  var W=300, H=566;
  var c=__mk(W,H), g=c.getContext('2d');
  g.fillStyle='#0b0b16'; g.fillRect(0,0,W,H);
  g.fillStyle='#1c1c30'; g.fillRect(0,0,W,20);
  text(g,'NOUVEAUX ELEMENTS',W/2,13,'#f8b800','center');
  var y;

  // ---- police a pied ----
  y=32; text(g,'POLICE',8,y,'#20e8d8');
  g.fillStyle='#500c14'; g.fillRect(8,y+3,W-16,1);
  drawPed(g,{x:14,y:52,metier:'flic',skin:'#8c5a2c',frame:0});
  drawPed(g,{x:32,y:52,metier:'flic',skin:'#8c5a2c',frame:1});
  drawPed(g,{x:56,y:57,metier:'flic',skin:'#4a2c18',radio:1,frame:0});
  text(g,'MARCHE',10,70,'#8a8aa0');
  text(g,'RADIO',48,70,'#8a8aa0');
  var S=['#4a2c18','#6c4020','#8c5a2c','#b8804c','#fcb888'];
  for(var i=0;i<S.length;i++) drawPed(g,{x:104+i*11,y:52,metier:'flic',skin:S[i],frame:0});
  text(g,'CINQ CARNATIONS',100,70,'#8a8aa0');
  drawPed(g,{x:236,y:56,shirt:'#f83800',skin:'#8c5a2c',hair:'#202020',jete:0.6,frame:0});
  text(g,'CONDUCTEUR',212,70,'#8a8aa0');
  text(g,'EJECTE',224,78,'#8a8aa0');

  // ---- pompiers ----
  y=92; text(g,'POMPIERS',8,y,'#20e8d8');
  g.fillStyle='#500c14'; g.fillRect(8,y+3,W-16,1);
  drawPed(g,{x:14,y:112,metier:'pompier',skin:'#fcb888',frame:0});
  drawPed(g,{x:32,y:112,metier:'pompier',skin:'#fcb888',frame:1});
  text(g,'MARCHE',8,130,'#8a8aa0');
  var cc=__mk(16,30); paintPompier(cc.getContext('2d'));
  g.drawImage(cc,60,100);
  text(g,'CAMION DE POMPIER',52,138,'#8a8aa0');

  // ---- hangars industriels ----
  y=152; text(g,'INDUSTRIE',8,y,'#20e8d8');
  g.fillStyle='#500c14'; g.fillRect(8,y+3,W-16,1);
  var cols=['#70707a','#7c6a5a','#616b78','#6d6558'];
  for(var k=0;k<cols.length;k++){
    var dx=8+k*71;
    drawRoof(g,{x:dx,y:164,w:64,h:48,style:'usine',col:cols[k],front:k%2?3:0,seed:11+k});
  }
  text(g,'HANGARS A SHEDS',W/2,222,'#8a8aa0','center');

  // ---- caserne ----
  y=234; text(g,'CASERNE',8,y,'#20e8d8');
  g.fillStyle='#500c14'; g.fillRect(8,y+3,W-16,1);
  drawRoof(g,{x:8,y:246,w:64,h:64,style:'caserne',col:['#b02418','#5c1008'],front:1,seed:17});
  drawRoof(g,{x:80,y:246,w:64,h:64,style:'caserne',col:['#b02418','#5c1008'],front:2,seed:17});
  text(g,'PORTE A L EST',8,318,'#8a8aa0');
  text(g,'PORTE AU SUD',100,318,'#8a8aa0');

  // ---- hopital : toit, heliport et ambulance ----
  y=330; text(g,'HOPITAL',8,y,'#20e8d8');
  g.fillStyle='#500c14'; g.fillRect(8,y+3,W-16,1);
  drawRoof(g,{x:8,y:342,w:64,h:64,style:'hopital',col:['#e4e4ec','#8c8ca0'],front:1,seed:23});
  drawRoof(g,{x:80,y:342,w:64,h:64,style:'hopital',col:['#e4e4ec','#8c8ca0'],front:2,seed:23});
  var amb=__mk(16,30); paintAmbulance(amb.getContext('2d'));
  g.drawImage(amb,176,346);
  text(g,'URGENCES',8,418,'#8a8aa0');
  text(g,'HELIPORT',104,418,'#8a8aa0');
  text(g,'AMBULANCE',160,392,'#8a8aa0');

  // ---- le port industriel : un morceau de la carte du VIEUX PORT ----
  y=434; text(g,'PORT INDUSTRIEL',8,y,'#20e8d8');
  g.fillStyle='#500c14'; g.fillRect(8,y+3,W-16,1);
  buildWorld(MAPS[1]);                      // la carte du VIEUX PORT
  g.drawImage(mapCv, 616, 10, 284, 104, 8, 444, 284, 104);
  text(g,'QUAI, PORTE-CONTENEURS, PORTIQUES',8,558,'#8a8aa0');

  return __dump(c);
})()
"""

raw = base64.b64decode(ctx.eval(JS))
save_png(os.path.join(RACINE, 'assets', 'planche_nouveautes.png'), 300, 566, raw)
print('assets/planche_nouveautes.png : 300 x 566')
