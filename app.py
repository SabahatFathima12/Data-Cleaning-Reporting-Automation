import streamlit as st
import pandas as pd
import plotly.express as px

# Page Configuration

st.set_page_config(
    page_title="Data Cleaning & Reporting Automation",
    layout="wide"
)

st.title("🧹 Data Cleaning & Reporting Automation")

# Upload File

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file:

    # Load Data
    
    df = pd.read_csv(uploaded_file)

    st.subheader("📋 Raw Dataset")

    st.dataframe(df)

    # Dataset Information
    
    rows_before = len(df)

    missing_before = df.isnull().sum().sum()

    duplicate_before = df.duplicated().sum()

    # Data Cleaning

    # Remove duplicates
    df = df.drop_duplicates()

    # Fill numeric missing values
    numeric_cols = df.select_dtypes(
        include=["number"]
    ).columns

    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].mean())

    # Fill categorical missing values
    categorical_cols = df.select_dtypes(
        include=["object"]
    ).columns

    for col in categorical_cols:
        df[col] = df[col].fillna("Unknown")

    rows_after = len(df)

    missing_after = df.isnull().sum().sum()

    duplicate_after = df.duplicated().sum()

    # KPIs
    
    st.subheader("📊 Cleaning Summary")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Rows Before", rows_before)

    c2.metric("Rows After", rows_after)

    c3.metric(
        "Missing Values Removed",
        missing_before - missing_after
    )

    c4.metric(
        "Duplicates Removed",
        duplicate_before - duplicate_after
    )

    # Cleaned Dataset

    st.subheader("✅ Cleaned Dataset")

    st.dataframe(df)

    # Department Analysis

    if "Department" in df.columns:

        st.subheader("🏢 Department Distribution")

        dept_count = (
            df["Department"]
            .value_counts()
            .reset_index()
        )

        dept_count.columns = [
            "Department",
            "Count"
        ]

        fig1 = px.bar(
            dept_count,
            x="Department",
            y="Count",
            color="Department",
            title="Employees by Department"
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )

    # Salary Analysis

    if "Salary" in df.columns:

        st.subheader("💰 Salary Distribution")

        fig2 = px.histogram(
            df,
            x="Salary",
            nbins=10,
            title="Salary Distribution"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    # Download Cleaned File

    csv = df.to_csv(index=False)

    st.download_button(
        label="📥 Download Cleaned Dataset",
        data=csv,
        file_name="cleaned_data.csv",
        mime="text/csv"
    )

    # Insights
    
    st.subheader("📌 Automated Insights")

    st.write(
        f"• Original dataset contained {missing_before} missing values."
    )

    st.write(
        f"• Removed {duplicate_before} duplicate records."
    )

    st.write(
        f"• Final dataset contains {rows_after} clean records."
    )

else:
    st.info(
        "Upload a CSV file to start data cleaning."
    )