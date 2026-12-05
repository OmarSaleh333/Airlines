
import streamlit as st
import pandas as pd
import plotly.express as px


# Page configuration
st.set_page_config(
    page_title="Airline Operations Dashboard",
    page_icon="✈️",
    layout="wide"
)

with open("style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# Welcome Banner
st.markdown("""
    <div class="welcome-banner">
        <div class="welcome-content">
            <p class="welcome-tag">AIRLINE ANALYTICS</p>
            <h1>Airline Operations Dashboard ✈️</h1>
            <p>
                Explore airline landing operations, aircraft usage,
                and geographic distribution through interactive analytics.
            </p>
        </div>
    </div>
""", unsafe_allow_html=True)

df = pd.read_csv("data/cleaned_air.csv")

# Prepare chart data
airline = (
    df.groupby('Operating Airline')['Landing Count']
    .sum()
    .nlargest(10)
    .reset_index()
)

aircraft = (
    df.groupby('Aircraft Manufacturer')['Landing Count']
    .sum()
    .nlargest(10)
    .reset_index()
)

st.divider()

# KPI cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Landings", f"{df['Landing Count'].sum():,.0f}")

with col2:
    st.metric("Total Landed Weight", f"{df['Total Landed Weight'].sum():,.0f}")

with col3:
    st.metric("Operating Airlines", df['Operating Airline'].nunique())

with col4:
    st.metric("Aircraft Manufacturers", df['Aircraft Manufacturer'].nunique())

st.divider()

st.subheader("📊 Operational Overview")

col1, col2 = st.columns(2)

# 1 - The most common airlines
with col1:
    fig1 = px.bar(
        airline,
        y='Operating Airline',
        x='Landing Count',
        title='Top 10 Operating Airlines by Landing Count',
        color_discrete_sequence=["#3065B5"]
    )

    fig1.update_yaxes(autorange='reversed')

    fig1.update_layout(
        paper_bgcolor='#0B1F40',
        plot_bgcolor='#103368',
        font_color='white'
    )

    st.plotly_chart(fig1, use_container_width=True)


# 2 - Which aircraft manufacturer is most common
with col2:
    fig2 = px.bar(
        aircraft,
        y='Aircraft Manufacturer',
        x='Landing Count',
        title='Top 10 Aircraft Manufacturers by Landing Count',
        color_discrete_sequence=["#3065B5"]
    )

    fig2.update_yaxes(autorange='reversed')

    fig2.update_layout(
        paper_bgcolor='#0B1F40',
        plot_bgcolor='#103368',
        font_color='white'
    )

    st.plotly_chart(fig2, use_container_width=True)