import numpy as np
from scipy.interpolate import griddata
from flask import Flask, request, jsonify

app= Flask(__name__)

#Store grid points and elevations
elevation_data = []

#Endpoint to record elevation data
@app.route('/record-elevation', methods=['POST'])
def record_elevation():
    data = request.json
    latitude = data['latitude']
    longitude = data['longitude']
    elevation= data['elevation']
    elevation_data.append((latitude, longitude, elevation))
    return jsonify({"message": "Elevation recorded succesfully", "data": data})

#Endpoint to generate contours
@app.route('/generate-contours', methods=['GET'])
def generate_contours():
    if not elevation_data:
        return jsonify({"error": "No elevation data recorded."})
    #Extract data points
    points = np.array([(lat, lon) for lat, lon, _ in elevation_data])
    values = np.array([elevation for _, _, elevation in elevation_data])

    #Define grid resolution
    grid_lat , grid_lon = np.mgrid[
        min(points[:, 0]):max(points[:, 0]):100j,
        min(points[:, 1]):max(points[:, 1]):100j,
    ]
    #Interpolate elevationdata
    grid_elevation =griddata(points, values, (grid_lat, grid_lon), methods ='cubic')

    #Return grid and contour data
    return jsonify({
        "grid_lat": grid_lat.tolist(),
        "grid_lon": grid_lon.tolist(),
        "grid_elevation": grid_elevation.tolist()
    })
@app.route('/record-gps', methods=['POST'])
def record_gps():
    data = request.json
    data = request.json
    latitude = data['latitude']
    longitude = data['longitude']
    elevation= data['elevation']
    elevation_data.append((latitude, longitude, elevation))
    return jsonify({"message": "GPS data recorded succesfully"})
if __name__ == '__main__':
    app.run(debug=True)