import requests
import streamlit as st

# prepare api key and api url
api_key = "L4hxPZkjfPA1mD6XX1E2cgcJxDHfOI3fYwisQUcu"
url = f"https://api.nasa.gov/planetary/apod?api_key={api_key}"

# get the request data as a dictionary
response1 = requests.get(url)
data = response1.json()

# extract the image, title, url, and explanation
ttle = data["title"]
img_url = data["url"]
exp = data["explanation"]

# download the image
image_filepath = "image.png"
response2 = requests.get(img_url)
with open(image_filepath, "wb") as file:
    file.write(response2.content)

st.title(ttle)
st.image(image_filepath)
st.write(exp)