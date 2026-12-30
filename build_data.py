# Rebuild data.js:  python3 build_data.py flx-flights-by-date.csv
import csv,json,sys,datetime as dt
rows=list(csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')))
day=dt.date.fromisoformat
start=min(day(r['date']) for r in rows); n=(max(day(r['date']) for r in rows)-start).days+1
F={}
for r in rows:
    dep=r['type']=='Departure'
    k=(int(dep),r['destination' if dep else 'origin'],r['airline'],r['flight_number'],r['time_la'],r['terminal'],r['gate'])
    m=F.setdefault(k,['0']*n)
    if r['status']!='Canceled': m[(day(r['date'])-start).days]='1'
open('data.js','w').write('const DATA='+json.dumps({'start':str(start),'days':n,'flights':[[*k,''.join(v)] for k,v in F.items()]},ensure_ascii=False,separators=(',',':'))+';')
