import streamlit as st
import duckdb
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="London Short-Term Rental Dashboard",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Dashboard Header
st.title("🏠 London Airbnb Market Dashboard")
st.markdown("Interactive tool to explore Airbnb listings, ratings, and pricing trends across London.")

# Load data with caching
@st.cache_data
def load_data():
    db_path = "data/processed/airbnb_london.db"
    if not os.path.exists(db_path):
        st.error(f"Database not found at {db_path}. Please run notebooks/03_data_engineering.ipynb first.")
        st.stop()
        
    con = duckdb.connect(db_path)
    # Query enriched listings master table
    df = con.execute("""
        SELECT 
            listing_id, name, neighbourhood_cleansed, latitude, longitude,
            room_type, property_type, price, accommodates, bedrooms, beds,
            review_scores_rating, host_is_superhost, occupancy_rate_365,
            estimated_revenue_365, host_total_listings_count
        FROM enriched_listings
    """).fetch_df()
    con.close()
    
    # Fill missing values for dashboard displays
    df['price'] = df['price'].fillna(0)
    df['review_scores_rating'] = df['review_scores_rating'].fillna(0.0)
    df['occupancy_rate_365'] = df['occupancy_rate_365'].fillna(0.0)
    df['estimated_revenue_365'] = df['estimated_revenue_365'].fillna(0.0)
    
    return df

import os
df_raw = load_data()

# --- Sidebar Filters ---
st.sidebar.header("Filter Market Data")

# 1. Price filter (capping slider at $1000 for display resolution, actual data can go higher)
max_price_slider = int(min(1000, df_raw['price'].max()))
price_range = st.sidebar.slider(
    "Nightly Price Range ($)", 
    min_value=0, 
    max_value=max_price_slider, 
    value=(0, max_price_slider)
)

# 2. Room Type Selection
room_types = df_raw['room_type'].dropna().unique()
selected_room_types = st.sidebar.multiselect(
    "Select Room Types", 
    options=room_types, 
    default=room_types
)

# 3. Superhost selection
superhost_filter = st.sidebar.radio(
    "Superhost Status", 
    options=["All", "Superhost Only", "Regular Host Only"]
)

# 4. Neighbourhood Selection
neighbourhoods = sorted(df_raw['neighbourhood_cleansed'].dropna().unique())
selected_nb = st.sidebar.multiselect(
    "Select Neighbourhoods", 
    options=neighbourhoods,
    default=[] # Default empty means all
)

# Apply filters
df_filtered = df_raw.copy()

# Apply price filter
df_filtered = df_filtered[
    (df_filtered['price'] >= price_range[0]) & 
    (df_filtered['price'] <= price_range[1])
]

# Apply room types filter
if selected_room_types:
    df_filtered = df_filtered[df_filtered['room_type'].isin(selected_room_types)]

# Apply superhost filter
if superhost_filter == "Superhost Only":
    df_filtered = df_filtered[df_filtered['host_is_superhost'] == 't']
elif superhost_filter == "Regular Host Only":
    df_filtered = df_filtered[df_filtered['host_is_superhost'] == 'f']

# Apply neighbourhood filter
if selected_nb:
    df_filtered = df_filtered[df_filtered['neighbourhood_cleansed'].isin(selected_nb)]

# --- KPIs ---
st.markdown("### Market Indicators")
col1, col2, col3, col4 = st.columns(4)

total_properties = len(df_filtered)
avg_nightly_price = df_filtered['price'].mean() if total_properties > 0 else 0
avg_rating = df_filtered[df_filtered['review_scores_rating'] > 0]['review_scores_rating'].mean() if total_properties > 0 else 0
avg_occupancy = df_filtered['occupancy_rate_365'].mean() if total_properties > 0 else 0

col1.metric("Total Properties", f"{total_properties:,}")
col2.metric("Avg Nightly Price", f"${avg_nightly_price:.2f}")
col3.metric("Avg Rating (Out of 5)", f"{avg_rating:.2f} ⭐")
col4.metric("Avg Occupancy Rate", f"{avg_occupancy:.2f}%")

st.markdown("---")

# --- Layout Columns ---
left_col, right_col = st.columns(2)

with left_col:
    st.subheader("Price Distribution & Frequency")
    if total_properties > 0:
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.histplot(df_filtered['price'], bins=30, kde=True, color='skyblue', ax=ax)
        ax.set_title("Distribution of Nightly Prices ($)")
        ax.set_xlabel("Price ($)")
        ax.set_ylabel("Count")
        st.pyplot(fig)
    else:
        st.warning("No listings match filter parameters.")

    st.subheader("Occupancy Rate vs Price")
    if total_properties > 0:
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.scatterplot(
            data=df_filtered.sample(min(2000, total_properties)), 
            x='price', 
            y='occupancy_rate_365', 
            alpha=0.6, 
            color='coral',
            ax=ax
        )
        ax.set_title("Occupancy % vs Price ($) - Sampled")
        ax.set_xlabel("Price ($)")
        ax.set_ylabel("Occupancy Rate %")
        st.pyplot(fig)
    else:
        st.warning("No listings match filter parameters.")

with right_col:
    st.subheader("Geospatial Map of Properties")
    if total_properties > 0:
        # Streamlit st.map expects columns latitude and longitude
        map_df = df_filtered[['latitude', 'longitude']].dropna()
        # Cap mapping sample size to prevent map stuttering
        st.map(map_df.sample(min(5000, len(map_df))))
        st.caption("Showing a random sample of up to 5,000 properties matching the selected filters.")
    else:
        st.warning("No coordinates to map.")
        
    st.subheader("Room Type Market Share")
    if total_properties > 0:
        rt_share = df_filtered['room_type'].value_counts()
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.pie(rt_share, labels=rt_share.index, autopct='%1.1f%%', startangle=90, colors=sns.color_palette('pastel'))
        ax.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
        st.pyplot(fig)
    else:
        st.warning("No listings match filter parameters.")

st.markdown("---")
st.markdown("**Note:** Prices shown are nightly base rates. Map coordinates are sampled up to 5,000 properties to keep page loading fast.")
