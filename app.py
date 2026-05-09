
import streamlit as st
import pandas as pd
import pickle
import base64

# --- Page Config & Custom Styling ---
st.set_page_config(page_title="IPL Win Predictor", layout="centered")

# Custom CSS to hide Streamlit's default footer and make it look professional
st.markdown("""
<style>
    [data-testid="stSidebarNav"] {display: none;}
    .block-container {padding-top: 1rem;}
    body {background-color: #f0f2f6;}
    h1 {text-align: center; color: #1e1e1e;}
</style>
""", unsafe_allow_html=True)

st.title("IPL Win Probability Predictor")

# --- Function to Handle logos (Base64) ---
# We need to encode the images so HTML can see them locally
@st.cache_data
def get_base64_of_image(path):
    with open(path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode()

# A dictionary to map team names to logo filenames
# (Ensure your names in final_df match these exactly)
team_logos = {
    'Chennai Super Kings': 'CSK',
    'Royal Challengers Bengaluru': 'RCB',
    'Mumbai Indians': 'MI',
    'Sunrisers Hyderabad': 'SRH',
    'Delhi Capitals': 'DC',
    'Punjab Kings': 'PBKS',
    'Kolkata Knight Riders': 'KKR',
    'Rajasthan Royals': 'RR',
    'Lucknow Super Giants': 'LSG',
    'Gujarat Titans': 'GT'
}

# Mapping teams to their dominant color for the gradient
team_colors = {
    'Chennai Super Kings': '#FFD800',  # Yellow
    'Royal Challengers Bengaluru': '#EC1C24',  # Red
    'Mumbai Indians': '#004BA0',
    'Sunrisers Hyderabad': '#F26522',
    'Delhi Capitals': '#004C93',
    'Punjab Kings': '#DD1F26',
    'Kolkata Knight Riders': '#3A225D',
    'Rajasthan Royals': '#EA1B8F',
    'Lucknow Super Giants': '#0057B7',
    'Gujarat Titans': '#002B4E'
}

# --- Load Data & Model ---
# Ensure these files exist in your folders
@st.cache_resource
def load_assets():
    df = pd.read_csv('data/cleaned_data/final.csv')
    pipe = pickle.load(open('models/pipe.pkl', 'rb'))
    return df, pipe

# Try/Except in case files are missing to prevent entire app crash
try:
    df, pipe = load_assets()
    teams = sorted(df['batting_team'].unique())
    cities = sorted(df['city'].dropna().unique())
except FileNotFoundError:
    st.error("Error: 'data/final_df.csv' or 'models/pipe.pkl' not found. Please check Phase 1/2 outputs.")
    st.stop()

# --- UI Layout ---
col1, col2 = st.columns(2)

with col1:
    batting_team = st.selectbox('Select Batting Team', teams)
with col2:
    bowling_team = st.selectbox('Select Bowling Team', teams)

selected_city = st.selectbox('Select Host City', cities)
target = st.number_input('Target Score (e.g., 180)', min_value=1)

col3, col4, col5 = st.columns(3)

with col3:
    score = st.number_input('Current Score', min_value=0)
with col4:
    # Use float input for overs, e.g., 15.3
    overs = st.number_input('Overs Completed', min_value=0.1, max_value=20.0, step=0.1)
with col5:
    wickets = st.number_input('Wickets Out', min_value=0, max_value=9)

# --- Dynamic Visualization Function ---
def display_gradient_header(team1, team2, prob1, prob2):
    # Define logo paths
    logo1_path = f"logos/{team_logos.get(team1, '')}.png"
    logo2_path = f"logos/{team_logos.get(team2, '')}.png"

    # Get base64 logos
    logo1_b64 = get_base64_of_image(logo1_path)
    logo2_b64 = get_base64_of_image(logo2_path)

    # Get Colors
    color1 = team_colors.get(team1, '#cccccc')
    color2 = team_colors.get(team2, '#999999')

    # Calculate percentage
    percent1 = round(prob1 * 100)
    percent2 = 100 - percent1
    
    # CRITICAL: This string must have NO blank lines and NO indentation inside the f-string.
    html_code = f"""<div style="background:linear-gradient(90deg,{color1} 0%,{color1} {percent1}%,{color2} {percent1}%,{color2} 100%);height:100px;border-radius:15px;box-shadow:0 4px 6px rgba(0,0,0,0.3);margin:20px 0;display:flex;justify-content:space-between;align-items:center;padding:0 20px;overflow:hidden;"><div style="display:flex;align-items:center;gap:15px;"><img src="data:image/png;base64,{logo1_b64}" width="70" style="border-radius:10px;"><span style="font-size:40px;font-weight:bold;color:white;text-shadow:2px 2px 4px rgba(0,0,0,0.8);">{percent1}%</span></div><div style="display:flex;align-items:center;gap:15px;"><span style="font-size:40px;font-weight:bold;color:white;text-shadow:2px 2px 4px rgba(0,0,0,0.8);">{percent2}%</span><img src="data:image/png;base64,{logo2_b64}" width="70" style="border-radius:10px;"></div></div>"""
    
    st.markdown(html_code, unsafe_allow_html=True)
# --- Prediction Logic ---
if st.button('Predict Probability'):
    if batting_team == bowling_team:
        st.error("Please select different teams.")
    elif overs == 0:
        st.error("Overs completed cannot be 0.")
    else:
        # 1. Math for remaining stats
        runs_left = target - score
        balls_left = 120 - int(overs * 6)
        crr = score / overs
        rrr = (runs_left * 6) / balls_left if balls_left > 0 else 0

        # 2. Create input dataframe
        input_df = pd.DataFrame({
        'batting_team': [batting_team],
        'bowling_team': [bowling_team],
        'curr_score' : [score],
        'city': [selected_city],
        'runs_require': [runs_left],
        'balls_left': [balls_left],
        'wickets': [wickets],
        'target': [target],
        'curr': [crr],
        'rrr': [rrr]
    })


        ## 3. Get Prediction
        try:
            result = pipe.predict_proba(input_df)
            
            # Win is probability of batting_team (index 1)
            win_prob = result[0][1] 
            loss_prob = result[0][0]

            # 4. Display the dynamic visualization
            display_gradient_header(batting_team, bowling_team, win_prob, loss_prob)
        except Exception as e:
            st.error(f"Prediction Error: {e}")