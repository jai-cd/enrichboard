import os
import pandas as pd
import requests
import streamlit as st

API = "https://api.crustdata.com/company/enrich"
TOKEN = os.environ.get("CRUSTDATA_API_KEY", "")

def enrich_batch(domains):
    r = requests.post(API, json={"domains": domains},
                      headers={"Authorization": f"Token {TOKEN}"})
    r.raise_for_status()
    return r.json()

st.title("EnrichBoard")
uploaded = st.file_uploader("Upload CSV with a 'domain' column", type="csv")
if uploaded:
    df = pd.read_csv(uploaded)
    if "domain" not in df.columns:
        st.error("CSV must have a 'domain' column")
    else:
        with st.spinner("Enriching..."):
            enriched = enrich_batch(df["domain"].tolist())
        out = pd.DataFrame(enriched)
        st.dataframe(out.sort_values("headcount", ascending=False))
        st.download_button("Download enriched CSV", out.to_csv(index=False), "enriched.csv")
