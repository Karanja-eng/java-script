from flask import Flask, request , jsonify
import math

app = Flask(__name__)

#constants
PO = 1013.25 #standard atmosphesric pressure
G = 9.81 # Gravitational acceleration in m/s^2
RHO = 1.225 #Air density in Kg/m^3

def calculateElevation(pressure):
    """"calculate elevation based on pressure (hpa)"""
    return (PO - pressure) / (G * RHO)

@app.route('./calculate', methods = 'POST')
def calulate():
    data = request.json 
    reference_pressure = data.get('reference_pressure')
    survey_pressure = data.get('survey_pressure')

    #compute elevations
    reference_elevation = calculateElevation(reference_pressure)
    survey_elevation = calculateElevation(survey_pressure)

    #calculate height difference 
    delta_h = survey_elevation - reference_elevation

    return jsonify({'reference_elevation': reference_elevation, 'survay_elevation' : survey_pressure, 'delta_h': delta_h})
if __name__ == '__main__':
    app.run(debug = True)
