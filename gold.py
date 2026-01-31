import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import zoom

# إعدادات واجهة المستخدم
st.set_page_config(page_title="DeepSight AI - Geophysical Training", layout="wide")

def run_geophysical_simulation(grid_size, iron_val, gold_val):
    # 1. توليد بيانات الأرض مع الضجيج الطبيعي
    raw_data = np.random.normal(0, 3, (grid_size, grid_size))
    
    # 2. زراعة الأهداف بناءً على مدخلات المستخدم
    # هدف حديدي (إشارة موجبة)
    raw_data[4:7, 4:7] += iron_val 
    # هدف ذهب/فراغ (إشارة سالبة)
    raw_data[12:15, 12:15] -= gold_val

    # 3. المعالجة الرقمية لتنعيم الصورة (Interpolation)
    smooth_data = zoom(raw_data, 5, order=3)
    
    # 4. بناء الرسم ثلاثي الأبعاد
    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_subplot(111, projection='3d')
    x = np.linspace(0, grid_size, smooth_data.shape[1])
    y = np.linspace(0, grid_size, smooth_data.shape[0])
    X, Y = np.meshgrid(x, y)
    
    # استخدام ألوان 'jet' للتمييز البصري الواضح
    surf = ax.plot_surface(X, Y, smooth_data, cmap='jet', linewidth=0, antialiased=False)
    ax.set_zlabel("Intensity (nT)")
    
    # إضافة مسميات توضيحية داخل الرسم
    ax.text(5, 5, iron_val + 20, "Iron Target", color='red', fontweight='bold')
    ax.text(13, 13, -gold_val - 20, "Gold/Void", color='blue', fontweight='bold')
    
    return fig, np.max(raw_data), np.min(raw_data)

# --- تصميم واجهة Streamlit ---
st.title("🏗️ DeepSight: المحاكي الجيوفيزيائي للتدريب الميداني")
st.write("استخدم أدوات التحكم الجانبية لضبط معايير المسح وفحص الأهداف المدفونة.")

with st.sidebar:
    st.header("⚙️ إعدادات المحاكاة")
    size = st.slider("مساحة منطقة المسح", 10, 50, 20)
    iron_input = st.number_input("قوة إشارة المعدن (Iron)", 50, 500, 200)
    gold_input = st.number_input("قوة إشارة الفراغ/الذهب", 50, 500, 120)
    start_scan = st.button("🚀 تشغيل المسح الذكي")

if start_scan:
    col1, col2 = st.columns([2, 1])
    
    fig, max_v, min_v = run_geophysical_simulation(size, iron_input, gold_input)
    
    with col1:
        st.subheader("📊 الخريطة الجيوفيزيائية ثلاثية الأبعاد")
        st.pyplot(fig) # عرض الرسم داخل المتصفح
    
    with col2:
        st.subheader("📑 تقرير المحلل الذكي")
        st.metric("أعلى قيمة (شذوذ موجب)", f"{max_v:.1f} nT")
        st.metric("أقل قيمة (شذوذ سالب)", f"{min_v:.1f} nT")
        
        # خوارزمية تحليل الاحتمالات
        if max_v > 180:
            st.error("⚠️ اكتشاف هدف حديدي ضخم (Ferrous Metal).")
        if abs(min_v) > 100:
            st.success("💎 اكتشاف شذوذ نوعي: احتمالية ذهب أو فراغ (Non-Ferrous).")
        
        st.info("ملاحظة تعليمية: اللون الأحمر يمثل الأجسام الممغنطة، بينما يمثل الأزرق الفراغات أو المعادن غير المغناطيسية.")
