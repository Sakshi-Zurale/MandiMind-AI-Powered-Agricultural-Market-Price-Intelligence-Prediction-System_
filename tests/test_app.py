from services import core
CSV="data/imports/mandi_prices.csv"
def test_all(tmp_path,monkeypatch):
    monkeypatch.setenv("MANDI_DB",str(tmp_path/"t.db")); c=core.db()
    r=core.import_csv(c,CSV); again=core.import_csv(c,CSV); assert again["ins"]==0
    d=core.prices(c); assert len(d)==r["ins"] and d.state.nunique()==28
    a=("Asha","9876543210","","S","D","password1","password1")
    assert core.register(c,*a) is None and core.register(c,*a)
    assert core.login(c,"9876543210","password1") and not core.login(c,"9876543210","bad")
    assert core.value(1000,500)==5000
    assert "No forecast" in core.ask(c,f"predict {d.commodity[0]} {d.market[0]} 7 days")[0] and core.ask(c,"hello")[1] is None
    from streamlit.testing.v1 import AppTest
    at=AppTest.from_file("../streamlit_app.py",default_timeout=60).run(); assert not at.exception
    at.session_state["user"]=dict(name="A",state="",district=""); at.run(); assert not at.exception
    for fn in ("price","trends","assistant"):
        s=f"import runpy,streamlit as st\nst.session_state.user=dict(name='A')\ng=runpy.run_path('streamlit_app.py')\ng['{fn}']()"
        t=AppTest.from_string(s,default_timeout=90).run(); assert not t.exception,(fn,t.exception)
def test_two_dates(tmp_path,monkeypatch):
    monkeypatch.setenv("MANDI_DB",str(tmp_path/"t.db")); c=core.db()
    core.import_csv(c,"data/imports/mandi_prices_2026-12-03.csv"); core.import_csv(c,CSV)
    for q in ("predict kanda price after 7 days in Tamil Nadu","tomato price change in Tamil Nadu"):
        text=core.ask(c,q)[0]; print(text); assert "like-for-like" in text
