import os
import streamlit as st, plotly.express as px, plotly.graph_objects as go
from services import core, theme
from services.forecasting import train_and_forecast
ss=st.session_state
st.set_page_config("MandiMind",str(core.ROOT/"assets/logo.svg"),layout="wide")
theme.apply()
c=core.db(); logo=str(core.ROOT/"assets/logo.svg")
def opts(col,**f): return sorted(core.prices(c,**f)[col].unique())
def pick(label,col,optional=False,**f): return st.selectbox(label,(["All"] if optional else [])+opts(col,**f))
def clean(x): return None if x=="All" else x
def welcome():
    theme.banner("MandiMind","Know your crop's market value before you reach the mandi.")
    a,b=st.tabs(["Log in","Create account"])
    with a:
        who=st.text_input("Mobile number or email"); pw=st.text_input("Password",type="password",key="lp")
        if st.button("Log in",type="primary"):
            u=core.login(c,who,pw)
            if u: ss.user=u; st.rerun()
            else: st.error("Wrong login or password.")
    with b:
        name=st.text_input("Full name"); mob=st.text_input("Mobile number"); em=st.text_input("Email (optional)")
        s=pick("State","state"); d=pick("District","district",state=s)
        p=st.text_input("Password",type="password"); p2=st.text_input("Confirm password",type="password")
        if st.button("Create account"):
            err=core.register(c,name,mob,em,s,d,p,p2)
            if err: st.error(err)
            else: ss.user=dict(name=name,state=s,district=d); st.rerun()
def home():
    d=core.prices(c); theme.banner(f"🌾 Welcome, {ss.user['name']}","Your farm-to-market companion.")
    st.write("MandiMind shows reported mandi prices, how they move, and estimates when there is enough history.")
    for col,(k,v) in zip(st.columns(5),[("Latest date",d.arrival_date.max()),("Records",f"{len(d):,}"),("Crops",d.commodity.nunique()),("Markets",len(d[["state","district","market"]].drop_duplicates())),("States",d.state.nunique())]): col.metric(k,v)
    for p in PAGES[1:]: st.page_link(p)
def price():
    theme.banner("💰 Price Intelligence","Know your crop's market value.")
    s=pick("State","state"); crop=pick("Crop","commodity",state=s); dist=clean(pick("District (optional)","district",True,state=s,commodity=crop))
    kg=st.number_input("Quantity (kg)",1.0,value=500.0)
    d=core.latest(core.prices(c,state=s,commodity=crop,district=dist)).sort_values("modal_price",ascending=False)
    st.dataframe(d[["state","district","market","variety","grade","min_price","max_price","modal_price","arrival_date"]],hide_index=True)
    a,b=d.iloc[0],d.iloc[-1]
    st.success(f"Highest modal: {a.market} ₹{a.modal_price:,.0f}. Lowest: {b.market} ₹{b.modal_price:,.0f}. Varieties and dates may differ.")
    if st.checkbox("I have verified that these prices are per quintal (100 kg)"):
        i=st.selectbox("Market record",d.index,format_func=lambda i:f"{d.market[i]} / {d.variety[i]} / {d.grade[i]}")
        for col,(l,k) in zip(st.columns(3),[("Minimum","min_price"),("Modal","modal_price"),("Maximum","max_price")]): col.metric(f"Estimated {l.lower()} value",f"₹{core.value(d[k][i],kg):,.0f}")
        st.caption("Estimates, not guaranteed earnings.")
    else: st.info("The CSV does not state a price unit, so crop value is not calculated until you confirm it.")
def trends():
    theme.banner("📈 Market Trends","See which prices rose and which fell.")
    s=pick("State","state"); crop=pick("Crop","commodity",state=s); dist=clean(pick("District","district",True,state=s,commodity=crop))
    mkt=clean(pick("Market","market",True,state=s,commodity=crop,district=dist))
    d=core.prices(c,state=s,commodity=crop,district=dist,market=mkt)
    dates=sorted(d.arrival_date.unique())
    if len(dates)>1:
        a,b=st.select_slider("Date range",dates,(dates[0],dates[-1])); d=d[d.arrival_date.between(a,b)]
    else: st.warning("More daily mandi-price records are needed to show historical market trends.")
    new=core.latest(d); mv=core.moves(d)
    if mv is not None:
        st.subheader("Price change between the last two dates"); st.info(core.summary(mv))
        st.dataframe(mv.sort_values("change_%",ascending=False),hide_index=True)
    for col,(k,v) in zip(st.columns(4),[("Latest modal (average)",d[d.arrival_date==d.arrival_date.max()].modal_price.mean()),("Highest",d.modal_price.max()),("Lowest",d.modal_price.min()),("Average",d.modal_price.mean())]): col.metric(k,f"₹{v:,.0f}")
    st.plotly_chart(px.bar(new,x="market",y="modal_price",color="variety",barmode="group",title="Latest modal price by market"))
    g=d.groupby("arrival_date",as_index=False)[["min_price","modal_price","max_price"]].mean()
    st.plotly_chart(px.line(g,x="arrival_date",y=["min_price","modal_price","max_price"],markers=True,title="Reported prices (average of matching records)"))
    st.plotly_chart(px.line(d.groupby(["arrival_date","market"],as_index=False).modal_price.mean(),x="arrival_date",y="modal_price",color="market",markers=True,title="Modal price by market over time"))
def assistant():
    theme.banner("🤖 MandiMind AI","Ask about crop prices in your area.")
    q=st.chat_input("What is the latest onion price in Maharashtra?")
    log=ss.setdefault("chat",[])
    if q: log.append((q,*core.ask(c,q)))
    for question,text,table in log:
        st.chat_message("user").write(question)
        with st.chat_message("assistant"):
            st.write(text)
            if table is not None: st.dataframe(table,hide_index=True)
    st.divider(); st.subheader("Price forecast")
    s=pick("State","state"); crop=pick("Crop","commodity",state=s); dist=pick("District","district",state=s,commodity=crop)
    f=dict(state=s,commodity=crop,district=dist); f["market"]=pick("Market","market",**f); f["variety"]=pick("Variety","variety",**f); f["grade"]=pick("Grade","grade",**f)
    h=st.selectbox("Days ahead",[3,7,30,60]); d=core.prices(c,**f); last=d.iloc[-1]
    st.metric(f"Latest actual price ({last.arrival_date})",f"₹{last.modal_price:,.0f}")
    r=train_and_forecast(d,h)
    if not r["supported"]: st.warning(f"{r['reason']} Observations: {d.arrival_date.nunique()}."); return
    g=go.Figure([go.Scatter(x=d.arrival_date,y=d.modal_price,name="Actual"),go.Scatter(x=[r["base_date"],r["target_date"]],y=[d.set_index("arrival_date").modal_price[r["base_date"]],r["forecast"]],name="Estimate",line=dict(dash="dash"))])
    st.plotly_chart(g)
    st.write(f"Estimate for {r['target_date']}: ₹{r['forecast']:,.0f}. Model {r['model']}, {d.arrival_date.nunique()} observations, MAE {r['test_mae']:.0f}, RMSE {r['test_rmse']:.0f}. Not a guaranteed price.")
PAGES=[st.Page(home,title="Dashboard"),st.Page(price,title="Price Intelligence"),st.Page(trends,title="Market Trends"),st.Page(assistant,title="AI Assistant")]
if "user" not in ss: welcome()
else:
    st.logo(logo)
    if st.sidebar.button("Log out"): ss.clear(); st.rerun()
    st.navigation(PAGES).run()
