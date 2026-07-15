import streamlit as st
import time
import random
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="Real-Time Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Real-Time Live Analytics Dashboard")
st.write("This dashboard simulates live-updating streaming data metrics every second.")

# Creating placeholders for real-time updates
metric_placeholder = st.empty()
chart_placeholder = st.empty()

# Initialize data history for the chart
if 'data_history' not in st.session_state:
    st.session_state.data_history = []

# Live Simulation Loop
while True:
    # 1. Simulate real-time metrics data
    live_sales = random.randint(100, 500)
    live_traffic = random.randint(1000, 5000)
    conversion_rate = round(random.uniform(1.5, 5.0), 2)
    
    # Store history for the chart (max 20 points)
    st.session_state.data_history.append(live_sales)
    if len(st.session_state.data_history) > 20:
        st.session_state.data_history.pop(0)
        
    # 2. Update Metrics Cards
    with metric_placeholder.container():
        col1, col2, col3 = st.columns(3)
        col1.metric(label="Live Sales 💰", value=f"${live_sales}")
        col2.metric(label="Active Users 👥", value=live_traffic, delta=random.randint(-50, 50))
        col3.metric(label="Conversion Rate 📈", value=f"{conversion_rate}%")
        
    # 3. Update Real-Time Line Chart
    with chart_placeholder.container():
        st.subheader("Live Performance Flow")
        chart_data = pd.DataFrame({"Sales Trend": st.session_state.data_history})
        st.line_chart(chart_data)
        
    # Pause for 1 second before refreshing the loop
    time.sleep(1)