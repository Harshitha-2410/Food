from fastapi import FastAPI
import numpy as np
from pydantic import BaseModel
import joblib
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from typing import Literal

ml=joblib.load("food_model.pkl")
label=joblib.load("label_encoders.pkl")

class inp_data(BaseModel):
    mood:Literal["happy","sad","neutral","bored","energetic","stressed","excited","tired","angry"]
    time_of_day:Literal["breakfast","dinner","lunch","evening"]
    is_hungry:int
    prefers_spicy:int
    diet:Literal["veg","non-veg","vegan"] 

app=FastAPI()
@app.get("/")
def root_data():
    return {"message":"Welcome"}

@app.post("/prd")
def pred(data:inp_data):
    inp=pd.DataFrame([data.dict()])
    encode_lab=["mood","time_of_day","diet"]
    for col in encode_lab:
        inp[col]=label[col].transform(inp[col])
    res=ml.predict(inp)
    return {"Predicted_food":label["food_prediction"].inverse_transform([res])[0]}
