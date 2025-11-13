import streamlit as st
import pandas as pd

@st.cache_data
def load_paramos_data():
    df = pd.read_csv("data/paramos_completo.csv")
    return df

def get_frailejon_regions():
    df = load_paramos_data()
    return df.to_dict(orient="records")

def get_regional_multipliers():
    df = load_paramos_data()
    total_area = df["area"].sum()
    multipliers = {
        row["name"]: row["area"] / total_area
        for _, row in df.iterrows()
    }
    multipliers["Todos los páramos"] = 1.0
    return multipliers
