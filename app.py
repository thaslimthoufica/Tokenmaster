import streamlit as st
from tokenmaster.roi import (load_requests, load_revenue,
                             roi_by_feature, daily_trend, detect_spikes)

st.set_page_config(page_title="TokenMaster", page_icon="🪙", layout="wide")
st.title(" THE TOKENMASTER")
st.caption("Is your AI paying for itself? (synthetic demo data)")


@st.cache_data
def load():
    return load_requests(), load_revenue()


req, rev = load()

features = sorted(req["feature"].unique())
chosen = st.sidebar.multiselect("Features", features, default=features)
if not chosen:
    st.info("Pick at least one feature in the sidebar.")
    st.stop()
req = req[req["feature"].isin(chosen)]
rev = rev[rev["feature"].isin(chosen)]

table = roi_by_feature(req, rev)
cost = table["cost"].sum()
revenue = table["revenue"].sum()
net = revenue - cost

c1, c2, c3, c4 = st.columns(4)
c1.metric("AI spend", f"${cost:,.0f}")
c2.metric("Revenue", f"${revenue:,.0f}")
c3.metric("Net", f"${net:,.0f}")
c4.metric("ROI", f"{net / cost:.0%}")

if net >= 0:
    st.success(f"AI is paying off: ${net:,.0f} net.")
else:
    st.error(f"AI is costing more than it earns: ${-net:,.0f} net loss.")

#To Display Charts
trend = daily_trend(req, rev)
st.subheader("Cost vs revenue (daily)")
st.line_chart(trend)

left, right = st.columns(2)
with left:
    st.subheader("ROI by feature")
    st.bar_chart(table["roi"])
    st.dataframe(table.round(2))
with right:
    st.subheader("Spend by model")
    st.bar_chart(req.groupby("model")["cost_usd"].sum())

#Performance and Alerts
left, right = st.columns(2)
with left:
    st.subheader("Latency (ms)")
    lat = req.groupby("feature")["latency_ms"].quantile([0.5, 0.95]).unstack()
    lat.columns = ["p50", "p95"]
    st.dataframe(lat.round(0))
    st.caption(f"Error rate: {(req['status'] != 'ok').mean():.1%}")
with right:
    st.subheader("Spend spike alerts")
    spikes = detect_spikes(trend["cost"])
    if spikes.empty:
        st.write("No unusual spend spikes.")
    else:
        st.dataframe(spikes.round(2))