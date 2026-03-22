import streamlit as st
import requests

# 1. ตั้งค่าหน้าเว็บ
st.set_page_config(page_title="Night Cat Gallery", page_icon="🐱🌌")

# ==========================================
# 2. ส่วนของ CSS (เวทมนตร์ตกแต่งหน้าตา)
# ==========================================
st.markdown("""
<style>
    /* 2.1 ใส่พื้นหลังเป็นท้องฟ้ายามค่ำคืนและดาวตก */
    /* ผมดึงรูปภาพสวยๆ จากอินเทอร์เน็ตมาให้เลยครับ */
    .stApp {
        background-image: url("https://images.unsplash.com/photo-1506318137071-a8e063b4cad0?q=80&w=1920");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }

    /* 2.2 ตกแต่งข้อความ Title ให้เด่นขึ้นบนพื้นหลังมืด */
    h1 {
        color: #FFFFFF !important;
        text-shadow: 2px 2px 4px #000000;
        text-align: center;
    }

    /* 2.3 ตกแต่งปุ่มสุ่มรูปแมว ให้เป็นสีแดง-ฟ้า ทูโทน */
    div.stButton > button:first-child {
        background: linear-gradient(45deg, #FF4B4B 0%, #4BFFFF 100%); /* ไล่สีแดงไปฟ้า */
        color: #000000; /* สีตัวอักษรเป็นสีดำเพื่อให้กลับมารู้เรื่อง */
        font-weight: bold;
        border: 2px solid #FFFFFF;
        border-radius: 10px; /* ขอบมนเล็กน้อยให้ดูทันสมัย */
        padding: 10px 24px;
        transition: all 0.3s ease; /* ใส่ Effect เวลากด */
        width: 100%; /* ให้ปุ่มยาวเต็มความกว้าง */
    }

    /* Effect เมื่อเอาม้าไปชี้ที่ปุ่ม (Hover) */
    div.stButton > button:first-child:hover {
        transform: scale(1.03); /* ขยายใหญ่ขึ้นนิดนึง */
        box-shadow: 0px 0px 15px rgba(255, 255, 255, 0.5); /* ใส่แสงเรืองๆ */
        color: #000000;
    }
    
    /* ตกแต่งกรอบรูปภาพ */
    .stImage img {
        border: 4px solid #FFFFFF;
        border-radius: 15px;
        box-shadow: 0px 0px 20px rgba(0,0,0,0.5);
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. ส่วนโค้ดทำงาน (Logic) เหมือนเดิม
# ==========================================
st.title("น้อนแมวที่น่ารักจากทั่วมุมโลก")

# จัดองค์ประกอบให้อยู่ตรงกลาง
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    # ปุ่มกดทูโทนที่เราแต่งไว้ใน CSS
    if st.button('ขอรูปแมวหน่อยจั้ฟ'):
        try:
            # ดึงข้อมูลจาก API
            with st.spinner('กำลังเรียกน้อนแมว...'):
                res = requests.get("https://api.thecatapi.com/v1/images/search")
                url = res.json()[0]['url']
                st.image(url, use_container_width=True)
        except:
            st.error("เกิดข้อผิดพลาดในการดึงข้อมูล")
    else:
        # ข้อความต้อนรับตอนเปิดเว็บครั้งแรก (ทำให้เด่นขึ้น)
        st.markdown("""
            <div style="background-color: rgba(255,255,255,0.2); padding: 20px; border-radius: 10px; text-align: center; color: white;">
                <h3>✨ ยินดีต้อนรับสู่จักรวาลแมวจากทั่วโลก ✨</h3>
                <p>กดปุ่มด้านบนเพื่อสุ่มแมวสุดน่ารักได้เลยจั้ฟ</p>
            </div>
            """, unsafe_allow_html=True)