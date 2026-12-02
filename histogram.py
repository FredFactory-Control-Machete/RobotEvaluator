import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import streamlit as st
#be called by app

#read the data

#crete graphs from the data and display them in the app

#Grps conntinue to show(app.py)
def graph(df, title):#title of the colum

    ax = df["score"].plot.hist(bins=10, edgecolor="black")
    ax.set_xlabel(f"{title}")
    ax.set_ylabel("Number of Robots")

    return st.pyplot(ax.figure)




