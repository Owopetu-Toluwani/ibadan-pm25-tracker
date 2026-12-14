
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(
    page_title="Ibadan PM2.5 Tracker",
    page_icon="🌍",
    layout="wide"
)

# Dashboard title
st.title("🌍 Ibadan PM2.5 Air Quality Tracker")

st.caption(
    "Exploratory analysis of PM2.5 monitoring data "
    "from September to November 2026."
)

# Load data
file_name = "Ibadan_PM25_Analysis.xlsx"

site_df = pd.read_excel(
    file_name,
    sheet_name="Site Summary"
)

monthly_df = pd.read_excel(
    file_name,
    sheet_name="Monthly Chart Data"
)

daily_df = pd.read_excel(
    file_name,
    sheet_name="Daily Summary"
)

# Prepare daily dates
daily_df["Date"] = pd.to_datetime(daily_df["Date"])

# Overview
st.header("Overview")

highest_site = site_df.loc[
    site_df["Mean PM2.5 (µg/m³)"].idxmax()
]

lowest_site = site_df.loc[
    site_df["Mean PM2.5 (µg/m³)"].idxmin()
]

col1, col2, col3, col4 = st.columns(4)

col1.markdown(f"### {len(site_df)}")
col1.caption("Monitoring Locations")

col2.markdown("### Sep – Nov 2026")
col2.caption("Study Period")

col3.markdown(
    f"### {highest_site['Mean PM2.5 (µg/m³)']:.2f}"
)
col3.caption(f"Highest Site Mean: {highest_site['Location']}")

col4.markdown(
    f"### {lowest_site['Mean PM2.5 (µg/m³)']:.2f}"
)
col4.caption(f"Lowest Site Mean: {lowest_site['Location']}")

# Location comparison
st.header("Location Comparison")

fig, ax = plt.subplots(figsize=(9, 5))

ax.bar(
    site_df["Location"],
    site_df["Mean PM2.5 (µg/m³)"]
)

ax.set_xlabel("Monitoring Location")
ax.set_ylabel("Mean PM2.5 (µg/m³)")
ax.set_title("Average PM2.5 Concentration by Location")

plt.xticks(rotation=15)
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)

# Monthly trends
st.header("Monthly Trends")

fig, ax = plt.subplots(figsize=(10, 5))

locations = [
    "Algon",
    "Felele",
    "Mapo",
    "People's Grammar"
]

for location in locations:
    ax.plot(
        monthly_df["Month"],
        monthly_df[location],
        marker="o",
        label=location
    )

ax.set_xlabel("Month")
ax.set_ylabel("Mean PM2.5 (µg/m³)")
ax.set_title("Monthly Mean PM2.5 Concentrations")
ax.legend()
ax.grid(True)

plt.tight_layout()

st.pyplot(fig)
plt.close(fig)

# Daily trends
st.header("Daily Trends")

selected_location = st.selectbox(
    "Select Monitoring Location",
    daily_df["Location"].unique()
)

location_data = daily_df[
    daily_df["Location"] == selected_location
]

fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(
    location_data["Date"],
    location_data["Mean PM2.5 (µg/m³)"],
    marker=".",
    linewidth=1
)

ax.set_xlabel("Date")
ax.set_ylabel("Mean PM2.5 (µg/m³)")
ax.set_title(f"Daily Mean PM2.5 - {selected_location}")

plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)

# Data source and limitation
st.divider()

st.caption(
    "Data source: OpenAQ. "
    "This dashboard presents historical monitoring data and "
    "does not constitute an official air-quality alert or "
    "personal exposure assessment."
)
