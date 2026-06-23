import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from flask import Flask,request
import pickle
from sklearn.linear_model import LogisticRegression

app = Flask(__name__)

@app.route("/train")
def train():
    df = pd.read_excel("D:\\ALL  Data\\False Alarm Cases.xlsx",usecols='B:H')
    x = df.drop('Spuriosity Index(0/1)', axis=1)
    y = df['Spuriosity Index(0/1)']
    logr = LogisticRegression()
    logr.fit(x,y)
    file_name = 'train.pkl'
    with open(file_name,'wb') as file:
        pickle.dump(logr,file)
    return "Model trained successfully"

@app.route("/predict",methods=['POST'])
def prediction():
    data = request.get_json()
    print(data)
    df_data = pd.DataFrame(data,index=[0])  # convert front end JSON data in dataframe format
    file_name = 'train.pkl'
    with open(file_name, 'rb') as file:
        training_results = pickle.load(file)
    y_pred =training_results.predict(df_data)
    if y_pred==0:
        return "True Alarm"
    else:
        return "False Alarm"


app.run(port=5000)

