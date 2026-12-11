import base64, html
import streamlit as st

def _field():
    sun="".join(f'<path d="M960 105L{960+x} {105+y}" stroke="#FFD166" stroke-width="5" stroke-linecap="round" transform="translate({x*-.6} {y*-.6})"/>' for x,y in ((-150,0),(-130,-75),(-75,-125),(0,-145),(75,-125),(130,-75),(150,0)))
    wheat="".join(f'<g transform="translate({x} {y})" stroke="#FFD166" stroke-width="3" fill="#FFD166"><path d="M0 60V8"/>'+"".join(f'<ellipse cx="{s*7}" cy="{h}" rx="4" ry="10" transform="rotate({s*35} {s*7} {h})"/>' for h in (12,26,40) for s in (-1,1))+'</g>' for x,y in ((850,150),(890,163),(1100,145),(1140,160),(1175,148)))
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 230" preserveAspectRatio="xMaxYMid slice"><defs><linearGradient id="s" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#3D1654"/><stop offset=".55" stop-color="#A82E63"/><stop offset="1" stop-color="#F28C28"/></linearGradient></defs><rect width="1200" height="230" fill="url(#s)"/>{sun}<circle cx="960" cy="105" r="55" fill="#FFD166"/><path d="M0 170Q250 120 520 160T1200 130V230H0Z" fill="#2F7D4A"/><path d="M0 200Q350 160 700 195T1200 185V230H0Z" fill="#1E5B38"/><path d="M500 230Q800 170 1200 205M650 230Q900 190 1200 220" stroke="#7BC47F" stroke-width="4" fill="none"/>{wheat}</svg>'''
    return "data:image/svg+xml;base64,"+base64.b64encode(svg.encode()).decode()

def apply():
    st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;700;800&display=swap');
h1,h2,h3,label p,button p{font-family:'Baloo 2',sans-serif!important}
h2,h3{color:#5B1F6E!important}
.stApp{background-color:#FFF7E8;background-image:radial-gradient(#F2C57C55 1.5px,transparent 1.5px);background-size:26px 26px}
header[data-testid=stHeader]{background:transparent}
[data-testid=stSidebar]{background:linear-gradient(180deg,#3D1654,#7A2462 60%,#B4532A)}
[data-testid=stSidebar] *{color:#FFF3D6!important}
.hero{border-radius:28px 28px 28px 6px;padding:34px 36px 66px;background-size:cover;background-position:right;border:4px solid #FFD166;box-shadow:0 12px 30px #5B1F6E40;margin-bottom:22px}
.hero h1{color:#fff!important;font-size:2.4rem;margin:0;padding:0;text-shadow:0 2px 10px #0008}
.hero p{color:#FFF3D6;font-size:1.1rem;margin:4px 0 0;max-width:60%;text-shadow:0 1px 6px #000a}
[data-testid=stMetric]{border-radius:20px;padding:16px;background:#fff;border:2px solid #F28C28;box-shadow:6px 6px 0 #F28C2833}
[data-testid=stColumn]:nth-child(even) [data-testid=stMetric]{border-color:#2F7D4A;box-shadow:6px 6px 0 #2F7D4A33}
[data-testid=stMetricValue]{color:#5B1F6E;font-size:1.6rem}
.stButton button{border-radius:30px;border:0;padding:8px 28px;background:linear-gradient(90deg,#A82E63,#F28C28);color:#fff;box-shadow:0 4px 12px #A82E6350}
[data-testid=stPageLink]{background:#fff;border-radius:18px;border-left:8px solid #F28C28;padding:10px;box-shadow:0 4px 14px #5B1F6E1f}
[data-testid=stDataFrame],[data-testid=stPlotlyChart],[data-testid=stChatMessage]{background:#fff;border-radius:18px;padding:8px;box-shadow:0 4px 16px #5B1F6E1a}
@media(max-width:640px){.hero p{max-width:100%}.hero h1{font-size:1.8rem}}
</style>""",unsafe_allow_html=True)
    st.markdown(f"<style>.hero{{background-image:url('{_field()}')}}</style>",unsafe_allow_html=True)

def banner(title,sub):
    st.markdown(f'<div class="hero"><h1>{html.escape(title)}</h1><p>{html.escape(sub)}</p></div>',unsafe_allow_html=True)
