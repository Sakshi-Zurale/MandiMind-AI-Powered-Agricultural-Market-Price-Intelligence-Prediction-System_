import sqlite3,hashlib,hmac,os,re
from pathlib import Path
from datetime import datetime
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
KEY="arrival_date,state,district,market,commodity,variety,grade"
def db(path=None):
    c=sqlite3.connect(path or os.getenv("MANDI_DB") or ROOT/"data/mandi_prices.sqlite")
    c.executescript(f"""CREATE TABLE IF NOT EXISTS prices(id INTEGER PRIMARY KEY,arrival_date TEXT,state TEXT,district TEXT,market TEXT,commodity TEXT,variety TEXT,grade TEXT,min_price REAL,max_price REAL,modal_price REAL,price_unit TEXT,source TEXT,fetched_at TEXT,UNIQUE({KEY}));
    CREATE TABLE IF NOT EXISTS imports(source TEXT,at TEXT,total INT,valid INT,rejected INT,inserted INT,updated INT,duplicates INT);
    CREATE TABLE IF NOT EXISTS farmers(id INTEGER PRIMARY KEY,name TEXT,mobile TEXT UNIQUE,email TEXT UNIQUE,state TEXT,district TEXT,salt BLOB,hash BLOB)""")
    return c
def import_csv(c,file):
    d=pd.read_csv(file,dtype=str,keep_default_na=False)
    d.columns=[x.replace("_x0020_","_").strip().lower() for x in d.columns]
    now=datetime.now().isoformat(timespec="seconds"); n=dict(ins=0,upd=0,dup=0); bad=[]
    for r in d.to_dict("records"):
        try:
            v={k:r.get(k,"").strip() for k in KEY.split(",")}
            if not all(v[k] for k in ("state","district","market","commodity")): raise ValueError("missing field")
            v["arrival_date"]=datetime.strptime(v["arrival_date"],"%d/%m/%Y").date().isoformat()
            lo,hi,mo=(float(r[k]) for k in ("min_price","max_price","modal_price"))
            if not 0<=lo<=mo<=hi or mo==0: raise ValueError("inconsistent price")
        except (ValueError,KeyError) as e: bad.append({**r,"reason":str(e)}); continue
        old=c.execute("SELECT id,min_price,max_price,modal_price FROM prices WHERE "+" AND ".join(k+"=?" for k in v),list(v.values())).fetchone()
        if not old:
            c.execute(f"INSERT INTO prices({KEY},min_price,max_price,modal_price,price_unit,source,fetched_at) VALUES({','.join('?'*13)})",[*v.values(),lo,hi,mo,"unconfirmed",Path(file).name,now]); n["ins"]+=1
        elif old[1:]!=(lo,hi,mo):
            c.execute("UPDATE prices SET min_price=?,max_price=?,modal_price=?,source=?,fetched_at=? WHERE id=?",(lo,hi,mo,Path(file).name,now,old[0])); n["upd"]+=1
        else: n["dup"]+=1
    c.execute("INSERT INTO imports VALUES(?,?,?,?,?,?,?,?)",(Path(file).name,now,len(d),len(d)-len(bad),len(bad),*n.values())); c.commit()
    if bad: pd.DataFrame(bad).to_csv(str(file)+".rejected.txt",index=False)
    return dict(total=len(d),rejected=len(bad),**n)
def prices(c,**f):
    f={k:v for k,v in f.items() if v}
    return pd.read_sql("SELECT * FROM prices WHERE 1=1"+"".join(f" AND {k}=?" for k in f)+" ORDER BY arrival_date",c,params=list(f.values()))
def latest(d):
    "Latest row for each market/variety/grade."
    return d.drop_duplicates(["state","district","market","commodity","variety","grade"],keep="last")
def moves(d):
    "Change per market/variety/grade between the last two reporting dates."
    days=sorted(d.arrival_date.unique())[-2:]
    if len(days)<2: return None
    k=["state","district","market","commodity","variety","grade"]
    a,b=(d[d.arrival_date==x].set_index(k).modal_price for x in days)
    m=pd.concat([a.rename(days[0]),b.rename(days[1])],axis=1,join="inner")
    if m.empty: return None
    m["change_%"]=((m[days[1]]/m[days[0]]-1)*100).round(1)
    return m.reset_index().drop(columns="commodity")
def summary(m):
    c=m["change_%"]; a,b=m.columns[-3:-1]
    return f"From {a} to {b}, across {len(m)} like-for-like records: {(c>0).sum()} rose, {(c<0).sum()} fell, {(c==0).sum()} unchanged; median change {c.median():+.1f}%."
ALIAS={"kanda":"onion","pyaz":"onion","कांदा":"onion","प्याज":"onion","tamatar":"tomato","टोमॅटो":"tomato","टमाटर":"tomato","soybean":"soyabean","सोयाबीन":"soyabean","makka":"maize","मका":"maize","मक्का":"maize","gehu":"wheat","गहू":"wheat","गेहूं":"wheat","batata":"potato","aloo":"potato","बटाटा":"potato","आलू":"potato","kapus":"cotton","कापूस":"cotton","rice":"paddy(common)","onions":"onion","tomatoes":"tomato","potatoes":"potato"}
def value(price,kg): return price*kg/100  # only valid if price is per quintal
def _h(p,s): return hashlib.pbkdf2_hmac("sha256",p.encode(),s,600000)
def register(c,name,mobile,email,state,district,pw,pw2):
    if not name.strip() or not re.fullmatch(r"[6-9]\d{9}",mobile): return "Enter your name and a 10-digit mobile number."
    if email and not re.fullmatch(r"[^@\s]+@[^@\s]+\.\w+",email): return "Enter a valid email."
    if len(pw)<8 or pw!=pw2: return "Passwords must match and have 8+ characters."
    s=os.urandom(16)
    try: c.execute("INSERT INTO farmers(name,mobile,email,state,district,salt,hash) VALUES(?,?,?,?,?,?,?)",(name.strip(),mobile,email.lower() or None,state,district,s,_h(pw,s))); c.commit()
    except sqlite3.IntegrityError: return "That mobile number or email is already registered."
def login(c,who,pw):
    r=c.execute("SELECT name,state,district,salt,hash FROM farmers WHERE mobile=? OR email=?",(who.strip(),who.strip().lower())).fetchone()
    if r and hmac.compare_digest(r[4],_h(pw,r[3])): return dict(name=r[0],state=r[1],district=r[2])
def ask(c,q):
    from .forecasting import train_and_forecast
    t=q.lower(); d=prices(c)
    for word,name in ALIAS.items(): t=re.sub(rf"(?<![a-z]){word}(?![a-z])",name,t)
    def find(col): return next((x for x in sorted(d[col].unique(),key=len,reverse=True) if re.search(rf"(?<!\w){re.escape(x.lower())}(?!\w)",t)),None)
    crop,state,dist,mkt=(find(k) for k in ("commodity","state","district","market"))
    if not crop: return "Please include the crop name as listed, for example: onion price in Maharashtra.",None
    m=prices(c,commodity=crop,state=state,district=dist,market=mkt)
    if m.empty: return f"I have no {crop} records for that place.",None
    top=latest(m).sort_values("modal_price",ascending=False)
    b=top.iloc[0]
    text=f"Highest latest {crop} modal price: ₹{b.modal_price:,.0f} (listed price, unit unconfirmed) at {b.market}, {b.state}, {b.variety}, reported {b.arrival_date}. {len(top)} matching records."
    mv=moves(m)
    if re.search("predict|forecast|after|next|could|trend|change|movement|histor|increase|decrease",t):
        text+=" "+(summary(mv) if mv is not None else "No market has this crop on both dates, so I can't compare.")
    if re.search("predict|forecast|after|next|could",t):
        h=re.search(r"(\d+)\s*day",t); h=int(h[1]) if h else 7
        if h not in (3,7,30,60): text+=" I can forecast 3, 7, 30 or 60 days."
        elif not mkt: text+=" Name a market to request a forecast."
        else:
            r=train_and_forecast(m[(m.variety==b.variety)&(m.grade==b.grade)&(m.state==b.state)&(m.district==b.district)],h)
            text+=f" Estimate for {r['target_date']}: ₹{r['forecast']:,.0f}." if r["supported"] else " No forecast: "+r["reason"]
    return text,top[["state","district","market","variety","min_price","max_price","modal_price","arrival_date"]]
