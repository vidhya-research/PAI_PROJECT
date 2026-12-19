import random
import time
from datetime import datetime
import matplotlib.pyplot as plt
from PIL import Image
from collections import Counter
import numpy as np
import streamlit as st

if "fig" not in st.session_state:
    st.session_state.fig = None
    
box = st.container(width=700,height=450)
placeholder = box.empty()

# function to simulate coin flips with probability of heads = p
def coin_flip(p):
  r_no = random.random()
  if r_no < p: # head
    return 1
  else: # tail
    return 0

# function to count the no. of flips until first head with probability of heads = p
def no_of_flips(p):
  count = 0
  outcome = coin_flip(p)
  while outcome != 1:
    count += 1
    outcome = coin_flip(p)
  return count

# function to Generate the Poisson Fish
def generate(lam, time_window):
  p = 0.001 * lam
  i = 0

  img = plt.imread("./nemo_fish.png")
  bg_img = plt.imread("./coral reef bg.jpg")
  fig,ax = plt.subplots(figsize=(7,4),dpi=100)
  fig.figimage(bg_img, xo=0, yo=0, alpha=1, zorder=-1,resize=True)
  
  ax.set_xlim(0, 70)
  ax.set_ylim(0, 40)
  ax.axis('off')

  height = 5
  width = 7
  im = ax.imshow(img, extent=[0, width, 0, height])

  cumulative_time = 0
  cum_time_lst = []
  while (cumulative_time < time_window):
    count = no_of_flips(p)
    time1 = count * 0.001 # time in seconds
    cumulative_time += time1
    cum_time_lst.append(cumulative_time)
    time.sleep(time1)

    #clear_output(wait=True)
    x = random.randint(0 + int(width/2),70 - int(width/2))
    y = random.randint(0 + int(height/2),40 - int(height/2))
    x_min = x - width/2
    x_max = x + width/2
    y_min = y - height/2
    y_max = y + height/2
    im.set_extent([x_min, x_max, y_min, y_max])
    #display(fig)
    #placeholder.pyplot(fig,dpi=fig.dpi, bbox_inches="tight") 
    placeholder.pyplot(fig,dpi=fig.dpi)
  #clear_output(wait=True)  # Clear the previous frame smoothly
  return cum_time_lst

# Nemo Fish downloaded from https://www.deviantart.com/spongebobothershows1/art/Nemo-Transparent-PNG-3-%28Finding-Nemo%29-1159959323
# Nemo Coral Reef Background downloaded from https://au.pinterest.com/pin/20547742046383726/

# Function to generate the counts using histogram
def histo(cum_time_lst,time_window):
  fig, ax = plt.subplots()
  no_of_bins = int(cum_time_lst[-1] + 1)
  if no_of_bins > time_window:
      no_of_bins = time_window
  #st.write(no_of_bins)
  n = ax.hist(cum_time_lst, bins=range(0,no_of_bins+1), color="skyblue", edgecolor="black")[0].tolist()
  n = [int(i) for i in n]
  ax.set_ylabel("No. of fishes generated in the 1 second time interval")
  ax.set_xlabel("Time in seconds")
  st.container()
  st.pyplot(fig)
  pmf(n,no_of_bins)

# Function to display the Probability Mass Function of the Poisson Random Variable
def pmf(n,time_interval):
  counts_of_values = Counter(n)
  #st.write(type(n))
  x_values = list(range(min(n), max(n) + 1))
  y_counts = [counts_of_values[x]/time_interval for x in x_values]

  fig, ax = plt.subplots(figsize=(7,4))
  ax.bar(x_values, y_counts, width = 0.5, edgecolor="black")
  ax.set_xticks(x_values)
  ax.set_xlabel("No. of fishes in 1 second")
  ax.set_ylabel("Probability")
  #st.session_state.fig = fig
  #plt.show()
  #placeholder.pyplot(st.session_state.fig) 
  #return st.session_state.fig 
  st.container()
  st.pyplot(fig)

# function to Validate the "Generate the Poisson Fish"
def validate(lam):
  time_window = 10
  p = 0.001 * lam
  i = 0
  sum = datetime.now()
  sum = sum - sum
  print (sum)
  while (i < time_window):
    count = no_of_flips(p)
    time1 = count * 0.001 # time in seconds
    print(f"No. of flips = {count}")
    print(f"Required Time = {time1}")
    start = datetime.now()
    print(f"Start Time = {start}")
    time.sleep(time1)
    end = datetime.now()
    print(f"End Time = {end}")
    difference = end - start
    print (f"Generated Time = {difference}")
    i+=1
    sum += difference
  average = sum / time_window
  print (f"Average = {average}")
