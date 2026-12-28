# Plano vigente en https://www.jgpa.es/el-hemiciclo. El JSON contiene número de escaño y coordenadas del retrato.
from pathlib import Path
import json
root=Path(__file__).resolve().parents[2]
file=root/'data/escanos.json'
plans=json.loads(file.read_text(encoding='utf8'))
seats=json.loads(Path(__file__).with_suffix('.json').read_text())
empty='773,989 719,989 826,999 666,999 921,1052 536,1093 984,1140 1001,1191 746,901 806,906 863,921 629,921 690,811 636,822 584,839 746,716 798,719 694,719 852,727 902,741 590,741 954,759 363,880 1165,921 327,921 918,1293 574,1293 978,1293 514,1293'
a=[[x,y,0] for n,x,y in seats.values()]+[[*map(int,s.split(',')),0] for s in empty.split()]
assert len(seats)==len({v[0] for v in seats.values()})==45
plans['asturias']=dict(v=[280,680,932,648],s=[40,40,9],a=a,d={k:i for i,k in enumerate(seats)},n={k:v[0] for k,v in seats.items()},t=[746,1128,58,21])
file.write_text(json.dumps(plans,ensure_ascii=False,separators=(',',':')),encoding='utf8')
