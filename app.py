"""
Virtual Islamic Complex - Premium Streamlit SPA
Developed by Software Bazaar
A modern, dynamic Single Page Application for Islamic education services.
"""

import streamlit as st
import requests
import base64
from pathlib import Path
from streamlit_lottie import st_lottie
from streamlit_option_menu import option_menu
from urllib.parse import quote
import textwrap

# ============================================
# PAGE CONFIGURATION
# ============================================
st.set_page_config(
    page_title="Virtual Islamic Complex | Online Quran Academy",
    page_icon="🕌",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================
# UTILITIES
# ============================================
@st.cache_data
def get_base64_of_bin_file(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

def get_img_with_href(local_img_path, target_url):
    img_format = os.path.splitext(local_img_path)[-1].replace('.', '')
    bin_str = get_base64_of_bin_file(local_img_path)
    html_code = f'''
        <a href="{target_url}">
            <img src="data:image/{img_format};base64,{bin_str}" />
        </a>'''
    return html_code

# ============================================
# COLOR PALETTE & CSS INJECTION
# ============================================
COLORS = {
    "primary": "#02A3FD",       # Azure Radiance
    "secondary": "#0E3558",     # Deep Slate
    "islamic_green": "#0F5132",
    "gold": "#D4AF37",
    "white": "#FFFFFF",
    "light_bg": "#F8FAFC",
    "dark_text": "#1E293B",
    "card_bg": "#FFFFFF"
}

def inject_custom_css():
    """Inject custom CSS to transform Streamlit into a corporate website."""
    st.markdown(f"""
    <style>
        /* ===== HIDE DEFAULT STREAMLIT ELEMENTS ===== */
        #MainMenu, header, footer {{visibility: hidden;}}
        [data-testid="stSidebar"] {{display: none;}}
        .stDeployButton {{display: none;}}
        
        /* ===== FULL WIDTH & FONT ===== */
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');
        
        html, body, [class*="css"] {{
            font-family: 'Outfit', sans-serif;
            color: {COLORS['dark_text']};
        }}
        
        .block-container {{
            padding-top: 0 !important;
            padding-left: 2rem !important;
            padding-right: 2rem !important;
            max-width: 100% !important;
        }}
        
        /* ===== NAVBAR STYLING ===== */
        .brand-container {{
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 1rem 0;
            background: white;
            margin-bottom: 1rem;
        }}
        
        /* ===== BUTTON STYLING ===== */
        .stButton > button {{
            background: linear-gradient(135deg, {COLORS['primary']} 0%, #0086d4 100%);
            color: white;
            border: none;
            padding: 0.6rem 1.8rem;
            border-radius: 50px;
            font-weight: 600;
            font-size: 1rem;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            box-shadow: 0 4px 15px rgba(2, 163, 253, 0.3);
        }}
        
        .stButton > button:hover {{
            transform: scale(1.05);
            box-shadow: 0 8px 25px rgba(2, 163, 253, 0.4);
        }}
        
        /* ===== FEATURE/COURSE CARDS ===== */
        .custom-card {{
            background: white;
            border-radius: 24px;
            padding: 2rem;
            height: 100%;
            min-height: 380px; /* Ensure uniform height */
            display: flex;
            flex-direction: column;
            border: 1px solid rgba(0,0,0,0.05);
            box-shadow: 0 10px 30px rgba(0,0,0,0.05);
            transition: all 0.4s ease;
        }}
        
        .custom-card:hover {{
            transform: translateY(-8px);
            box-shadow: 0 20px 50px rgba(0,0,0,0.1);
            border-color: {COLORS['primary']}30;
        }}
        
        .card-icon {{
            width: 60px;
            height: 60px;
            background: {COLORS['light_bg']};
            border-radius: 16px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.8rem;
            margin-bottom: 1.5rem;
            color: {COLORS['primary']};
        }}
        
        /* ===== FOOTER ===== */
        .site-footer {{
            background-color: {COLORS['secondary']};
            color: white;
            padding: 4rem 2rem 2rem 2rem;
            margin-top: 5rem;
            border-top: 5px solid {COLORS['gold']};
        }}
        
        .footer-content {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 3rem;
            max-width: 1200px;
            margin: 0 auto;
        }}
        
        .footer-col h4 {{
            color: {COLORS['gold']};
            font-size: 1.2rem;
            margin-bottom: 1.5rem;
            font-weight: 700;
        }}
        
        .footer-links a {{
            display: block;
            color: #cbd5e1;
            text-decoration: none;
            margin-bottom: 0.8rem;
            transition: color 0.3s ease;
        }}
        
        .footer-links a:hover {{
            color: white;
            padding-left: 5px;
        }}
        
        .social-icons {{
            display: flex;
            gap: 1rem;
            margin-top: 1.5rem;
        }}
        
        .social-icons a {{
            width: 40px;
            height: 40px;
            background: rgba(255,255,255,0.1);
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 10px;
            color: white;
            transition: all 0.3s ease;
        }}
        
        .social-icons a:hover {{
            background: {COLORS['gold']};
            transform: translateY(-3px);
        }}
        
        /* ===== ANIMATIONS ===== */
        .fade-in {{
            animation: fadeIn 0.8s ease-out forwards;
        }}
        
        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(20px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}
        
        /* ===== WHATSAPP FLOATING ===== */
        .floating-wa {{
            position: fixed;
            bottom: 30px;
            right: 30px;
            background: #25D366;
            width: 60px;
            height: 60px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 4px 15px rgba(37, 211, 102, 0.4);
            z-index: 1000;
            transition: all 0.3s ease;
            text-decoration: none;
        }}
        .floating-wa:hover {{
            transform: scale(1.1);
        }}
        
        /* ===== ANIMATIONS ===== */
        @keyframes pulse {{
            0% {{ box-shadow: 0 0 0 0 rgba(2, 163, 253, 0.7); }}
            70% {{ box-shadow: 0 0 0 10px rgba(2, 163, 253, 0); }}
            100% {{ box-shadow: 0 0 0 0 rgba(2, 163, 253, 0); }}
        }}
        
        .cta-pulse {{
            animation: pulse 2s infinite;
        }}
        
        /* ===== NATIVE FORM STYLING ===== */
        [data-testid="stForm"] {{
            background-color: white;
            padding: 2rem;
            border-radius: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.05);
            border: 1px solid rgba(0,0,0,0.05);
        }}
        
        /* ===== INPUT FIELDS ===== */
        .stTextInput input, .stTextArea textarea {{
            border-radius: 10px !important;
            border: 1px solid #e2e8f0 !important;
            padding-left: 1rem !important;
        }}
        
        .stTextInput input:focus, .stTextArea textarea:focus {{
            border-color: {COLORS['primary']} !important;
            box-shadow: 0 0 0 2px {COLORS['primary']}20 !important;
        }}
    </style>
    """, unsafe_allow_html=True)

# ============================================
# HELPER FUNCTIONS
# ============================================
@st.cache_data(ttl=3600)
def load_lottie(url: str):
    """Load Lottie animation from URL with caching."""
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return response.json()
    except:
        return None

def open_whatsapp(message: str):
    phone = "923169895979"
    return f"https://wa.me/{phone}?text={quote(message)}"

def render_logo():
    """Render the logo from local file or fallback."""
    logo_path = Path("assets/logo.png")
    if logo_path.exists():
        # Encode image to base64
        with open(logo_path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode()
        st.markdown(f"""
            <div style="display: flex; justify-content: center; padding: 1rem 0; margin-bottom: 2rem;">
                <img src="data:image/png;base64,{encoded}" alt="Software Bazaar Logo" style="max-height: 150px; width: auto; filter: drop-shadow(0 4px 6px rgba(0,0,0,0.1));">
            </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
            <div style="text-align: center; padding: 1rem 0;">
                <span style="font-size: 2.5rem;">🕌</span>
                <h1 style="color: {COLORS['secondary']}; margin:0; font-size: 1.8rem;">Virtual Islamic Complex</h1>
            </div>
        """, unsafe_allow_html=True)

def render_footer_full():
    """Render a minimalist footer."""
    st.markdown("---")
    st.markdown(
        f"<div style='text-align: center; color: #94a3b8; padding: 1rem 0; font-size: 0.9rem;'>"
        f"Designed & Developed by <strong style='color: {COLORS['gold']};'>SOFTWARE BAZAAR</strong> © 2026"
        f"</div>", 
        unsafe_allow_html=True
    )

# ============================================
# PAGE SECTIONS
# ============================================

def render_course_card(title, level, desc, duration, tags):
    """Render a single course card using custom HTML."""
    st.markdown(textwrap.dedent(f"""
    <div class="custom-card fade-in">
        <div style="display: flex; justify-content: space-between; align-items: start; margin-bottom: 1rem;">
            <div class="card-icon">📖</div>
            <span style="background: {COLORS['islamic_green']}15; color: {COLORS['islamic_green']}; padding: 4px 12px; border-radius: 20px; font-size: 0.8rem; font-weight: 600;">{level}</span>
        </div>
        <h3 style="color: {COLORS['secondary']}; margin-bottom: 0.5rem; font-weight: 700;">{title}</h3>
        <p style="color: #64748B; font-size: 0.95rem; margin-bottom: 1.5rem; line-height: 1.6;">{desc}</p>
        <div style="margin-bottom: 1.5rem;">
            {' '.join([f'<span style="display:inline-block; background:#f1f5f9; padding:4px 10px; border-radius:8px; font-size:0.8rem; color:#475569; margin-right:5px; margin-bottom:5px;">{tag}</span>' for tag in tags])}
        </div>
        <div style="display: flex; align-items: center; justify-content: space-between; margin-top: auto;">
            <span style="font-size: 0.9rem; color: #64748B; font-weight: 500;">⏱️ {duration}</span>
        </div>
    </div>
    """), unsafe_allow_html=True)
    # Action Button -> WhatsApp
    wa_link = open_whatsapp(f"I am interested in enrolling in {title}")
    st.markdown(f"""
    <a href="{wa_link}" target="_blank" style="text-decoration: none;">
        <div style="background: linear-gradient(135deg, {COLORS['primary']}, #0086d4); 
                    color: white; text-align: center; padding: 0.8rem; border-radius: 50px; 
                    font-weight: 600; box-shadow: 0 4px 15px rgba(2, 163, 253, 0.2); 
                    transition: transform 0.2s; margin-top: 1rem;">
            Enroll in {title}
        </div>
    </a>
    """, unsafe_allow_html=True)

def render_courses():
    st.markdown(textwrap.dedent(f"""
    <div style="text-align: center; margin-bottom: 3rem;">
        <h2 style="color: {COLORS['secondary']}; font-size: 2.5rem; font-weight: 700;">Our Educational Programs</h2>
        <p style="color: #64748B; font-size: 1.1rem;">Comprehensive curriculum designed for all ages and proficiency levels</p>
    </div>
    """), unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    courses = [
        ("Nazra Quran", "Beginner", "Build a strong foundation in reading the Holy Quran with correct pronunciation (Tajweed) and fluency.", "6-8 Months", ["Qaida", "Pronunciation", "Fluency"]),
        ("Hifz-e-Quran", "Advanced", "Complete memorization of the Holy Quran with memory retention techniques and regular revision sessions.", "2-3 Years", ["Memorization", "Revision", "Tarbiyah"]),
        ("Tajweed Rules", "Intermediate", "Master the articulation points (Makharij) and rules of recitation to beautify your Quran reading.", "4-6 Months", ["Makharij", "Sifaat", "Rules"]),
        ("Translation", "All Levels", "Understand the meaning of the Divine Message word-by-word to implement it in daily life.", "Ongoing", ["Tafseer", "Meanings", "Context"]),
        ("Islamic Studies", "Kids", "Essential knowledge of Salah, Duas, Seerah, and Islamic ethics for young muslims.", "Yearly", ["Salah", "Duas", "History"]),
        ("Arabic Language", "Language", "Learn conversational and Quranic Arabic to connect deeply with Islamic texts.", "1 Year", ["Grammar", "Vocabulary", "Speaking"])
    ]
    
    # Grid Layout
    for i, (col, course) in enumerate(zip([col1, col2, col3, col1, col2, col3], courses)):
        with col:
            render_course_card(course[0], course[1], course[2], course[3], course[4])
            st.markdown("<br>", unsafe_allow_html=True)

def render_home():
    col1, col2 = st.columns([1.2, 1], gap="large")
    with col1:
        st.markdown(textwrap.dedent(f"""
        <div class="fade-in" style="padding-top: 2rem;">
            <span style="color: {COLORS['gold']}; font-weight: 600; letter-spacing: 1px;">PREMIUM ONLINE EDUCATION</span>
            <h1 style="font-size: 3.5rem; font-weight: 800; line-height: 1.1; margin: 1rem 0 1.5rem 0; background: linear-gradient(135deg, {COLORS['secondary']}, {COLORS['primary']}); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                Welcome to<br>Virtual Islamic Complex
            </h1>
            <p style="font-size: 1.25rem; color: #64748B; margin-bottom: 2.5rem; line-height: 1.8;">
                Your gateway to authentic Quranic education. Join our global community of students and 
                experience the barakah of the Holy Quran from the comfort of your home.
            </p>
        </div>
        """), unsafe_allow_html=True)
        
        c1, c2 = st.columns([1, 1.5])
        with c1:
            st.markdown(f'<a href="{open_whatsapp("I want to join")}" target="_blank" style="text-decoration:none;"><button style="background:linear-gradient(135deg, {COLORS["gold"]}, #dcb858); width:100%; border:none; padding:15px; border-radius:50px; color:white; font-weight:bold; cursor:pointer; font-size:1.1rem;">Start Free Trial</button></a>', unsafe_allow_html=True)
    
    with col2:
        lottie_url = "https://assets5.lottiefiles.com/packages/lf20_5tfk33a6.json"
        lottie_json = load_lottie(lottie_url)
        if lottie_json:
            st_lottie(lottie_json, height=500)

    # === NEW CONTENT SECTION ===
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # 1. Features (Light Gradient Background)
    st.markdown(textwrap.dedent(f"""
    <div style="background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); padding: 3rem 2rem; border-radius: 30px; margin-bottom: 3rem;">
        <div style="text-align: center; margin-bottom: 3rem;">
            <h2 style="color: {COLORS['secondary']}; font-weight: 700;">Why Learn With Us?</h2>
            <p style="color: #64748B;">Expertly crafted features for the best learning experience</p>
        </div>
    """), unsafe_allow_html=True)
    
    f_col1, f_col2, f_col3 = st.columns(3, gap="medium")
    features = [
        ("🎓", "Certified Tutors", "Learn from qualified Ijazah holders selected through a rigorous process."),
        ("💻", "Interactive LMS", "Advanced classroom tools with whiteboards and screen sharing."),
        ("🌐", "Flexible Timing", "Classes available 24/7 to match your timezone and schedule.")
    ]
    
    for col, (icon, title, desc) in zip([f_col1, f_col2, f_col3], features):
        with col:
            st.markdown(textwrap.dedent(f"""
            <div style="background: white; padding: 2rem; border-radius: 20px; box-shadow: 0 4px 20px rgba(0,0,0,0.05); text-align: center; height: 100%;">
                <div style="font-size: 3rem; margin-bottom: 1rem;">{icon}</div>
                <h3 style="color: {COLORS['secondary']}; font-size: 1.2rem; margin-bottom: 0.5rem; font-weight: 700;">{title}</h3>
                <p style="color: #64748B; font-size: 0.95rem;">{desc}</p>
            </div>
            """), unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True) # Close alternating container

    # 2. How It Works (White Background)
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(textwrap.dedent(f"""
    <div style="padding: 2rem;">
        <div style="text-align: center; margin-bottom: 3rem;">
            <h2 style="color: {COLORS['secondary']}; font-weight: 700;">How It Works</h2>
            <p style="color: #64748B;">Start your Quran journey in 3 simple steps</p>
        </div>
        <div style="display: flex; justify-content: space-around; flex-wrap: wrap; gap: 2rem;">
            <div style="text-align: center; max-width: 300px;">
                <div style="background: {COLORS['primary']}; color: white; width: 50px; height: 50px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: bold; font-size: 1.2rem; margin: 0 auto 1rem auto;">1</div>
                <h3 style="color: {COLORS['secondary']}; margin-bottom: 0.5rem;">Register Online</h3>
                <p style="color: #64748B;">Fill out our simple form to create your student account.</p>
            </div>
            <div style="text-align: center; max-width: 300px;">
                <div style="background: {COLORS['primary']}; color: white; width: 50px; height: 50px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: bold; font-size: 1.2rem; margin: 0 auto 1rem auto;">2</div>
                <h3 style="color: {COLORS['secondary']}; margin-bottom: 0.5rem;">Free Trial Class</h3>
                <p style="color: #64748B;">Take a free 3-day trial to meet your tutor and assess quality.</p>
            </div>
            <div style="text-align: center; max-width: 300px;">
                <div style="background: {COLORS['primary']}; color: white; width: 50px; height: 50px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: bold; font-size: 1.2rem; margin: 0 auto 1rem auto;">3</div>
                <h3 style="color: {COLORS['secondary']}; margin-bottom: 0.5rem;">Start Learning</h3>
                <p style="color: #64748B;">Choose your schedule and begin your spiritual journey.</p>
            </div>
        </div>
        <div style="text-align: center; margin-top: 2.5rem;">
             <a href="{open_whatsapp("I want a Free Trial")}" target="_blank" style="text-decoration: none;">
                <button class="cta-pulse" style="background: {COLORS['secondary']}; color: white; border: none; padding: 1rem 2.5rem; border-radius: 50px; font-weight: 600; cursor: pointer; box-shadow: 0 4px 15px rgba(14, 53, 88, 0.3);">
                    Book Free Trial
                </button>
            </a>
        </div>
    </div>
    """), unsafe_allow_html=True)

    # 3. Testimonials (Light Gradient)
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(textwrap.dedent(f"""
    <div style="background: linear-gradient(135deg, {COLORS['islamic_green']}10, {COLORS['gold']}10); padding: 4rem 2rem; border-radius: 30px;">
        <div style="text-align: center; margin-bottom: 3rem;">
            <h2 style="color: {COLORS['secondary']}; font-weight: 700;">What Parents Say</h2>
        </div>
    """), unsafe_allow_html=True)
    
    t_col1, t_col2 = st.columns(2, gap="large")
    with t_col1:
         st.markdown(textwrap.dedent(f"""
            <div style="background: white; padding: 2rem; border-radius: 20px; border-left: 5px solid {COLORS['gold']}; box-shadow: 0 4px 15px rgba(0,0,0,0.05);">
                <div style="color: {COLORS['gold']}; font-size: 1.5rem; margin-bottom: 1rem;">★★★★★</div>
                <p style="color: #475569; font-style: italic; margin-bottom: 1rem;">"The teachers are extremely patient with my 5-year-old. He looks forward to his Quran class every day!"</p>
                <div style="font-weight: 700; color: {COLORS['secondary']};">- Sarah K., UK</div>
            </div>
         """), unsafe_allow_html=True)
    with t_col2:
         st.markdown(textwrap.dedent(f"""
            <div style="background: white; padding: 2rem; border-radius: 20px; border-left: 5px solid {COLORS['gold']}; box-shadow: 0 4px 15px rgba(0,0,0,0.05);">
                <div style="color: {COLORS['gold']}; font-size: 1.5rem; margin-bottom: 1rem;">★★★★★</div>
                <p style="color: #475569; font-style: italic; margin-bottom: 1rem;">"I completed my Tajweed course in 4 months. The methodology is very structured and effective."</p>
                <div style="font-weight: 700; color: {COLORS['secondary']};">- Ahmed M., USA</div>
            </div>
         """), unsafe_allow_html=True)
         
    st.markdown("</div>", unsafe_allow_html=True)

def render_about():
    st.markdown(textwrap.dedent(f"""
    <div style="text-align: center; margin-bottom: 3rem;">
        <h2 style="color: {COLORS['secondary']}; font-size: 2.5rem; font-weight: 700;">About Us</h2>
        <p style="color: #cbd5e1; font-size: 1.1rem;">Nurturing Young Hearts with Divine Light</p>
    </div>
    """), unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1], gap="large")
    with col1:
        st.markdown(textwrap.dedent(f"""
        <div class="custom-card" style="border-left: 5px solid {COLORS['islamic_green']}; min-height: auto;">
            <h3 style="color: {COLORS['islamic_green']}; font-size: 1.8rem; margin-bottom: 1rem;">🎯 Our Mission</h3>
            <p style="font-size: 1.05rem; line-height: 1.7; color: #475569;">
                To illuminate every home with the light of the Holy Quran. We strive to provide accessible, 
                high-quality Islamic education that empowers the next generation with divine knowledge and moral excellence.
            </p>
        </div>
        
        <div style="margin-top: 2rem;"></div>

        <div class="custom-card" style="border-left: 5px solid {COLORS['primary']}; min-height: auto;">
            <h3 style="color: {COLORS['primary']}; font-size: 1.5rem; margin-bottom: 1rem;">📜 Our Methodology</h3>
            <p style="font-size: 1.05rem; line-height: 1.7; color: #475569;">
                We combine traditional <strong>Talim</strong> (Knowledge) with <strong>Tarbiyah</strong> (Character Building). 
                Our certified scholars use modern pedagogical tools to ensure students not only memorize but understand and embody the Quran.
            </p>
        </div>
        """), unsafe_allow_html=True)
    
    with col2:
        lottie_url = "https://assets8.lottiefiles.com/packages/lf20_w51pcehl.json"
        lottie_json = load_lottie(lottie_url)
        if lottie_json:
            st_lottie(lottie_json, height=300)
        else:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, {COLORS['primary']}20, {COLORS['secondary']}20); 
                        height: 300px; border-radius: 24px; display: flex; 
                        align-items: center; justify-content: center;">
                <span style="font-size: 5rem;">📖</span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="custom-card" style="margin-top: 2rem; border-left: 5px solid {COLORS['gold']};">
        <h3 style="color: {COLORS['secondary']}; font-size: 1.5rem; margin-bottom: 1rem;">🏛️ The Virtual Complex Concept</h3>
        <p style="font-size: 1.05rem; line-height: 1.8; color: #475569;">
            Our <strong>"Virtual Complex"</strong> brings the complete Madrasa environment directly to your home. 
            Through our innovative online platform, students experience:
        </p>
        <ul style="font-size: 1.05rem; line-height: 2; color: #475569; margin-top: 1rem;">
            <li>📚 Structured curriculum following traditional Islamic teaching methods</li>
            <li>👨‍🏫 One-on-one sessions with <strong>Certified Tutors</strong> holding Ijazah</li>
            <li>📜 <strong>Official Certificates</strong> upon course completion</li>
            <li>🤝 A supportive learning community that feels like family</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

def render_why_us():
    st.markdown(textwrap.dedent(f"""
    <div style="text-align: center; margin-bottom: 3rem;">
        <h2 style="color: {COLORS['secondary']}; font-size: 2.5rem; font-weight: 700;">Why Choose Us?</h2>
        <p style="color: #64748B; font-size: 1.1rem;">Experience education that transcends boundaries</p>
    </div>
    """), unsafe_allow_html=True)
    
    features = [
        ("🌍", "Global Reach", "Join a diverse community of learners from the USA, UK, Canada, and across the globe. We bring authenticated, high-quality Quranic education directly to your home, transcending geographical boundaries."),
        ("👩‍🏫", "Female Tutors", "We provide a secure and culturally sensitive learning environment with highly qualified female instructors. This ensures complete comfort and adherence to Islamic values for our sisters and daughters."),
        ("🎯", "1-on-1 Focus", "Experience the benefits of dedicated, individual attention. Our one-on-one sessions are tailored to your unique learning pace and style, ensuring maximum retention and zero distractions."),
        ("🕐", "24/7 Schedule", "Your learning should fit your life, not the other way around. With tutors available around the clock, you can schedule classes at any time—morning, evening, or late night—that suits your busy routine.")
    ]
    
    col1, col2 = st.columns(2, gap="large")
    for i, (icon, title, desc) in enumerate(features):
        with (col1 if i % 2 == 0 else col2):
            st.markdown(textwrap.dedent(f"""
            <div class="custom-card" style="margin-bottom: 2rem;">
                <div class="card-icon">{icon}</div>
                <h3 style="color: {COLORS['secondary']}; font-weight: 700; margin-bottom: 0.5rem;">{title}</h3>
                <p style="color: #64748B; font-size: 0.95rem; line-height: 1.6;">{desc}</p>
            </div>
            """), unsafe_allow_html=True)

def render_contact():
    # 1. Header Section
    st.markdown(f"""
    <div style="background: {COLORS['light_bg']}; padding: 3rem 0; margin-bottom: 3rem; text-align: center;">
        <h1 style="color: {COLORS['secondary']}; font-size: 3rem; font-weight: 800; margin-bottom: 0.5rem;">Contact Us</h1>
        <p style="color: #64748B; font-size: 1rem;">Home / Contact</p>
    </div>
    """, unsafe_allow_html=True)

    # 2. Main Content (Split Layout)
    c1, c2 = st.columns([1, 1.2], gap="large")
    
    # LEFT COLUMN: Contact Info
    with c1:
        st.markdown(f"<h2 style='color: {COLORS['secondary']}; font-weight: 700; margin-bottom: 1rem;'>Get in Touch</h2>", unsafe_allow_html=True)
        st.markdown(f"<p style='color: #64748B; margin-bottom: 2rem; line-height: 1.6;'>Ready to transform your Quranic journey? We'd love to hear from you. Reach out to discuss your enrollment or ask any questions.</p>", unsafe_allow_html=True)
        
        # Row 1
        r1_c1, r1_c2 = st.columns([0.15, 0.85])
        with r1_c1:
             st.markdown(f"<div style='background: {COLORS['islamic_green']}; width: 40px; height: 40px; border-radius: 50%; display: flex; align-items: center; justify-content: center; color: white; margin-top: 5px;'>📍</div>", unsafe_allow_html=True)
        with r1_c2:
             st.markdown(f"<h4 style='color: {COLORS['secondary']}; margin: 0; font-weight: 700; font-size: 1.1rem;'>Our Location</h4>", unsafe_allow_html=True)
             st.markdown("<p style='color: #64748B; margin: 0; font-size: 0.95rem;'>Islamabad, Pakistan</p>", unsafe_allow_html=True)
        
        st.write("")
        
        # Row 2
        r2_c1, r2_c2 = st.columns([0.15, 0.85])
        with r2_c1:
             st.markdown(f"<div style='background: {COLORS['gold']}; width: 40px; height: 40px; border-radius: 50%; display: flex; align-items: center; justify-content: center; color: white; margin-top: 5px;'>📧</div>", unsafe_allow_html=True)
        with r2_c2:
             st.markdown(f"<h4 style='color: {COLORS['secondary']}; margin: 0; font-weight: 700; font-size: 1.1rem;'>Email Us</h4>", unsafe_allow_html=True)
             st.markdown("<p style='color: #64748B; margin: 0; font-size: 0.95rem;'>virtual.islamic.complex@gmail.com</p>", unsafe_allow_html=True)

        st.write("")
        
        # Row 3
        r3_c1, r3_c2 = st.columns([0.15, 0.85])
        with r3_c1:
             st.markdown(f"<div style='background: {COLORS['secondary']}; width: 40px; height: 40px; border-radius: 50%; display: flex; align-items: center; justify-content: center; color: white; margin-top: 5px;'>🕒</div>", unsafe_allow_html=True)
        with r3_c2:
             st.markdown(f"<h4 style='color: {COLORS['secondary']}; margin: 0; font-weight: 700; font-size: 1.1rem;'>Business Hours</h4>", unsafe_allow_html=True)
             st.markdown("<p style='color: #64748B; margin: 0; font-size: 0.95rem;'>Mon - Fri: 9:00 AM - 6:00 PM</p>", unsafe_allow_html=True)

        st.markdown(f"<h3 style='color: {COLORS['secondary']}; font-weight: 700; margin-top: 2rem; margin-bottom: 1rem;'>Follow Us</h3>", unsafe_allow_html=True)
        
        # Social Icons
        st.markdown(f"""
        <div style="display: flex; gap: 15px;">
            <a href="https://www.facebook.com/rehnumai.quran" target="_blank" style="transition: transform 0.3s; opacity: 0.8;">
                <svg xmlns="http://www.w3.org/2000/svg" width="30" height="30" viewBox="0 0 24 24" fill="{COLORS['secondary']}"><path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/></svg>
            </a>
            <a href="https://www.instagram.com/virtualislamiccomplex/" target="_blank" style="transition: transform 0.3s; opacity: 0.8;">
                 <svg xmlns="http://www.w3.org/2000/svg" width="30" height="30" viewBox="0 0 24 24" fill="{COLORS['secondary']}"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.069-4.85.069-3.204 0-3.584-.012-4.849-.069-3.229-.148-4.775-1.669-4.919-4.919-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zm0-2.163c-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 1.281-.073 1.689-.073 4.948 0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.949-.073zm0 5.838a6.162 6.162 0 1 0 0 12.324 6.162 6.162 0 0 0 0-12.324zm0 10.162a4 4 0 1 1 0-8 4 4 0 0 1 0 8zm6.406-11.845a1.44 1.44 0 1 0 0 2.881 1.44 1.44 0 0 0 0-2.881z"/></svg>
            </a>
            <a href="https://youtube.com" target="_blank" style="transition: transform 0.3s; opacity: 0.8;">
                <svg xmlns="http://www.w3.org/2000/svg" width="30" height="30" viewBox="0 0 24 24" fill="{COLORS['secondary']}"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg>
            </a>
        </div>
        """, unsafe_allow_html=True)

    # RIGHT COLUMN: Message Form
    with c2:
        st.markdown(f"""
        <div style="margin-bottom: 1rem;">
             <h3 style="color: {COLORS['secondary']}; font-weight: 700;">Send us a Message</h3>
        </div>
        """, unsafe_allow_html=True)
        
        with st.form("admission_form"):
            col1, col2 = st.columns(2)
            with col1:
                st.text_input("Full Name *", placeholder="Your Name")
            with col2:
                st.text_input("Email Address *", placeholder="your@email.com")
            
            st.text_input("Subject", placeholder="How can we help?")
            st.text_area("Message *", placeholder="Tell us about your project...", height=150)
            
            # Submit Button styled like reference
            submitted = st.form_submit_button("🚀 Send Message", use_container_width=True)
            if submitted:
                st.success("Thank you! We will respond shortly.")

    # 3. Map Section
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown(f"""
    <div style="border-radius: 20px; overflow: hidden; box-shadow: 0 10px 30px rgba(0,0,0,0.05);">
        <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d106201.21856403682!2d73.01138241640625!3d33.696144599999996!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x38dfbfd07891722f%3A0x6059515c3bdb02b6!2sIslamabad%2C%20Islamabad%20Capital%20Territory%2C%20Pakistan!5e0!3m2!1sen!2s!4v1700000000000!5m2!1sen!2s" 
        width="100%" height="400" style="border:0;" allowfullscreen="" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
    </div>
    """, unsafe_allow_html=True)

def main():
    inject_custom_css()
    
    # Floating WhatsApp
    st.markdown(f"""
    <a href="{open_whatsapp("Hello")}" class="floating-wa" target="_blank">
        <svg xmlns="http://www.w3.org/2000/svg" width="30" height="30" viewBox="0 0 24 24" fill="white"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981zm11.387-5.464c-.074-.124-.272-.198-.57-.347-.297-.149-1.758-.868-2.031-.967-.272-.099-.47-.149-.669.149-.198.297-.768.967-.941 1.165-.173.198-.347.223-.644.074-.297-.149-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.297-.347.446-.521.151-.172.2-.296.3-.495.099-.198.05-.372-.025-.521-.075-.148-.669-1.611-.916-2.206-.242-.579-.487-.501-.669-.51l-.57-.01c-.198 0-.52.074-.792.372-.272.297-1.04 1.017-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.095 3.2 5.076 4.487.709.306 1.263.489 1.694.626.712.226 1.36.194 1.872.118.571-.085 1.758-.719 2.006-1.413.248-.695.248-1.29.173-1.414z"/></svg>
    </a>
    """, unsafe_allow_html=True)
    
    # render logo
    render_logo()
        
    # Navigation
    selected = option_menu(
        menu_title=None,
        options=["Home", "Courses", "Why Us", "About Us", "Contact"],
        icons=["house", "book", "star", "info-circle", "envelope"],
        orientation="horizontal",
        styles={
            "container": {"background-color": "transparent", "box-shadow": "none"},
            "icon": {"font-size": "24px"}, 
            "nav-link": {"font-size":"22px", "color":"#64748B", "--hover-color": "#f1f5f9", "font-weight": "600"},
            "nav-link-selected": {"background-color": COLORS['primary'], "color": "white"}
        }
    )
    
    if selected == "Home":
        render_home()
    elif selected == "Courses":
        render_courses()
    elif selected == "Why Us":
        render_why_us()
    elif selected == "About Us":
        render_about()
    elif selected == "Contact":
        render_contact()
    
    render_footer_full()

if __name__ == "__main__":
    main()
