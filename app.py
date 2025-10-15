from flask import Flask,render_template,request
import os
import pymongo
from dotenv import load_dotenv
load_dotenv()
MONGO_URI=os.getenv('MONGO_URI')
client=pymongo.MongoClient(MONGO_URI)
db=client.test
collection=db['FLASK']
app=Flask(__name__)
@app.route('/')
def home():
    return render_template('index.html')
@app.route("/submit",methods=["POST"])

def submit():
 try:
     data=dict(request.form)
     if not data.get('name') or not data.get('password'):
        return ("all fields are required")
   
    
 except :
   collection.insert_one(data)
 return
  
if __name__=="__main__":
    app.run(debug=True)
