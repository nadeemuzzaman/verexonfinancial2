import pandas as pd
import streamlit as st


# Set the page title shown in the browser tab.
st.set_page_config(page_title="Simple Financial Dashboard", layout="wide")

# App title and short description.
st.title("Simple Financial Dashboard")
st.write("Upload an Excel file with `Date`, `Revenue`, and `Cost` columns.")

# File uploader widget: accepts .xlsx and .xls files.
uploaded_file = st.file_uploader("Upload your Excel file", type=["xlsx", "xls"])

if uploaded_file is not None:
    # Read the uploaded Excel file into a pandas DataFrame.
    df = pd.read_excel(uploaded_file)

    # Remove leading/trailing spaces from column names (helps avoid column mismatch).
    df.columns = df.columns.str.strip()

    # Check that required columns are present.
    required_columns = {"Date", "Revenue", "Cost"}
    if not required_columns.issubset(df.columns):
        st.error(
            "The Excel file must contain these columns: Date, Revenue, Cost."
        )
    else:
        # Convert Revenue and Cost to numeric values.
        # If a value cannot be converted, it becomes NaN (missing value).
        df["Revenue"] = pd.to_numeric(df["Revenue"], errors="coerce")
        df["Cost"] = pd.to_numeric(df["Cost"], errors="coerce")

        # Remove rows where Revenue or Cost is missing after conversion.
        df = df.dropna(subset=["Revenue", "Cost"])

        # Calculate financial metrics.
        total_revenue = df["Revenue"].sum()
        total_cost = df["Cost"].sum()
        profit = total_revenue - total_cost

        # Avoid division by zero when revenue is 0.
        if total_revenue != 0:
            profit_margin = (profit / total_revenue) * 100
        else:
            profit_margin = 0.0

        # Display metrics in a clean row.
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Revenue", f"${total_revenue:,.2f}")
        col2.metric("Total Cost", f"${total_cost:,.2f}")
        col3.metric("Profit", f"${profit:,.2f}")
        col4.metric("Profit Margin", f"{profit_margin:.2f}%")

        st.subheader("Uploaded Data")
        st.dataframe(df, use_container_width=True)
else:
    st.info("Please upload an Excel file to begin.")
