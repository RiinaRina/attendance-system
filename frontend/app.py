import streamlit as st
from api import login, register_admin, get_me

st.set_page_config(
    page_title="AI Face Attendance",
    layout="centered"
)

# -------- SESSION --------
if "token" not in st.session_state:
    st.session_state.token = None
    st.session_state.role = None

st.title("🎓 AI Face Attendance System")

# ================== CHƯA LOGIN ==================
if not st.session_state.token:
    tab1, tab2 = st.tabs(["🔐 Đăng nhập", "👨‍💼 Đăng ký Admin"])

    # ---------- LOGIN ----------
    with tab1:
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Đăng nhập"):
            res = login(username, password)
            if res.status_code == 200:
                token = res.json()["access_token"]
                st.session_state.token = token

                me = get_me(token)
                if me.status_code == 200:
                    st.session_state.role = me.json()["role"]
                else:
                    st.error("Không lấy được thông tin người dùng")
                    st.stop()

                st.success("Đăng nhập thành công")
                st.rerun()

            else:
                st.error("Sai tài khoản hoặc mật khẩu")

    # ---------- REGISTER ADMIN ----------
    with tab2:
        au = st.text_input("Admin username")
        ap = st.text_input("Admin password", type="password")

        if st.button("Tạo Admin"):
            res = register_admin(au, ap)
            if res.status_code == 200:
                st.success("Tạo admin thành công, quay lại đăng nhập")
            else:
                st.error(res.text)

# ================== ĐÃ LOGIN ==================
else:
    st.sidebar.success("Đã đăng nhập")
    st.sidebar.write(f"Role: **{st.session_state.role}**")

    if st.sidebar.button("🚪 Đăng xuất"):
        st.session_state.token = None
        st.session_state.role = None
        st.rerun()


    st.info("👉 Chọn chức năng ở menu bên trái")

    # ---------- ROLE ROUTING ----------
    #if st.session_state.role == "admin":
    #    from pages import admin
    #    admin.run(st, st.session_state.token)

    #elif st.session_state.role == "lecturer":
    #    from pages import lecturer
    #    lecturer.run(st, st.session_state.token)

    #elif st.session_state.role == "student":
    #    from pages import student
    #    student.run(st)

    #else:
    #    st.error("Role không hợp lệ")
