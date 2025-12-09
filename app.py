import streamlit as st
from datetime import time

# ---- Page setup ----
st.set_page_config(page_title="Flavours of Purity", page_icon="🌸", layout="centered")

# ---- Custom CSS for premium dark aesthetic ----
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&family=Pacifico&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Dark premium background with food imagery */
    .stApp {
        background: 
            linear-gradient(rgba(17, 24, 39, 0.95), rgba(31, 41, 55, 0.92)),
            url('https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=1600') center/cover fixed;
        color: #f3f4f6;
    }
    
    .main {
        background: transparent;
    }
    
    /* Dark glass container */
    .block-container {
        background: rgba(31, 41, 55, 0.85);
        border-radius: 30px;
        padding: 2.5rem;
        box-shadow: 0 25px 70px rgba(0, 0, 0, 0.5);
        border: 1px solid rgba(139, 92, 246, 0.3);
        max-width: 900px;
        margin: 0 auto;
        backdrop-filter: blur(15px);
    }
    
    /* Vibrant gradient buttons */
    .stButton>button {
        background: linear-gradient(135deg, #8b5cf6 0%, #ec4899 50%, #f59e0b 100%);
        color: white;
        border-radius: 50px;
        padding: 20px 50px;
        font-size: 22px;
        font-weight: 700;
        border: none;
        box-shadow: 0 15px 40px rgba(139, 92, 246, 0.5);
        transition: all 0.4s cubic-bezier(0.68, -0.55, 0.265, 1.55);
        width: 100%;
        text-transform: uppercase;
        letter-spacing: 3px;
        position: relative;
        overflow: hidden;
    }
    
    .stButton>button:before {
        content: "";
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
        transition: left 0.5s;
    }
    
    .stButton>button:hover:before {
        left: 100%;
    }
    
    .stButton>button:hover {
        transform: translateY(-5px) scale(1.03);
        box-shadow: 0 20px 50px rgba(236, 72, 153, 0.6);
        background: linear-gradient(135deg, #ec4899 0%, #f59e0b 50%, #8b5cf6 100%);
    }
    
    /* Dark premium dish cards */
    .dish-card {
        background: linear-gradient(135deg, rgba(55, 65, 81, 0.9) 0%, rgba(75, 85, 99, 0.85) 100%);
        border-radius: 25px;
        padding: 30px;
        margin: 20px 0;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
        border: 2px solid rgba(139, 92, 246, 0.4);
        position: relative;
        overflow: hidden;
        transition: all 0.3s ease;
    }
    
    .dish-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(139, 92, 246, 0.5);
        border-color: rgba(236, 72, 153, 0.6);
    }
    
    .dish-card::before {
        content: "";
        position: absolute;
        top: -50%;
        right: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(139, 92, 246, 0.1) 0%, transparent 70%);
    }
    
    /* Dark input fields */
    .stTextInput>div>div>input {
        border-radius: 15px;
        border: 2px solid rgba(139, 92, 246, 0.5);
        padding: 15px;
        font-size: 16px;
        background: rgba(31, 41, 55, 0.8);
        color: #f3f4f6;
        transition: all 0.3s ease;
    }
    
    .stTextInput>div>div>input:focus {
        border-color: #ec4899;
        box-shadow: 0 0 20px rgba(236, 72, 153, 0.4);
        background: rgba(31, 41, 55, 0.95);
    }
    
    .stTextInput>div>div>input::placeholder {
        color: rgba(156, 163, 175, 0.7);
    }
    
    /* Number input */
    .stNumberInput>div>div>input {
        border-radius: 15px;
        border: 2px solid rgba(139, 92, 246, 0.5);
        padding: 15px;
        font-size: 18px;
        font-weight: 600;
        background: rgba(31, 41, 55, 0.8);
        color: #f3f4f6;
    }
    
    /* Multiselect dark theme */
    .stMultiSelect>div>div {
        border-radius: 15px;
        border: 2px solid rgba(139, 92, 246, 0.5);
        background: rgba(31, 41, 55, 0.8);
    }
    
    .stMultiSelect [data-baseweb="tag"] {
        background: linear-gradient(135deg, #8b5cf6 0%, #ec4899 100%);
        border: none;
    }
    
    /* Radio buttons */
    .stRadio>div {
        background: rgba(55, 65, 81, 0.5);
        padding: 15px;
        border-radius: 15px;
    }
    
    .stRadio label {
        color: #f3f4f6;
    }
    
    /* Headers */
    h1, h2, h3 {
        font-weight: 700;
        color: #f3f4f6;
    }
    
    h2 {
        font-family: 'Pacifico', cursive;
        background: linear-gradient(135deg, #8b5cf6 0%, #ec4899 50%, #f59e0b 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    /* Code block */
    .stCodeBlock {
        border-radius: 20px;
        border: 2px solid rgba(139, 92, 246, 0.5);
        background: rgba(17, 24, 39, 0.9);
    }
    
    /* Success message */
    .stSuccess {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.2) 0%, rgba(5, 150, 105, 0.2) 100%);
        border-radius: 15px;
        border-left: 4px solid #10b981;
        color: #d1fae5;
    }
    
    /* Warning message */
    .stWarning {
        background: linear-gradient(135deg, rgba(245, 158, 11, 0.2) 0%, rgba(217, 119, 6, 0.2) 100%);
        border-radius: 15px;
        border-left: 4px solid #f59e0b;
        color: #fef3c7;
    }
    
    /* Info message */
    .stInfo {
        background: rgba(55, 65, 81, 0.8);
        border-radius: 15px;
        border-left: 4px solid #8b5cf6;
        color: #e0e7ff;
    }
    
    /* Labels */
    label {
        color: #d1d5db !important;
        font-weight: 500;
    }
    
    /* Divider */
    hr {
        border: none;
        height: 3px;
        background: linear-gradient(90deg, 
            transparent 0%, 
            #8b5cf6 25%, 
            #ec4899 50%, 
            #f59e0b 75%, 
            transparent 100%);
        margin: 30px 0;
    }
    
    /* Time input */
    .stTimeInput>div>div>input {
        background: rgba(31, 41, 55, 0.8);
        color: #f3f4f6;
        border: 2px solid rgba(139, 92, 246, 0.5);
        border-radius: 15px;
    }
    
    /* Floating animation */
    @keyframes float {
        0%, 100% { transform: translateY(0px) rotate(0deg); }
        50% { transform: translateY(-15px) rotate(5deg); }
    }
    
    .floating-emoji {
        animation: float 4s ease-in-out infinite;
        display: inline-block;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---- Premium Krishna-themed Header ----
st.markdown(
    """
    <div style="background: linear-gradient(135deg, #1e1b4b 0%, #312e81 30%, #6b21a8 60%, #be185d 100%);
                padding: 50px;
                border-radius: 35px;
                margin-bottom: 35px;
                box-shadow: 0 20px 60px rgba(139, 92, 246, 0.5);
                border: 3px solid rgba(236, 72, 153, 0.5);
                position: relative;
                overflow: hidden;">
        <div style="position: absolute; top: 15px; left: 15px; font-size: 50px; animation: float 4s ease-in-out infinite;">
            🦚
        </div>
        <div style="position: absolute; top: 15px; right: 15px; font-size: 50px; animation: float 4s ease-in-out infinite 1s;">
            🪈
        </div>
        <h1 style="text-align:center; color:#fbbf24; margin-bottom:20px; 
                   text-shadow: 4px 4px 8px rgba(0,0,0,0.6); font-size: 52px;
                   font-family: 'Pacifico', cursive;">
            <span class="floating-emoji">🌸</span> Flavours of Purity <span class="floating-emoji">🌸</span>
        </h1>
        <h3 style="text-align:center; color:#fef08a; margin-top:15px; font-weight: 400; font-size: 26px;">
            Hey Dimple, aaj kya hai khane me? 😋
        </h3>
        <p style="text-align:center; color:#fde68a; font-size: 20px; margin-top: 25px; font-weight: 500;">
            Radhe Radhe 🙏💛 Pure Veg • Homemade • Bhakti se bana hua
        </p>
        <div style="position: absolute; bottom: 15px; left: 15px; font-size: 50px; animation: float 4s ease-in-out infinite 0.5s;">
            🍃
        </div>
        <div style="position: absolute; bottom: 15px; right: 15px; font-size: 50px; animation: float 4s ease-in-out infinite 1.5s;">
            🌺
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("### ✨ Fill in the details and get your WhatsApp message ready!")

# ---------------------------------------------------------
# STEP 1: Dish options
# ---------------------------------------------------------
st.markdown("---")
st.markdown("## 🍽️ Step 1: Today's Special Items")

dish1 = st.text_input("🥘 Option 1", placeholder="eg. Pav Bhaji", key="dish1")

dish2 = st.text_input("🍲 Option 2", placeholder="eg. Bhel Puri", key="dish2")

more_items = st.radio(
    "Want to add more items?",
    options=["No", "Yes"],
    index=0,
    horizontal=True,
)

dish3 = ""
if more_items == "Yes":
    dish3 = st.text_input("🍛 Option 3", placeholder="eg. Rajma Chawal", value="", key="dish3")

dishes = [d for d in [dish1, dish2, dish3] if d.strip()]

# ---------------------------------------------------------
# STEP 2: Taste descriptions
# ---------------------------------------------------------
st.markdown("---")
st.markdown("## 😋 Step 2: Describe Each Dish")

taste_options = [
    "Spicy 🌶️",
    "Tangy 🍋",
    "Crispy 🥔",
    "Creamy 🧈",
    "Sweet 🍯",
    "Chatpata 💥",
    "Loaded 🎉",
    "Crunchy 🔥",
    "Fresh 🌿",
    "Rich 👑",
    "Light 🪶",
    "Classic Homemade 🏠"
]

dish_tastes = {}

if dish1.strip():
    st.markdown(f"<div class='dish-card'><strong style='font-size: 22px; color: #fbbf24;'>🍽️ {dish1}</strong></div>", unsafe_allow_html=True)
    dish_tastes[dish1] = st.multiselect(
        f"How would you describe {dish1}?",
        options=taste_options,
        default=["Spicy 🌶️", "Chatpata 💥"],
        key="taste1"
    )

if dish2.strip():
    st.markdown(f"<div class='dish-card'><strong style='font-size: 22px; color: #ec4899;'>🍽️ {dish2}</strong></div>", unsafe_allow_html=True)
    dish_tastes[dish2] = st.multiselect(
        f"How would you describe {dish2}?",
        options=taste_options,
        default=["Crispy 🥔", "Crunchy 🔥"],
        key="taste2"
    )

if more_items == "Yes" and dish3.strip():
    st.markdown(f"<div class='dish-card'><strong style='font-size: 22px; color: #8b5cf6;'>🍽️ {dish3}</strong></div>", unsafe_allow_html=True)
    dish_tastes[dish3] = st.multiselect(
        f"How would you describe {dish3}?",
        options=taste_options,
        default=["Classic Homemade 🏠"],
        key="taste3"
    )

# ---------------------------------------------------------
# STEP 3: Price and time
# ---------------------------------------------------------
st.markdown("---")
st.markdown("## 💰 Step 3: Pricing & Timing")

col1, col2 = st.columns(2)

with col1:
    price = st.number_input("💵 Price per plate (₹)", min_value=0, value=150, step=10)

with col2:
    st.write("")

st.markdown("#### ⏰ Order Timings")
col3, col4 = st.columns(2)
with col3:
    start_time = st.time_input("From", value=time(12, 0))
with col4:
    end_time = st.time_input("To", value=time(18, 0))

# ---------------------------------------------------------
# STEP 4: Contact
# ---------------------------------------------------------
st.markdown("---")
st.markdown("## 📞 Step 4: Contact Details")

contact_number = st.text_input("📱 WhatsApp/Phone Number", placeholder="eg. 9876543210", value="")

# ---------------------------------------------------------
# STEP 5: Generate
# ---------------------------------------------------------
st.markdown("---")
st.markdown("## 📲 Step 5: Create Your Message!")

if st.button("✨ Generate Message ✨"):
    if not dishes:
        st.warning("⚠️ Please add at least one dish!")
    else:
        dish_lines = []
        for dish in dishes:
            tastes = dish_tastes.get(dish, [])
            taste_text = ", ".join([t.split()[0] for t in tastes]) if tastes else "Delicious"
            dish_lines.append(f"🍽 {dish} – {taste_text}")

        message = f"""🌸 Radhe Radhe 🙏💛

✨ Today's Special Menu ✨

{chr(10).join(dish_lines)}

💰 Price – ₹{int(price)}/- per plate only

📦 Hygienically Prepared | 🌿 Pure Ingredients | 🏡 Homemade with Love

⏱ Order Timings: {start_time.strftime('%I:%M %p')} – {end_time.strftime('%I:%M %p')}
🕒 Please confirm your orders in advance so we can prepare everything fresh and deliver on time.

📞 Contact: {contact_number if contact_number.strip() else "[Your Number]"}

🙏 Jai Shri Krishna 🙏"""

        st.balloons()
        st.success("✅ Your message is ready! Copy and paste it to your WhatsApp group 💚")
        
        st.markdown("### 📋 Your WhatsApp Message:")
        st.code(message, language="text")
        
        st.markdown("### 👀 Preview:")
        st.info(message)
        
        st.markdown("""
        <div style='text-align: center; margin-top: 30px; padding: 25px; 
                    background: linear-gradient(135deg, rgba(139, 92, 246, 0.2) 0%, rgba(236, 72, 153, 0.2) 100%);
                    border-radius: 25px; border: 2px solid rgba(251, 191, 36, 0.5);'>
            <p style='font-size: 20px; color: #fbbf24; font-weight: 600; margin: 0;'>
                🦚 Made with love and devotion 🪈
            </p>
        </div>
        """, unsafe_allow_html=True)