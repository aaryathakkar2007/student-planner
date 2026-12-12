import streamlit as st
st.title("smart student planner")
subjects=st.slider("number of subject",1,10,5)
hours=st.slider("daily study hours",1,8,3)
days=st.slider("days until exam",1,60,15)
total=hours*days
per_subject=total/subjects
st.metric("total study hours",total)
st.metric("hours per subject",round(per_subject,2))
st.success("happy learning")