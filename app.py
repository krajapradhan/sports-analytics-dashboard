import streamlit as st
import pandas as pd
import os

# Page title
st.set_page_config(page_title="Sports Analytics Dashboard", layout="centered")

st.title("🏏 Sports Analytics & Performance Dashboard")

# Get base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

data_file = os.path.join(BASE_DIR, "data", "clean_matches.csv")

# Load data
df = pd.read_csv(data_file)

# Show raw data
st.subheader("Match Data")
st.dataframe(df)

# Total runs per player
player_runs = df.groupby("player_id")["runs"].sum().reset_index()

st.subheader("Top Players by Total Runs")
st.bar_chart(player_runs.set_index("player_id"))

# Filter
st.subheader("Filter by Player ID")
player_id = st.selectbox("Select Player", df["player_id"].unique())

filtered = df[df["player_id"] == player_id]

st.write("Selected Player Performance:")
st.dataframe(filtered)

st.success("Dashboard Loaded Successfully")