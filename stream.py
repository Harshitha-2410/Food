import streamlit as st
import pymongo
import requests

client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client["food_db"]
collection1=db["users"]
collection2=db["prediction"]
collection3=db["Admin"]

st.title("Food Predictor")
sel=st.sidebar.selectbox("Page Navigator",["Registration Page","Prediction Page","Admin page"])
if (sel=="Registration Page"):
    st.write("Register now")
    name=st.text_input("Username")
    pas=st.text_input("Password",type="password")
    btn=st.button("Register")
    if btn:
        if name!="" and pas!="":
            d=collection1.find_one({"username":name})
            if d:
                st.write("Already exists")
            else:
                collection1.insert_one({
                "Username":name,
                "Password": pas
                })
            st.write("registration successful")
        else:
            st.write("Enter proper username and password")

elif(sel=="Prediction Page"):
    st.header("Login")
    name=st.text_input("User name")
    psd=st.text_input("Password:",type="password")
    if name!=""  and psd!="":
        if (collection1.find_one({"Username":name,"Password":psd})is not None):
            st.header(f"hi {name} Predict your food ")
            md=st.selectbox("mood:",["happy","sad","neutral","bored","energetic","stressed","excited","tired","angry"])
            time=st.selectbox("time_of_day:",["breakfast","dinner","lunch","evening"])
            hungry=st.checkbox("Are you Hungry")
            spicy=st.checkbox("prefers spicy")
            diet=st.selectbox("choose your diet:",["veg","non-veg","vegan"])

            if(st.button("Predict food")):
                data={
                    "mood":md,
                    "time_of_day":time,
                    "is_hungry":hungry,
                    "prefers_spicy":spicy,
                    "diet":diet
                }
                res=requests.post("http://127.0.0.1:8000/prd",json=data)
                prd=res.json()
                st.write("Predicted Food:",prd["Predicted_food"])
                collection2.insert_one({
                    "Username": name,
                    "Password": psd,
                    "Predicted Food":prd["Predicted_food"]
                })


elif sel == "Admin Page":
    st.header("Admin Registration")
    name =st.text_input("Username")
    pas =st.text_input("Password")
    btn = st.button("Register")
    if btn:
        if name =="Harshitha D"  and pas == "Admin":
            # existing_user = collection3.find_one({"Username": name})
            # if existing_user:
            #     st.warning("Username already exists! Please choose a different one.")
            # else:
            collection3.insert_one({
                "Username": name,
                "Password": pas 
            })
            if (collection1.find_one({"Username":name,"Password":pas})is not None):
                st.write(collection2.find())
        else:
            st.error("Please enter both username and password.")



