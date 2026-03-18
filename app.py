import streamlit as st
import pandas as pd
from main import load_data, check_missing, detect_outliers#, highlight_outliers

st.set_page_config(page_title="Data Quality Dashboard", layout="wide")

st.title("Data Quality Monitoring Dashboard")

st.markdown("Upload a dataset to analyze data quality, detect anomalies, and visualize trends.")



#Select a file for data analysis
# File uploader
file = st.file_uploader("Upload your CSV file", type=["csv"])

if file:
    df = load_data(file)

    # Layout: 2 columns
    col1, col2 = st.columns(2)

    #Creates a table comtaining the raw data
    with col1:
        st.subheader("Raw Data")
        st.dataframe(df.round(0))

    #Creates a table that will show if any cells in the csv file are missing data
    with col2:
        st.subheader("Missing Values")
        st.write(check_missing(df))

    # Outliers section
    numeric_cols = df.select_dtypes(include=['number']).columns
    #create a dropdown box allowing user to select whis colum of raw data they want to check for anomalies
    column = st.selectbox("Select column for anomaly detection", numeric_cols)
    def compute_z_score(df, column):
            df = df.copy()
            df[column] = pd.to_numeric(df[column], errors='coerce')
            df = df.dropna(subset=[column])
            df["z_score"] = (df[column] - df[column].mean()) / df[column].std()
            return df

    outliers = compute_z_score(df, column) 
    
    def highlight_outliers(df, column):
        return df.style.format({column: "{:.0f}"}).applymap(
            lambda x: 'background-color: red' if abs(x - df[column].mean())/df[column].std() > 2 else '',
            subset=[column]
        )
    #Create a table to display the anomolies based on the data column selected above
    display_df = outliers.drop(columns=["z_score"])
    st.subheader(f"Outliers in {column}")
    st.write(highlight_outliers(display_df, column))
    

    # Basic chart
    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"])
        df = df.set_index("timestamp")
        
        for col in numeric_cols:
            st.subheader(f"{col.replace('_', ' ').title()} Trend")
            st.line_chart(df[col])

        
    outliers_to_export = outliers[outliers['z_score'].abs() > 2]  # or IQR method
    csv = outliers_to_export.to_csv(index=False).encode('utf-8')

    st.download_button(
        "Download Outlier Report",
        data=csv,
        file_name="outliers_only.csv",
        mime="text/csv"
    )
    
    
        