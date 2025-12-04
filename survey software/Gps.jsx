//Gps intergration for accurate data collection and 3D visualization for ennhanced terrain rendering 
import react , { ueState, useState} from 'react'

function GPSdataCollector({onRecord}) {
    const [location, setLocation] = useState({latitude: null, longitude: null, elevation: null})

    const fetchGpsData = () => {
        if (navigator.geolocation) {
            navigator.geolocation. getCurrentPosition(
                async (position) => {
                    const { latitude, longitude, altitude} = position.coords

                    //simulate fetching elevation (some devices might not provide altitude)
                    const elevation = altitude || await fetchElevationFromApi(latitude, longitude)

                    setLocation({latitude, longitude, elevation})
                    onRecord({latitude, longitude, elevation })
                },
                (error) => console.error("Error fetching Gps data:", error)
            )
        }else {
            alert("Geolocation is not supported by this browser.")
        }
    }
    const fetchElevationFromApi = async (lat, lon) => {
        //Replace with a real API or logic for elevation
        const response = await
        fetch(`https://api.opentopodata.org/v1/eudem25m?locations=${lat},${lon}`)
        const data = await response.json()
        return data.results[0].elevation
    }
    return (
        <div>
            <button onClick={fetchGpsData}>Get Gps Data</button>
            {location.latitude && (
                <p>
                    Latitude: {location.latitude}, Longitude: {location.longitude}, Elevation: {location.elevation}m
                </p>
            )}
        </div>
    )
}
export default GPSdataCollector