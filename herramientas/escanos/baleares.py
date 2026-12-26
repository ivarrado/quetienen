# Asientos del Parlamento de las Islas Baleares -> data/escanos.json. Sitio real de cada uno, del plano oficial de noviembre de 2026
# (contingutsweb.parlamentib.es/comunicacio/11/HemicicleParlamentariperdiputatsagost2023_reduit.pdf, página 3). «g» son consejeros sin escaño; «-», vacíos.
import json,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); E=json.load(open(R+'/data/escanos.json')); F={r['co'] for r in json.load(open(R+'/herramientas/fuentes/baleares/fichas.json'))}
T="""605 224 382,- 181 424,531 138 466,533 121 526,537 121 583,509 121 640,503 121 696,600 121 752,524 370 402,546 328 443,604 286 485,545 245 527,543 222 583,541 222 640,469 222 696,472 222 752
520 442 501,544 398 546,527 356 586,433 325 640,- 325 696,434 325 752,530 516 410,418 476 444,- 557 371,- 611 369,494 665 367,523 720 368,- 775 367,606 828 367,532 883 369,495 930 400,554 969 437
- 540 524,- 597 493,- 680 493,547 760 493,- 843 493,- 897 519,- 458 622,- 424 697,- 424 752,- 985 620,477 1018 697,338 1018 752,74 607 750,407 665 750,534 721 737,192 778 750,55 834 750
525 1003 497,528 1048 541,535 1090 582,480 1117 640,342 1117 697,- 1117 752,559 1068 402,526 1112 443,542 1155 487,513 1196 527,564 1218 583,548 1218 640,538 1218 697,475 1218 752
522 1208 372,601 1260 414,562 1302 463,536 1318 526,540 1318 583,551 1318 640,539 1318 697,555 1318 752"""
A=[]; d={}
for z in T.replace('\n',',').split(','):
    c,x,y=z.split(); A.append([int(x),int(y)])
    if c!='-': d[c]=len(A)-1
assert set(d)==F,(set(d)^F)
E['baleares']={'v':[85,335,1270,450],'s':[40,40,10],'t':[720,620,58,21],'a':A,'d':d,'n':{}}
json.dump(E,open(R+'/data/escanos.json','w'),ensure_ascii=False,separators=(',',':')); print(len(A),len(d))
