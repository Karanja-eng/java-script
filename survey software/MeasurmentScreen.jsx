import React, { useState } from 'react'
import axios from 'axios'

function MeasurmentScreen(){
    const [referencePressure, setReferencePressure] = useState(0)
    const [surveyPressure, setSurveyPresssure] = useState(0)
    const [results, setResults] = useState(null)

    const handleSubmit = async () => {
        try  {
            const response = await axios.post('http://127.0.0.1:5000/calculate', {'reference_pressure':referencePressure, 
                survey_pressure: surveyPressure
            }) 
            setResults(response.data)
        }    catch (error){
            console.error('Error fetching dara :', error)
            
    }   
    }
    return (
        <div style= {{ padding: '20px'}}>
            <h1>Survey Levveling</h1>
            <div>
                <label>Reference Pressure (hpa):</label>
                <input type='number' value={referencePressure} onChange={(e) => setReferencePressure(e.target.value)} />
            </div>
            <div>
                <label>survey Pressure (hpa):</label>
                <input type='number' value={surveyPressure} onChange={(e) => setSurveyPresssure(e.target.value)} />
            </div>
            <button onClick={handleSubmit}>calculate</button>
            {result && (<div>
                <h2>Result:</h2>
                <p>Reference Elevation: {results.reference_elevation.toFixed(2)} m</p>
                <p>Survey Elevation</p>)}
        </div>
    )
}   
