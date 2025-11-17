from fastapi import FastAPI
from pydantic import BaseModel
import requests, os

app=FastAPI()

API_URL='https://restcountries.com/v3.1/all'
SELECTED_API_URL='https://restcountries.com/v3.1/name'

params = {
    "fields": "name,capital,region,subregion,population,flags,currencies,languages"
}
res = requests.get(API_URL, params=params)
data = res.json()

class Tweet(BaseModel):
    text: str

@app.get("/")
def home():
    return None

@app.get("/countries_data")
def countries_data():
    lst=[]
    for index,i in enumerate(data):
        lst.append([data[index]["name"]["common"]])
    return lst
@app.post('/selected_country')
def selected_country(country):
    selected_resp=SELECTED_API_URL+'/'+country
    select_data=requests.get(selected_resp).json()
    return select_data

