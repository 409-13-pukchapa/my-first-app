import time
import streamlit as st

st.set_page_config(page_title="เกมเติมศัพท์จับเวลา", page_icon="⏱️")

st.title("⏱️ เกมเติมศัพท์จับเวลา")

# 1. กำหนดค่าเริ่มต้นใน session_state
defaults = {
    "ans1": "",
    "ans2": "",
    "ans3": "",
    "ans4": "",
    "is_ended": False,
    "game_started": False,
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# 📌 ฟังก์ชันเริ่มเกมใหม่
def reset_game():
    st.session_state.ans1 = ""
    st.session_state.ans2 = ""
    st.session_state.ans3 = ""
    st.session_state.ans4 = ""
    st.session_state.start = time.time()
    st.session_state.is_ended = False
    st.session_state.game_started = True


# 📌 Dialog แสดงผลลัพธ์
@st.dialog("📊 สรุปผลการเล่นเกม")
def show_result_dialog(ans1, ans2, ans3, ans4):
    st.balloons()
    score = 0
    answers = [
        ("ข้อ 1", ans1.strip().lower(), "apple"),
        ("ข้อ 2", ans2.strip().lower(), "fish"),
        ("ข้อ 3", ans3.strip().lower(), "dog"),
        ("ข้อ 4", ans4.strip().lower(), "banana"),
    ]

    for label, u_ans, correct_ans in answers:
        if u_ans == correct_ans:
            st.success(f"✅ {label}: ถูกต้อง")
            score += 1
        else:
            st.error(f"❌ {label}: ยังไม่ถูกต้อง (คุณตอบ '{u_ans}')")

    st.info(f"🏆 ได้คะแนนรวม: {score} / 4 คะแนน")

    if score == 4:
        st.success("🎉 You win!")
    else:
        st.error("💀 You lose!")


# ----------------------------------------------------
# 1. ปุ่มเริ่มเล่นเกม
# ----------------------------------------------------
st.button("🎮 เริ่มเล่นเกม / รีเซ็ต", on_click=reset_game)

# 2. การจัดการเวลาและการนับถอยหลัง
if st.session_state.game_started and not st.session_state.is_ended:
    elapsed = time.time() - st.session_state.start
    time_left = max(0, int(30 - elapsed))

    if time_left > 0:
        st.error(f"⏳ เหลือเวลา: {time_left} วินาที")
    else:
        st.session_state.is_ended = True
        st.rerun()

st.divider()

# 3. ช่องรับคำตอบ (ผูกกับ key ใน session_state โดยตรง)
ans1 = st.text_input(
    "ข้อ 1: An `a _ _ l e` a day keeps the doctor away. 🍎",
    key="ans1",
    disabled=not st.session_state.game_started or st.session_state.is_ended,
)
ans2 = st.text_input(
    "ข้อ 2: Cats love to eat `f _ s h`. 🐟",
    key="ans2",
    disabled=not st.session_state.game_started or st.session_state.is_ended,
)
ans3 = st.text_input(
    "ข้อ 3: A `d _ g` is man's best friend. 🐶",
    key="ans3",
    disabled=not st.session_state.game_started or st.session_state.is_ended,
)
ans4 = st.text_input(
    "ข้อ 4: Monkeys love to eat `b _ n _ n a`. 🍌",
    key="ans4",
    disabled=not st.session_state.game_started or st.session_state.is_ended,
)

# 4. ปุ่มส่งคำตอบและการรีเฟรชหน้าจอ
if st.session_state.game_started and not st.session_state.is_ended:
    if st.button("📥 ส่งคำตอบ", type="primary"):
        st.session_state.is_ended = True
        st.rerun()

    # ลูปรีเฟรชเฉพาะตอนที่เกมยังดำเนินอยู่
    time.sleep(1)
    st.rerun()

# 5. แสดง Dialog ผลลัพธ์เมื่อเกมจบ
if st.session_state.is_ended:
    show_result_dialog(
        st.session_state.ans1,
        st.session_state.ans2,
        st.session_state.ans3,
        st.session_state.ans4,
    )

st.divider()
st.caption("จัดทำโดย: นางสาวภัคชาภา ฉลาดวงศ์ เลขที่ 13 ม.4/9")
