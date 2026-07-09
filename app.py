# import streamlit as st

# from src.screens.home_screen import home_screen
# from src.screens.student_screen import student_screen
# from src.screens.teacher_screen import teacher_screen

# def main():
    
#     if 'login' not in st.session_state:
#         st.session_state['login'] = None
    
#     match st.session_state['login']:
#         case 'teacher':
#             teacher_screen()
#         case 'student':
#             student_screen()
            
#         case None:
#             home_screen()
        
        
# main()  

import streamlit as st
import traceback

from src.screens.home_screen import home_screen
from src.screens.student_screen import student_screen
from src.screens.teacher_screen import teacher_screen


def main():
    st.set_page_config(
        page_title="SnapClass - Making Attendance Faster using AI",
        page_icon="https://i.ibb.co/YTYGn5qV/logo.png",
    )
    try:
        if "login" not in st.session_state:
            st.session_state["login"] = None

        if st.session_state["login"] == "student":
            student_screen()

        elif st.session_state["login"] == "teacher":
            teacher_screen()

        else:
            home_screen()

    except Exception:
        st.exception(traceback.format_exc())


main()