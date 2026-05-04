import streamlit as st

# Page Configuration for a "Mobile Phone" feel
st.set_page_config(page_title="SilverGuard Concierge", page_icon="🛡️", layout="centered")

# Custom CSS for Senior-Friendly UI
st.markdown("""
    <style>
    .stButton>button {
        width: 100%;
        height: 100px;
        font-size: 30px !important;
        font-weight: bold;
        border-radius: 20px;
        margin-bottom: 20px;
    }
    .big-font {
        font-size: 40px !important;
        font-weight: bold;
        color: #1E3A8A;
    }
    .money-font {
        font-size: 50px !important;
        color: #059669;
        font-weight: bold;
    }
    .safety-alert {
        background-color: #FEE2E2;
        padding: 20px;
        border-radius: 15px;
        border: 4px solid #EF4444;
        color: #B91C1C;
        font-weight: bold;
        font-size: 24px;
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# App Navigation
if 'page' not in st.session_state:
    st.session_state.page = 'home'

def go_home(): st.session_state.page = 'home'
def go_money(): st.session_state.page = 'money'
def go_safety(): st.session_state.page = 'safety'

# --- PAGE: HOME ---
if st.session_state.page == 'home':
    st.markdown('<p class="big-font">Hello, Uncle Tan! 👋</p>', unsafe_allow_html=True)
    st.write("What would you like to do today?")
    
    if st.button("💰 SEE MY MONEY"):
        go_money()
    
    if st.button("🛡️ CHECK SAFETY"):
        go_safety()
        
    if st.button("☎️ CALL DAUGHTER"):
        st.success("Calling 'Mei Ling' now...")

# --- PAGE: MONEY (SGFinDex Mockup) ---
elif st.session_state.page == 'money':
    st.markdown('<p class="big-font">Your Money 💰</p>', unsafe_allow_html=True)
    st.write("Here is your total balance from all banks:")
    
    st.markdown('<p class="money-font">$12,450.00</p>', unsafe_allow_html=True)
    
    st.write("---")
    st.write("**Recent Activities:**")
    st.info("Today: Grocery Store - $45.20")
    st.info("Yesterday: CPF Payout - $800.00")
    
    if st.button("⬅️ GO BACK"):
        go_home()

# --- PAGE: SAFETY (Scam-Shield Demo) ---
elif st.session_state.page == 'safety':
    st.markdown('<p class="big-font">Safety Status 🛡️</p>', unsafe_allow_html=True)
    
    st.markdown("""
        <div class="safety-alert">
        ⚠️ SCAM ALERT DETECTED!<br>
        A suspicious person is asking you for $500 via PayNow.
        </div>
    """, unsafe_allow_html=True)
    
    st.write("This person is NOT in your contact list.")
    
    if st.button("❌ BLOCK THIS PERSON"):
        st.error("Blocked! You are safe now.")
    
    if st.button("✅ I KNOW THIS PERSON"):
        st.warning("We will ask your daughter to approve this first.")

    if st.button("⬅️ GO BACK"):
        go_home()

