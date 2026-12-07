import json
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
source=Path(r'C:\Users\alexa\tesis-star-tracker\Documentacion\Ensayos_G5\Piloto_aleatorio_100\P001')
data=json.loads((source/'resultado.json').read_text(encoding='utf-8'))
img=Image.open(source/'foto.png').convert('RGB').resize((1280,960),Image.Resampling.NEAREST)
draw=ImageDraw.Draw(img)
font=ImageFont.truetype(r'C:\Windows\Fonts\arialbd.ttf',30)
ids={a['indice_centroide']:a['id_catalogo'] for a in data['asociaciones']}
for c in data['lista_centroides']:
    idx=c['indice']; x=c['x']*4; y=c['y']*4
    color='#ffcc00' if idx==0 else '#00e5ff'
    draw.ellipse((x-18,y-18,x+18,y+18),outline=color,width=3)
    label=f'{idx}: sin ID' if idx==0 else f'{idx}: ID {ids[idx]}'
    lx=x-150 if x>1100 else x+20; lx=min(max(lx,4),1080); ly=min(max(y-18,4),925)
    draw.text((lx,ly),label,font=font,fill=color,stroke_width=3,stroke_fill='black')
img.save('figuras/p001_centroides_asociaciones.png')


