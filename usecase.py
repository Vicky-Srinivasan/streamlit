import streamlit as st 

import pandas as pd 

import matplotlib.pyplot as plt 

# Sample data 

data = {'Subject': ['Math', 'English', 'Science'], 'Marks': [80, 70, 90]} 

df = pd.DataFrame(data) 

 

col1, col2 = st.columns([2, 1]) 

 

with col1: 

 st.subheader("Performance Chart") 

 fig, ax = plt.subplots() 

 ax.bar(df['Subject'], df['Marks'], color='green') 

 st.pyplot(fig) 

 

with col2: 

 st.subheader("Filters") 

 st.multiselect("Choose Subjects", options=df['Subject']) 