
import streamlit as st
from google import genai

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

# 1. إعدادات الصفحة وعنوان الموقع
st.set_page_config(page_title="FIT CORNER", page_icon="🏋️", layout="wide")
st.title("🏋️ FIT CORNER - Smart Gym Companion")

# 2. الشريط الجانبي لبيانات المتدرب (Sidebar)
st.sidebar.header("👤 Trainee Profile")

user_name = st.sidebar.text_input("Enter Your Name:", value="Yousef").strip().title()
user_weight = st.sidebar.number_input("Enter Your Weight (kg):", min_value=30.0, max_value=250.0, value=85.0, step=0.5)
user_goal = st.sidebar.selectbox("Select Your Goal:", ["BULK", "CUT"])



st.sidebar.divider()
st.sidebar.subheader("💎 VIP AI Access")

# 1. خانة إدخال كود التفعيل
access_code = st.sidebar.text_input("Enter VIP Code to unlock AI:", type="password").strip().upper()

# 2. التحقق هل الكود موجود في القائمة السرية أم لا
valid_codes = st.secrets["VIP_CODES"]
is_vip = access_code in valid_codes

if is_vip:
    st.sidebar.success("🔓 VIP Unlocked! AI Features Active.")
else:
    st.sidebar.info("🔒 Free Mode. Contact us on WhatsApp/InstaPay to get your VIP Code!")


# 3. عرض ملخص البيانات في الصفحة الرئيسية
st.success(f"Welcome **{user_name}**! | Current Weight: **{user_weight} kg** | Goal: **{user_goal}**")
st.divider()

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🥗 Macros & Calories",
    "💪 1RM Estimator",
    "🤖 AI Workout Split",
    "🏋️ Plate Loader",
    "📝 Workout Logger"
])

with tab1:
    with tab1:
     st.subheader("🥗 Scientific Calorie & Macro Calculator")
    
    # تقسيم المدخلات في 3 أعمدة أنيقة بجانب بعضها
    col1, col2, col3 = st.columns(3)
    with col1:
        gender = st.selectbox("Gender:", ["Male (M)", "Female (F)"])
    with col2:
        age = st.number_input("Age (years):", min_value=14, max_value=80, value=22)
    with col3:
        height = st.number_input("Height (cm):", min_value=120.0, max_value=230.0, value=180.0, step=0.5)

    # المعادلات العلمية (Mifflin-St Jeor) بناءً على بيانات الشريط الجانبي والتبويب
    if gender == "Male (M)":
        bmr = (10 * user_weight) + (6.25 * height) - (5 * age) + 5
        protein = user_weight * 2
        fats = user_weight * 0.8
    else:
        bmr = (10 * user_weight) + (6.25 * height) - (5 * age) - 161
        protein = user_weight * 1.8
        fats = user_weight * 0.9

    maintenance = bmr * 1.55
    calories = maintenance + 400 if user_goal == "BULK" else maintenance - 500
    carbs = (calories - ((protein * 4) + (fats * 9))) / 4

    st.divider()
    
    # عرض النتائج في 4 بطاقات احترافية (Metrics)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("🔥 Daily Calories", f"{calories:.0f} kcal")
    m2.metric("🥩 Protein", f"{protein:.1f} g")
    m3.metric("🍚 Carbs", f"{carbs:.1f} g")
    m4.metric("🥑 Healthy Fats", f"{fats:.1f} g")

with tab2:
    with tab2:
    
     st.subheader("💪 1-Rep Max (1RM) & Warm-up Estimator")

    # تقسيم المدخلات في عمودين بجانب بعضهما
    c1, c2 = st.columns(2)
    with c1:
        lifted_weight = st.number_input("Weight Lifted (kg):", min_value=1.0, max_value=500.0, value=40.0, step=2.5)
    with c2:
        reps = st.number_input("Reps Completed:", min_value=1, max_value=30, value=4, step=1)

    # المعادلات الحسابية (نفس منطق الكود الأول)
    if reps == 1:
        one_rm = lifted_weight
    else:
        one_rm = lifted_weight * (1 + (reps / 30))

    warmup_1 = one_rm * 0.50
    warmup_2 = one_rm * 0.75

    st.divider()

    # عرض النتائج في 3 بطاقات احترافية
    res1, res2, res3 = st.columns(3)
    res1.metric("🏆 Estimated 1-Rep Max", f"{one_rm:.1f} kg")
    res2.metric("🔥 Warm-up Set 1 (50% - 10 reps)", f"{warmup_1:.1f} kg")
    res3.metric("⚡ Warm-up Set 2 (75% - 5 reps)", f"{warmup_2:.1f} kg")

with tab3:
    with tab3:
     st.subheader("🤖 AI Coach: Workout & Egyptian Diet Generator (VIP)")

    if not is_vip:
        st.warning("🔒 **This AI Coach feature is locked for VIP members only!**")
        st.markdown("""
        ### 💎 Choose Your VIP Subscription Plan:
        * **⚡ Weekly Trial (7 Days):** **35 EGP**
        * **🔥 Monthly Plan (30 Days):** **100 EGP** *(Most Popular)*
        * **👑 Yearly Plan (365 Days):** **800 EGP** *(Save 400 EGP!)*

        ---
        ### How to Activate:
        1. Transfer your chosen plan amount via **Vodafone Cash / Mobile Wallet / InstaPay (to Wallet)** on: `01146479860`
        2. Click the green button below to send the payment screenshot on WhatsApp:
        """)
        st.link_button("📲 Send Screenshot on WhatsApp", "https://wa.me201146479860")
        st.markdown("3. Receive your instant **VIP Access Code** and enter it in the left sidebar!")
    else:
        col_ai1, col_ai2 = st.columns(2)
        with col_ai1:
            days = st.selectbox("Training Days per Week:", [3, 4, 5])
        with col_ai2:
            plan_type = st.selectbox("What do you want AI to generate?", ["Workout Split Only", "Egyptian Diet Plan Only", "Both (Complete Workout + Diet)"])

        if st.button("Generate My VIP Plan 🚀"):
            with st.spinner("AI Coach is building your custom plan..."):
                try:
                    if plan_type == "Workout Split Only":
                        prompt = f"Create a professional {days}-day gym workout split for {user_name}, weight {user_weight}kg, goal {user_goal}. List exercises with sets and reps."
                    elif plan_type == "Egyptian Diet Plan Only":
                        prompt = f"Create a realistic, budget-friendly daily Egyptian gym diet plan (using Egyptian foods like eggs, fava beans/foul, chicken breast, rice, oats, cottage cheese/areesh) for {user_name}, weight {user_weight}kg, goal {user_goal}. Include approximate calories and protein."
                    else:
                        prompt = f"Create a complete fitness package for {user_name} (weight {user_weight}kg, goal {user_goal}): 1) A structured {days}-day gym workout split with sets/reps. 2) A budget-friendly daily Egyptian gym diet plan (eggs, foul, chicken, rice, areesh cheese) tailored for {user_goal}."

                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt,
                    )
                    st.success("✅ Generated by Gemini AI (VIP Mode)")
                    st.markdown(response.text)
                except Exception:
                    st.error("⚠️ Connection error. Please check your internet and try again.")

with tab4:
    st.subheader("🏋️ Smart Plate Loader Calculator")

    # 1. اختيار نوع البار أو الجهاز
    bar_type = st.selectbox(
        "Select Equipment / Bar Type:",
        [
            "Olympic Bar (20 kg)",
            "EZ Curl Bar (10 kg)",
            "Machine / Unknown Weight (Plates Only)",
            "Custom Bar Weight"
        ]
    )

    # 2. تحديد وزن البار وطريقة السؤال حسب الاختيار
    col_b1, col_b2 = st.columns(2)
    with col_b1:
        if bar_type == "Olympic Bar (20 kg)":
            bar_weight = 20.0
            st.info(f"Bar Weight: **{bar_weight} kg**")
        elif bar_type == "EZ Curl Bar (10 kg)":
            bar_weight = 10.0
            st.info(f"Bar Weight: **{bar_weight} kg**")
        elif bar_type == "Machine / Unknown Weight (Plates Only)":
            bar_weight = 0.0
            st.info("Mode: **Plates Only (0 kg bar)**")
        else:
            bar_weight = st.number_input("Enter Custom Bar Weight (kg):", min_value=0.0, max_value=50.0, value=15.0, step=0.5)

    with col_b2:
        if bar_type == "Machine / Unknown Weight (Plates Only)":
            target_weight = st.number_input("Total Weight of PLATES to Add (kg):", min_value=0.0, max_value=600.0, value=160.0, step=2.5)
        else:
            target_weight = st.number_input("Target Total Weight INCLUDING Bar (kg):", min_value=bar_weight, max_value=600.0, value=100.0, step=2.5)

    # 3. الحسابات الرياضية (نفس منطق // و %)
    side_weight = (target_weight - bar_weight) / 2

    plates_20 = int(side_weight // 20)
    rem = side_weight % 20

    plates_10 = int(rem // 10)
    rem = rem % 10

    plates_5 = int(rem // 5)
    rem = rem % 5

    plates_2_5 = int(rem // 2.5)
    rem = rem % 2.5

    st.divider()
    st.write(f"### Load **EACH SIDE** with ({side_weight:.1f} kg per side):")

    # 4. عرض النتيجة في 4 بطاقات أنيقة
    p1, p2, p3, p4 = st.columns(4)
    p1.metric("20 kg Plates", f"{plates_20}x")
    p2.metric("10 kg Plates", f"{plates_10}x")
    p3.metric("5 kg Plates", f"{plates_5}x")
    p4.metric("2.5 kg Plates", f"{plates_2_5}x")

    if rem > 0:
        st.warning(f"⚠️ Remaining micro-weight per side: **{rem:.2f} kg**")

with tab5:
    st.subheader("📝 Live Workout & Volume Logger")

    # 1. تهيئة ذاكرة الجلسة لحفظ القوائم (بديل القوائم الفارغة خارج حلقة while)
    if "workout_names" not in st.session_state:
        st.session_state.workout_names = []
    if "workout_volumes" not in st.session_state:
        st.session_state.workout_volumes = []

    # 2. خانات إدخال التمرين الجديد
    ex_name = st.text_input("Exercise Name (e.g., Shoulder Press, Leg Press):").strip()

    c_w, c_s, c_r = st.columns(3)
    with c_w:
        ex_weight = st.number_input("Weight (kg):", min_value=0.0, max_value=500.0, value=40.0, step=2.5)
    with c_s:
        ex_sets = st.number_input("Sets:", min_value=1, max_value=20, value=3, step=1)
    with c_r:
        ex_reps = st.number_input("Reps per set:", min_value=1, max_value=100, value=10, step=1)

    # 3. أزرار الإضافة والمسح
    btn_add, btn_clear = st.columns([2, 1])
    with btn_add:
        if st.button("➕ Add Exercise to Session"):
            if len(ex_name) < 3:
                st.error("❌ Please enter a valid exercise name (at least 3 letters).")
            else:
                # محاولة التحقق بالذكاء الاصطناعي (مع دعم العمل بدون نت)
                try:
                    check_prompt = f"Is '{ex_name}' a real gym exercise? Reply ONLY with the clean English exercise name if YES, or ONLY 'INVALID' if NO."
                    ai_check = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=check_prompt,
                    )
                    verified_name = ai_check.text.strip()
                except Exception:
                    # في حالة عدم وجود إنترنت، نستخدم الاسم المنسق مباشرة
                    verified_name = ex_name.title()

                if verified_name == "INVALID":
                    st.error(f"❌ '{ex_name}' is not a recognized gym exercise!")
                else:
                    volume = ex_weight * ex_sets * ex_reps
                    st.session_state.workout_names.append(verified_name)
                    st.session_state.workout_volumes.append(volume)
                    st.success(f"✅ Added **{verified_name}** ({volume:.1f} kg volume)")

    with btn_clear:
        if st.button("🗑️ Clear Session"):
            st.session_state.workout_names = []
            st.session_state.workout_volumes = []
            st.rerun()

    st.divider()

    # 4. عرض ملخص التمرينة والإحصائيات
    if len(st.session_state.workout_names) > 0:
        st.write(f"### 📊 Workout Summary for **{user_name}**")
        for i in range(len(st.session_state.workout_names)):
            st.write(f"**{i + 1}. {st.session_state.workout_names[i]}** — `{st.session_state.workout_volumes[i]:.1f} kg`")

        st.divider()
        s1, s2, s3 = st.columns(3)
        s1.metric("🏋️ Total Exercises", f"{len(st.session_state.workout_names)}")
        s2.metric("🔥 Total Session Volume", f"{sum(st.session_state.workout_volumes):.1f} kg")
        s3.metric("🏆 Highest Exercise Volume", f"{max(st.session_state.workout_volumes):.1f} kg")
    else:
        st.info("No exercises logged yet. Add your first set above!")
