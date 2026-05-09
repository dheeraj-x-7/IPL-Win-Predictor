# 🏏 IPL Win Probability Predictor

A high-performance machine learning web application that predicts the winning probability of the chasing team in an IPL match. This project features a custom-built dynamic UI that adapts to real-time match data.

---

## 🚀 Live Demo
**Check out the live app here:** [Coming Soon]

---

## ✨ Key Features
*   **Situation-Based Prediction:** Predicts win/loss probability based on current score, wickets lost, and overs completed.
*   **Smart Ball Calculation:** Implements custom logic to handle "Legal Deliveries," correctly ignoring wides and no-balls to ensure accurate `balls_left` and Run Rate calculations.
*   **Dynamic Gradient UI:** The background changes dynamically based on the leading team's probability (e.g., if CSK has an 80% win chance against RCB, the UI displays an 80/20 Yellow and Red gradient).
*   **Official Branding:** Integrated IPL team logos and team-specific color palettes for a professional look and feel.

---

## 🛠️ Technical Stack
*   **Language:** Python
*   **Data Analysis:** Pandas, NumPy
*   **Machine Learning:** Scikit-Learn (Logistic Regression Pipeline)
*   **Web Framework:** Streamlit
*   **Frontend:** Custom HTML5/CSS3 (Injected via Streamlit)

---

## 📊 Data & Model Details
The model was trained on a comprehensive IPL dataset (2008-2024). 
*   **Feature Engineering:** Calculated `runs_left`, `balls_left`, `wickets`, `curr` (Current Run Rate), and `rrr` (Required Run Rate).
*   **Model:** Logistic Regression was chosen for its ability to output calibrated probabilities, which is essential for a "Win Predictor."
*   **Data Hygiene:** Handled missing target values and removed rain-affected (DLS) matches to maintain high prediction accuracy.

---

## 📂 Project Structure
```text
IPL_Win_Predictor/
├── data/
│   └── final_df.csv          # Cleaned and processed dataset
├── models/
│   └── pipe.pkl              # Serialized ML Pipeline (Pickle file)
├── logos/
│   └── [Team_Name].png       # Transparent PNG logos for all IPL teams
├── app.py                    # Main Streamlit application script
├── requirements.txt          # Production dependencies
└── README.md                 # Project documentation