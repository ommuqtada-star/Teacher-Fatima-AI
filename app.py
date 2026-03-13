import streamlit as st
import google.generativeai as genai

# إعداد الصفحة
st.set_page_config(page_title="مساعد الأستاذة فاطمة الذكي", layout="centered")

# الربط بالمفتاح (قومي بلصق مفتاحك هنا)
genai.configure(api_key="AIzaSyCiqWqvnHzTyjhnjquLYYzjLshzonjcJxc")

# واجهة التطبيق
st.title("🤖 مساعد الفصل الذكي")
st.subheader("برمجة الأستاذة فاطمة العلوي")

if "messages" not in st.session_state:
    st.session_state.messages = []

# عرض المحادثة
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# استقبال أسئلة الطلاب
if prompt := st.chat_input("اسألني أي سؤال عن درس اليوم..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # رد الذكاء الاصطناعي
    with st.chat_message("assistant"):
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(prompt)
        st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})
