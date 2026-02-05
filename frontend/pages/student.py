import streamlit as st
from api import check_in

st.title("🎓 SINH VIÊN ĐIỂM DANH")

st.divider()

tab1 = st.tabs(["✅ Điểm danh"])
tab1 = tab1[0]

with tab1:
    st.subheader("📸 Điểm danh bằng khuôn mặt")

    student_id = st.text_input("MSSV", placeholder="VD: 20225369")
    class_code = st.text_input("Mã lớp", placeholder="VD: 123456")

    image = st.camera_input("Chụp ảnh để điểm danh")

    if st.button("📌 Điểm danh", use_container_width=True):
        if not student_id or not class_code:
            st.warning("⚠️ Vui lòng nhập đầy đủ MSSV và mã lớp")
        elif image is None:
            st.warning("⚠️ Vui lòng chụp ảnh")
        else:
            res = check_in(student_id, class_code, image)

            if res.status_code == 200:
                st.success("🎉 Điểm danh thành công!")
                st.json(res.json())
            else:
                st.error("❌ Điểm danh thất bại")
                st.error(res.text)
        
    st.markdown("</div>", unsafe_allow_html=True)

