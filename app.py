import streamlit as st
import pandas as pd

st.set_page_config(page_title="RetailSense Dashboard", layout="wide")

# --- Header ---
st.title("RetailSense: Retail Revenue & Pricing Insights")
st.info(
    "RetailSense analyzes historical store sales to show what drives customer demand and forecasts next month's revenue."
)
st.divider()

# --- Load & Clean Data ---
@st.cache_data
def load_data():
    df = pd.read_csv("Retailsense_Staging2.csv", low_memory=False)

    #Convert Quantity and Price to numbers 
    df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
    df['Price'] = pd.to_numeric(df['Price'], errors='coerce')
    
    # Calculate Revenue per row
    df['Revenue'] = df['Quantity'] * df['Price']
    return df

try:
    df = load_data()

    # --- Top KPI Cards---
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Transactions", f"{len(df):,}")
    col2.metric("Total Revenue", f"R {df['Revenue'].sum():,.2f}")
    col3.metric("Total Units Sold", f"{int(df['Quantity'].sum()):,}")

except Exception as e:
    st.error(f"Could not load 'Retailsense_Staging2.csv': {e}")

st.divider()

# --- Tabs for Charts & Models ---
tab1, tab2, tab3 = st.tabs(["Revenue Trend", 
 "Customer Segmentation",
"Pricing Simulator"]
)

with tab1:
    st.subheader("Monthly Revenue")
    try:
        st.image("RetailSense Monthly Revenue.png", use_container_width=True)
    except FileNotFoundError:
        st.info("Save 'RetailSense Monthly Revenue.png' in this folder to display it here.")

with tab2:
    st.subheader("Customer Segmentation")
    c1, c2 = st.columns(2)
    with c1:
        try:
            st.image("Elbow method.png", caption="Elbow Method", use_container_width=True)
        except FileNotFoundError:
            st.info("Save 'Elbow method.png' in this folder to display it here.")
    with c2:
        try:
            st.image("Result plot.png", caption="Customer Clusters", use_container_width=True)
        except FileNotFoundError:
            st.info("Save 'Result plot.png' in this folder to display it here.")

with tab3:
    st.subheader("Pricing Optimization Simulator")
    price_input = st.slider("Test Unit Price (R)", min_value=5.0, max_value=500.0, value=50.0, step=5.0)
    st.write(f"Selected Test Price: *R {price_input:.2f}*")

# --- Data Preview ---
with st.expander("Preview Dataset (First 50 Rows)"):
    if 'df' in locals():
        st.dataframe(df.head(50))

