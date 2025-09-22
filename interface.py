import streamlit as st
import pandas as pd
import joblib
import os
import matplotlib.pyplot as plt

# Load the trained Random Forest model
model_path = "random_forest_model.pkl"
if not os.path.exists(model_path):
    st.error("Model file not found! Ensure 'random_forest_model.pkl' exists in the same directory.")
    st.stop()

model = joblib.load(model_path)

# Custom Styling
st.set_page_config(page_title="GrowMore Loan Prediction", page_icon="🌱", layout="centered")
st.markdown(
    """
    <style>
        body {background-color: #f0f7f4;}
        .stApp {background-color: #f0f7f4;}
        .main-title {color: #1b5e20; font-size: 32px; font-weight: bold; text-align: center;}
        .sub-title {color: #2e7d32; font-size: 20px; text-align: center;}
        .uploaded-data {background-color: white; padding: 10px; border-radius: 10px;}
        .stDownloadButton {background-color: #1b5e20 !important; color: white !important;}
    </style>
    """,
    unsafe_allow_html=True,
)

# Streamlit UI
st.markdown("<p class='main-title'>🌱 GrowMore Loan Default Prediction</p>", unsafe_allow_html=True)
st.markdown("<p class='sub-title'>Upload a CSV file to analyze loan defaults and growth potential.</p>", unsafe_allow_html=True)

# Upload CSV file
uploaded_file = st.file_uploader("📂 Choose a CSV file", type="csv")

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
        
        # Show Uploaded Data
        st.markdown("<p class='sub-title'>📊 Uploaded Data Preview</p>", unsafe_allow_html=True)
        st.dataframe(df.style.set_properties(**{'background-color': '#ffffff', 'color': '#000000'}))

        # Make predictions
        predictions = model.predict(df)
        df["Prediction"] = predictions  # Add predictions column

        # Count occurrences of 0.0 (Default) and 1.0 (Non-default)
        counts = df["Prediction"].value_counts(normalize=True) * 100  # Convert to percentage
        default_percentage = counts.get(0.0, 0)  # Get % of defaults
        non_default_percentage = counts.get(1.0, 0)  # Get % of non-defaults

        # Display bar chart with better visibility
        st.markdown("<p class='sub-title'>📈 Loan Default Prediction Distribution</p>", unsafe_allow_html=True)
        fig, ax = plt.subplots(figsize=(6, 4))

        bars = ax.bar(
            ["🚨 Default (0.0)", "✅ Non-Default (1.0)"], 
            [default_percentage, non_default_percentage], 
            color=["#b71c1c", "#1b5e20"],  # Darker shades for contrast
            edgecolor="black",
        )

        # Add percentage text inside bars
        for bar, percentage in zip(bars, [default_percentage, non_default_percentage]):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height()/2, f"{percentage:.2f}%", 
                    ha="center", va="center", fontsize=12, fontweight="bold", color="white")

        ax.set_ylabel("Percentage (%)", fontsize=12, fontweight="bold")
        ax.set_title("Prediction Distribution", fontsize=14, fontweight="bold", color="#1b5e20")
        st.pyplot(fig)

        # Show summary statistics with color-coded messages
        st.success(f"✅ **Non-Default (1.0):** {non_default_percentage:.2f}% (Low Risk - Growth Potential)")
        st.error(f"🚨 **Default (0.0):** {default_percentage:.2f}% (High Risk - Needs Attention)")

        # Allow downloading the results as CSV
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button("⬇️ Download Predictions as CSV", csv, "predictions.csv", "text/csv", help="Download the prediction results")

    except Exception as e:
        st.error(f"❌ Error processing file: {e}")
