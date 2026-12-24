from contextlib import asynccontextmanager
from pathlib import Path
import csv, io, json, sqlite3, subprocess, threading
from typing import Literal
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, Response
from pydantic import BaseModel
from engine import Engine

ROOT=Path(__file__).resolve().parent
DB=ROOT/'incidents.sqlite3'
lock=threading.Lock()
Mode=Literal['full','nolog','status']

def simulate(cases):
    proc=subprocess.run(['node',str(ROOT/'services.mjs')], input=json.dumps(cases), text=True,
                        capture_output=True,check=True,timeout=30)
    return json.loads(proc.stdout)

@asynccontextmanager
async def lifespan(app):
    with sqlite3.connect(DB) as db:
        db.execute('CREATE TABLE IF NOT EXISTS incidents(id TEXT PRIMARY KEY, scenario TEXT, evidence TEXT)')
    app.state.engine=Engine(simulate(['Healthy']*36)[3:])
    yield

app=FastAPI(title='TraceVeyra Lab', lifespan=lifespan)

@app.middleware('http')
async def local_only(request: Request, call_next):
    if request.headers.get('host','').split(':')[0] not in ('127.0.0.1','localhost','testserver'):
        return Response(status_code=403)
    origin=request.headers.get('origin')
    if origin and origin!='http://'+request.headers['host']:
        return Response(status_code=403)
    return await call_next(request)

class Trial(BaseModel):
    scenario: Literal['Healthy','Checkout','Payments','Activation']
    mode: Mode='full'

def report(record, mode):
    return dict(id=record['id'],charges=record['charges'],access=record['access'],mode=mode,
                **app.state.engine.rank(record['spans'],mode))

@app.get('/')
def home():
    return FileResponse(ROOT/'index.html')

@app.post('/api/run')
def run(trial:Trial):
    if not lock.acquire(blocking=False):
        raise HTTPException(409,'Another experiment is running.')
    try:
        record=simulate(['Healthy',trial.scenario])[-1]
        with sqlite3.connect(DB) as db:
            db.execute('INSERT INTO incidents VALUES (?,?,?)',(record['id'],trial.scenario,json.dumps(record)))
        return report(record,trial.mode)
    finally:
        lock.release()

@app.get('/api/history')
def history():
    with sqlite3.connect(DB) as db:
        return [r[0] for r in db.execute('SELECT id FROM incidents ORDER BY rowid DESC LIMIT 20')]

@app.get('/api/replay/{key}')
def replay(key:str, mode:Mode):
    with sqlite3.connect(DB) as db:
        row=db.execute('SELECT evidence FROM incidents WHERE id=?',(key,)).fetchone()
    if not row:
        raise HTTPException(404,'Unknown incident')
    return report(json.loads(row[0]),mode)

@app.get('/api/export.csv')
def export():
    out=io.StringIO()
    writer=csv.writer(out)
    writer.writerow(['id','injected','mode','adaptive','fixed'])
    with sqlite3.connect(DB) as db:
        for key,scenario,data in db.execute('SELECT * FROM incidents ORDER BY rowid'):
            for mode in ['full','nolog','status']:
                result=report(json.loads(data),mode)
                writer.writerow([key,scenario,mode,result['adaptive'],result['fixed']])
    return Response(out.getvalue(),media_type='text/csv',headers={'Content-Disposition':'attachment; filename=trials.csv'})

if __name__=='__main__':
    import uvicorn
    uvicorn.run(app,host='127.0.0.1',port=8000)
