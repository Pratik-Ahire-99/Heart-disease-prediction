from flask import Flask,render_template,request
import pickle

app=Flask(__name__)
#load the model
model=pickle.load(open('savedmodel.sav','rb'))
@app.route('/')
def home():
    result=' '
    
    return render_template('index.html',**locals())

@app.route('/predict',methods=['post','get'])
def predict():
    try:
        Age=float(request.form['Age'])
        Sex=float(request.form['Sex'])
        ChestPainType=float(request.form['ChestPainType'])
        RestingBP=float(request.form['RestingBP'])
        Cholesterol=float(request.form['Cholesterol'])
        FastingBS=float(request.form['FastingBS'])
        RestingECG=float(request.form['RestingECG'])
        MaxHR=float(request.form['MaxHR'])
        ExerciseAngina=float(request.form['ExerciseAngina'])
        Oldpeak=float(request.form['Oldpeak'])
        ST_Slope=float(request.form['ST_Slope'])
        result=model.predict([[Age,Sex,ChestPainType,RestingBP,Cholesterol,FastingBS,RestingECG,MaxHR,ExerciseAngina,Oldpeak,ST_Slope]])[0]
        if result == [0]:
            message='Person not Having Heart Disease'
        else:
            message="Person Having Heart Disease"
        return render_template('index.html',**locals())
    except Exception as e:
        return f"An error occurred: {e}"

if __name__=='__main__':
    app.run(debug=True)