import streamlit as st
from api import check_in

st.title("🎓 SINH VIÊN ĐIỂM DANH")

student_id = st.text_input("MSSV")
class_code = st.text_input("Mã lớp")

image = st.camera_input("Chụp khuôn mặt để điểm danh")

if st.button("Điểm danh"):
    if image:
        res = check_in(student_id, class_code, image)
        if res.status_code == 200:
            st.success(res.json().get("msg", "Điểm danh thành công"))
        else:
            st.error(res.text)
    else:
        st.warning("Vui lòng chụp ảnh")
