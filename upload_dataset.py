import pymongo
import pandas as pd
client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client["food_db"]
collection=db["food_col"]
df=pd.read_csv("food_dataset.csv")
rec=df.to_dict(orient="records")
collection.insert_many(rec)