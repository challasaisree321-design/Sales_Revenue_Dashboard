import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Data Cleaning & Reporting",
    page_icon="🧹",
    layout="wide"
)

st.title("🧹 Data Cleaning & Reporting Automation")

st.markdown("Upload a dataset to clean data and generate reports automatically.")

# File Upload
uploaded_file = st.file_uploader(
    "Upload CSV or Excel File",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    # Read file
    try:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        st.success("File uploaded successfully ✅")

    except Exception as e:
        st.error(f"Error reading file: {e}")
        st.stop()

    # Original Data
    st.subheader("📄 Original Dataset")
    st.dataframe(df)

    # Dataset Info
    st.subheader("📊 Dataset Information")

    col1, col2, col3 = st.columns(3)

    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Duplicate Rows", df.duplicated().sum())

    # Missing Values
    st.subheader("❌ Missing Values")

    missing_values = df.isnull().sum()

    st.dataframe(missing_values)

    # Clean Data
    cleaned_df = df.copy()

    # Remove duplicates
    cleaned_df = cleaned_df.drop_duplicates()

    # Fill missing numeric values
    numeric_cols = cleaned_df.select_dtypes(include='number').columns

    for col in numeric_cols:
        cleaned_df[col] = cleaned_df[col].fillna(
            cleaned_df[col].mean()
        )

    # Fill missing categorical values
    categorical_cols = cleaned_df.select_dtypes(include='object').columns

    for col in categorical_cols:
        cleaned_df[col] = cleaned_df[col].fillna("Unknown")

    # Cleaned Dataset
    st.subheader("✅ Cleaned Dataset")
    st.dataframe(cleaned_df)

    # Summary Statistics
    st.subheader("📈 Summary Statistics")
    st.dataframe(cleaned_df.describe())

    # Charts
    st.subheader("📊 Visualization")

    if len(numeric_cols) > 0:

        selected_col = st.selectbox(
            "Select Numeric Column",
            numeric_cols
        )

        fig_hist = px.histogram(
            cleaned_df,
            x=selected_col,
            title=f"{selected_col} Distribution"
        )

        st.plotly_chart(fig_hist, use_container_width=True)

    # Download cleaned data
    csv = cleaned_df.to_csv(index=False).encode('utf-8')

    st.download_button(
        label="⬇ Download Cleaned Dataset",
        data=csv,
        file_name="cleaned_data.csv",
        mime="text/csv"
    )

else:
    st.info("Please upload a dataset.")