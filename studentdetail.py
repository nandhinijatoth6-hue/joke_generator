import streamlit as st
st.write("welcome")
#side bar Navigation
st.sidebar.title("student portal")
menu = st.sidebar.radio("Go to ",["Home","About","Contact"])
#home page
if menu == "Home":
    st.title("Home page")
    st.write("welcome to the student portal")
    st.write("check your  details and update here")
#About page
elif menu == "About":
    st.title("About student")
    st.write("Name : Nandhu")
    st.write("Branch : cse")
    st.write("year : 2nd year")
#contact page
else:
    st.title("contact")
    st.write("Email:nandhu@gmail.com")
    st.write("phone: 8978974101")
    st.balloons()
    st.snow()
        
    
