import streamlit as st
import pandas as pd
import os
from datetime import date
import matplotlib.pyplot as plt

st.set_page_config(page_title="Truck Business", layout="centered")

st.title("🚛 Truck Business Dashboard")

FILE_NAME = "truck_data.xlsx"

# ---------- LOAD OR CREATE DATA ----------
if os.path.exists(FILE_NAME):
    df = pd.read_excel(FILE_NAME)
else:
    df = pd.DataFrame(columns=[
        "Date", "TruckNo", "From", "To",
        "Rate", "Diesel", "Toll",
        "Driver", "Repair", "NetIncome"
    ])
    df.to_excel(FILE_NAME, index=False)

# ---------- ADD NEW TRIP ----------
st.header("➕ Add New Trip")

with st.form("trip_form"):
    trip_date = st.date_input("Date", date.today())
    truck_no = st.text_input("Truck No")
    from_loc = st.text_input("Trip From")
    to_loc = st.text_input("Trip To")

    rate = st.number_input("Rate / Trip", min_value=0.0)
    diesel = st.number_input("Diesel Cost", min_value=0.0)
    toll = st.number_input("Toll Cost", min_value=0.0)
    driver = st.number_input("Driver Salary", min_value=0.0)
    repair = st.number_input("Repair / Misc", min_value=0.0)

    submitted = st.form_submit_button("Add Trip")

    if submitted:
        net = rate - (diesel + toll + driver + repair)
        new_row = {
            "Date": trip_date,
            "TruckNo": truck_no,
            "From": from_loc,
            "To": to_loc,
            "Rate": rate,
            "Diesel": diesel,
            "Toll": toll,
            "Driver": driver,
            "Repair": repair,
            "NetIncome": net
        }
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        df.to_excel(FILE_NAME, index=False)
        st.success("✅ Trip Added Successfully")

# ---------- MONTHLY SUMMARY ----------
st.header("📊 Monthly Summary")

if not df.empty:
    summary = {
        "Total Income": df["Rate"].sum(),
        "Diesel": df["Diesel"].sum(),
        "Driver Salary": df["Driver"].sum(),
        "Repair": df["Repair"].sum(),
        "Toll": df["Toll"].sum(),
        "Net Profit": df["NetIncome"].sum()
    }

    summary_df = pd.DataFrame(
        summary.items(),
        columns=["Category", "Amount"]
    )
    st.table(summary_df)
else:
    st.info("No data yet")

# ---------- TRUCK-WISE CHART ----------
st.header("📈 Truck-wise Net Income")

if not df.empty:
    truck_group = df.groupby("TruckNo")["NetIncome"].sum().reset_index()
    fig, ax = plt.subplots()
    ax.bar(truck_group["TruckNo"], truck_group["NetIncome"])
    ax.set_xlabel("Truck No")
    ax.set_ylabel("Net Income")
    st.pyplot(fig)

# ---------- DOWNLOAD EXCEL ----------
st.header("⬇️ Download Data")

with open(FILE_NAME, "rb") as f:
    st.download_button(
        label="Download Excel File",
        data=f,
        file_name=FILE_NAME,
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )