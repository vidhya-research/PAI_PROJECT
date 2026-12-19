# This Poisson Fish Simulation is inspired by the Poisson Rain Simulation
# in Probability for AI Course Home Page by Prof. Chris with the original idea by Kelly Cochran.
# There is a whole forum post where Kelly and others had the patience to explain well in detail
# regarding the Simulation. Those explanations are what makes this project. Thank You for your time.

import streamlit as st
from helper_functions import *

if "clicked" not in st.session_state:
    st.session_state.clicked = False

def handle_submit():
    st.session_state.clicked = True

def handle_revisit():
    st.session_state.clicked = False

if st.session_state.clicked == False:
    with st.form("my_form",enter_to_submit = False):
        lam = st.number_input("Enter lambda value for Poisson (Average number of fishes in one second):", placeholder="Type a whole number...",value=1,key="st_lam",min_value=1,max_value=50,step=1)
        time_window = st.number_input("Enter a time window (in seconds) to generate the data. The more the merrier.", placeholder="Type a whole number...",value=60,key="st_time_window",min_value =1,max_value=120,step=1)
        #lam = int(input("Enter lambda value for Poisson (Average number of fishes in one second):"))
        #validate(lam) # For checking the values
        submitted = st.form_submit_button("Submit",on_click=handle_submit)
else:
    cum_time_lst = generate(int(st.session_state.st_lam), int(st.session_state.st_time_window))
    histo(cum_time_lst, st.session_state.st_time_window)
    #print(cum_time_lst)
    #placeholder = st.empty()
    #placeholder.pyplot(st.session_state.fig)
    st.write("Hope you had a fun time at the aquarium.")
    st.button("Revisit the aquarium!",on_click=handle_revisit)
