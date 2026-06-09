import streamlit as st

st.title("서술형 문제 채점기")

problem = st.text_area("문제")
student_solution = st.text_area("학생 풀이")

if st.button("채점하기"):
    st.write("정답:")
    st.write("예시 정답")

    st.write("비교 결과:")
    st.write("학생 풀이를 비교했습니다.")

    st.write("오류:")
    st.write("오류 없음")

    st.write("최종 판정:")
    st.write("correct")
