import streamlit as st
import pandas as pd

st.set_page_config(page_title="Textile Testing Standards Lookup", layout="wide")

st.title("Textile Testing Standards Quick Lookup")
st.write("Haris Sajid | Roll No: 25TE089 | AI234 - MUET Jamshoro")
st.write("Search ISO, ASTM and AATCC standards in 2 seconds. No lab testing required.")

# --- DATASET ---
data = [
    ["ISO 12945-2", "ISO", "Pilling", "Pilling Resistance - Martindale Method", "Checks how many pills form on fabric surface."],
    ["ISO 12947-2", "ISO", "Physical", "Abrasion Resistance - Martindale", "Checks how much rubbing fabric can bear."],
    ["ISO 13934-1", "ISO", "Physical", "Tensile Strength - Strip Method", "Force required to break the fabric when pulled."],
    ["ISO 3759", "ISO", "Physical", "Preparation for Shrinkage Test", "How to prepare fabric before shrinkage test."],
    ["ISO 6330", "ISO", "Physical", "Domestic Washing and Drying", "Standard method for home washing and drying."],
    ["ISO 105-C06", "ISO", "Colour", "Colour Fastness to Washing", "How much colour remains after washing."],
    ["ISO 105-X12", "ISO", "Colour", "Colour Fastness to Rubbing", "Whether colour comes off on rubbing."],
    ["ISO 105-B02", "ISO", "Colour", "Colour Fastness to Light", "How much colour fades in sunlight."],
    ["ASTM D3776", "ASTM", "Physical", "Fabric Mass per Unit Area (GSM)", "Checks fabric GSM / weight."],
    ["ASTM D5034", "ASTM", "Physical", "Breaking Strength - Grab Method", "Breaking strength of fabric."],
    ["ASTM D5035", "ASTM", "Physical", "Breaking Force - Strip Method", "Breaking force by strip method."],
    ["ASTM D3512", "ASTM", "Pilling", "Pilling Resistance - Random Tumble", "Pilling check by random tumble method."],
    ["ASTM D4970", "ASTM", "Pilling", "Pilling Resistance - Martindale", "Pilling check by Martindale machine."],
    ["ASTM D123", "ASTM", "General", "Terminology Relating to Textiles", "Dictionary of all textile terms."],
    ["AATCC 8", "AATCC", "Colour", "Colour Fastness to Crocking", "Colour transfer on rubbing - Crockmeter test."],
    ["AATCC 61", "AATCC", "Colour", "Colour Fastness to Laundering", "Colour fastness in washing."],
    ["AATCC 16.3", "AATCC", "Colour", "Colour Fastness to Light - Xenon Arc", "Colour fastness in Xenon light."],
    ["AATCC 135", "AATCC", "Physical", "Dimensional Changes - Home Laundering", "Shrinkage in length / width after washing."],
    ["AATCC 195", "AATCC", "Comfort", "Moisture Management Tester", "How fast fabric removes sweat."],
    ["AATCC 197", "AATCC", "Comfort", "Vertical Wicking of Textiles", "How fast fabric pulls water upwards."],
    ["AATCC 147", "AATCC", "Chemical", "Antibacterial Activity", "Ability of fabric to stop bacteria."],
    ["AATCC 100", "AATCC", "Chemical", "Antibacterial Finishes Assessment", "Test of antibacterial finish."],
]

df = pd.DataFrame(data, columns=["Standard No.", "Organization", "Category", "Test Name", "Purpose"])

# --- SIDEBAR FILTERS ---
st.sidebar.header("Search and Filter")
search = st.sidebar.text_input("Search (e.g. pilling, shrinkage, colour)")
org = st.sidebar.multiselect("Select Organization", ["ISO", "ASTM", "AATCC"], default=["ISO", "ASTM", "AATCC"])
cat = st.sidebar.selectbox("Select Category", ["All"] + sorted(df["Category"].unique().tolist()))

filtered = df[df["Organization"].isin(org)]
if cat != "All":
    filtered = filtered[filtered["Category"] == cat]
if search:
    filtered = filtered[filtered.apply(lambda row: search.lower() in str(row.values).lower(), axis=1)]

# --- RESULTS ---
st.subheader(f"Results: {len(filtered)} Standards Found")
st.dataframe(filtered, use_container_width=True, hide_index=True)

st.subheader("How Many Standards Are There?")
st.bar_chart(df["Organization"].value_counts())

st.subheader("Try This Example")
st.write("Type in search: pilling / colour / shrinkage / tensile")

# --- STANDARD DETAILS ---
st.subheader("Standard Details")
selected = st.selectbox("Select a standard to see details", df["Standard No."].tolist())
row = df[df["Standard No."] == selected].iloc[0]
st.write(f"**Standard:** {row['Standard No.']}")
st.write(f"**Organization:** {row['Organization']}")
st.write(f"**Category:** {row['Category']}")
st.write(f"**Test Name:** {row['Test Name']}")
st.write(f"**Purpose:** {row['Purpose']}")

# --- DOWNLOAD ---
st.download_button("Download as CSV", filtered.to_csv(index=False), "standards.csv", "text/csv")

# --- LIMITATIONS & RESPONSIBLE USE NOTE - 10% MARKS (CLO 3) ---
st.divider()
st.subheader("Limitations & Responsible Use")
st.write("This app is only a quick reference for students. It is based on textbook and public standard lists. It is NOT a replacement for real lab testing.")
st.write("Data Limitations: This dataset contains only 23 selected standards. Some standards may be missing. Data may contain errors.")
st.write("Bias and Fairness: No personal data is collected. No user is treated differently. All users see the same results.")
st.write("Reliability: Always check the full test method from the official ISO / ASTM / AATCC document before any final decision.")
st.write("Responsible Use: Confirm with your teacher before using this information for lab, QC or industrial decisions.")
st.write("Prepared for AI234 | 25TE089 | Haris Sajid | Textile Engineering | MUET Jamshoro")