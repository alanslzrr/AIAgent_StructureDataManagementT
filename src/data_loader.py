import os
import pymongo
import streamlit as st

@st.cache_resource
def setup_mongodb():
    uri = os.environ["MONGODB_URI"]
    client = pymongo.MongoClient(uri)
    db = client["calibration_database"]
    collection = db["calibration_data"]
    return collection