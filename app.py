import streamlit as st
import pandas as pd 
import numpy as np

st.title ("MY FIRST STREAMLIT APP")
st.write(":streamlit: hello sanika ")
#st.write(":100: hello sanika")
#st.write("Hello Sanika")
st.text("Lets Start")

name=st.text_input("Enter Name:")
if st.button("Greet"):
    st.success(f"Hello,{name}")


#creating charts using pandas and numpy
df = pd.DataFrame(np.random.randn(10, 2), columns=['A', 'B'])
st.line_chart(df)
st.bar_chart(df)

#Sidebar,image &Video
st.sidebar.title("Navigation")
st.image("C:\\Users\\sanik\\OneDrive\\Desktop\\ai.img")
st.video("https://youtu.be/0-FUhQKe-eU?si=D1b7HAjfz-xyQ8wD")

#upload csv file
upload_csv=st.file_uploader("upload a csv file",type='csv')
if upload_csv:
    df=pd.read_csv(upload_csv)
    st.dataframe(df)

    #text and markdon formatting
    st.header("this is a header")
    st.subheader("this is subheader")
    st.markdown("**Bold**, *Italic*,'code'[Link](http://streamlit.io)")
    st.code("for i in range(5): print(i)",language="python")

    #Input components  is streamlit 
st.text_input("What's your name?")
st.text_area("write something...")
st.number_input("pick a number",min_value=0,max_value=100)
st.slider("Choose a range",0,100)
st.selectbox("select a fruit",["Apple", "Banana", "Mango"])
st.multiselect("Choose toppings ", ["Cheese", "Tomato", "Olives"])
st.radio("Pick one",["Option=A", "Option= B"])
st.checkbox("I aggree to this item")