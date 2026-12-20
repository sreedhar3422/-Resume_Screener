import streamlit as st
if 'selected_list' not in st.session_state:
    st.session_state.selected_list=[]
def check(exp,skills):
    if exp > 1 and 'python' in skills.lower():
        return "Selected"
    else:
        return "Rejected"
st.title("Resume Screener App")
name = st.text_input("Enter name")
exp = st.number_input("Enter experience", min_value=0, max_value=50)
skills=st.text_input("Enter your skills")
if st.button("Check"):
    result = check(exp,skills)
    st.write(name, result)
    if result == "Selected":
        st.success("Selected!")
        st.session_state.selected_list.append({'Name':name,'Experience':exp,'skills':skills})
    else:
        st.error("Rejected")
st.subheader('Selected Candidates List')
st.table(st.session_state.selected_list)
