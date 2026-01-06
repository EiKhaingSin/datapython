import streamlit as st
import pandas as pd
import plotly.express as px


st.set_page_config(page_title="Dark Analytics Dashboard", layout="wide")


st.markdown("""
    <style>
    .stApp {
        background-color: #0e1117;
        color: #ffffff;
    }
    

    [data-testid="stSidebar"] {
        background-color: #161b22;
        border-right: 1px solid #30363d;
    }


    div[data-testid="stMetric"] {
        background-color: #1f2937 !important;
        border: 1px solid #374151 !important;
        padding: 20px !important;
        border-radius: 12px !important;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3) !important;
    }

 
    div[data-testid="stMetricValue"] > div {
        color: #38bdf8 !important;
    }

   
    h1, h2, h3, p, label {
        color: #f0f6fc !important;
    }

    .stButton>button {
        background-color: #238636;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)


st.sidebar.title("🎮 Dashboard Controls")
uploaded_file = st.sidebar.file_uploader("Upload your game CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    

    df['RevenueUSD'] = pd.to_numeric(df['RevenueUSD'], errors='coerce')
    

    st.sidebar.markdown("---")
    genre_filter = st.sidebar.multiselect("Filter by Genre:", options=df["Genre"].unique(), default=df["Genre"].unique())
    platform_filter = st.sidebar.multiselect("Filter by Platform:", options=df["Platform"].unique(), default=df["Platform"].unique())

 
    filtered_df = df[(df["Genre"].isin(genre_filter)) & (df["Platform"].isin(platform_filter))]

   
    st.title(" Gaming Enterprise Insights (Dark Mode)")
    st.markdown(f"Displaying data for **{len(filtered_df)}** games")

   
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Total Revenue", f"${filtered_df['RevenueUSD'].sum():,.0f}")
    with c2:
        st.metric("Units Sold", f"{filtered_df['UnitsSold'].sum():,.0f}")
    with c3:
        st.metric("Avg Price", f"${filtered_df['PriceUSD'].mean():.2f}")
    with c4:
        st.metric("Active Genres", filtered_df['Genre'].nunique())

    st.markdown("---")

   
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Top 10 Games by Revenue")
        top_data = filtered_df.nlargest(10, 'RevenueUSD')
        fig1 = px.bar(top_data, x='RevenueUSD', y='GameName', orientation='h',
                      color='RevenueUSD', template="plotly_dark",
                      color_continuous_scale='Blues')
        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        st.subheader("Market Share by Genre")
        fig2 = px.pie(filtered_df, values='RevenueUSD', names='Genre', hole=0.4,
                      template="plotly_dark",
                      color_discrete_sequence=px.colors.qualitative.Pastel)
        st.plotly_chart(fig2, use_container_width=True)


    col3, col4 = st.columns(2)

    with col3:
        st.subheader("Revenue Trend over Years")
        trend = filtered_df.groupby('ReleaseYear')['RevenueUSD'].sum().reset_index()
        fig3 = px.area(trend, x='ReleaseYear', y='RevenueUSD', template="plotly_dark",
                       line_shape='spline', color_discrete_sequence=['#38bdf8'])
        st.plotly_chart(fig3, use_container_width=True)

    with col4:
        st.subheader("Price vs Sales Correlation")
        fig4 = px.scatter(filtered_df, x="PriceUSD", y="UnitsSold", size="RevenueUSD",
                          color="Genre", template="plotly_dark", hover_name="GameName")
        st.plotly_chart(fig4, use_container_width=True)

 
    with st.expander("View Filtered Data Table"):
        st.dataframe(filtered_df)

else:
    st.title("Welcome to Game Dashboard")
    st.warning("Please upload 'game.xlsx - Sheet1.csv' from the sidebar to view analysis.")
  