import React, { useState, useRef } from 'react'
import axios from 'axios'
import DrawColumn from './Drawings/ColumnDrawing.jsx'



function ColumnPage(){
    const canvasRef = useRef(null)
    const [inputs, setInputs] = useState({
        Load: "",
        Fcu:"",
        Fy:"",
        AreaP:""
    })
    
    const [result, setResult] = useState(null)

    const handleChange = (e) => {
        const {name, value} = e.target
        setInputs((prev) => ({
            ...prev, [name]: value
        }))
    }
    
    const handleSubmit = async (e) => {
        e.preventDefault()
        

        if(Object.values(inputs).some((value) => isNaN(value) || value <= 0)){
               alert("Please enter valid positive numbers")
               return 
        }
        axios.post("http://localhost:5000/api/design-column", {
                    Load: parseFloat(inputs.Load),
                    Fy: parseFloat(inputs.Fy),
                    Fcu: parseFloat(inputs.Fcu),
                    AreaP: parseFloat(inputs.AreaP)
            }).then((response) => {
                if (response.data.success){
                    setResult(response.data.data)
                    
                }else{
                    alert("Error: " + response.data.message)
                }
            }).catch((error) =>  {
                console.error("Error:", error)
                alert("Failed to connect to the server.")
                
        }) 
            }
    return (
        <>
        <div className='text-center flex h-screen bg-slate-500 '>
            <div className=' bg-slate-500'><h2 className='font-mono font-semibold'>Column Design Inputs</h2>
                <form className='flex flex-col ' onSubmit={handleSubmit}>
                    <label className='font-sans '>
                        Load (KN): <input className='bg-gray-300 'type="number" name='Load' value={inputs.Load} 
                        placeholder='Enter Load'
                        onChange={handleChange} 
                             required />
                    </label><br />
                    <label >
                        Fcu (KN/m): <input  className='bg-gray-300 'type="number" name='Fcu' value={inputs.Fcu} 
                        onChange={handleChange} placeholder='Enter Fcu(N/m)'
                           
                         required />
                    </label><br />
                    <label>
                        Fy (KN/m): <input className='bg-gray-300 'type="number" name='Fy' value={inputs.Fy} 
                        onChange= {handleChange} placeholder='Enter Fy(N/m)'
                            
                         required />
                    </label><br />
                    <label>
                        Area (%): <input className='bg-gray-300 ' 
                        type='number' name="AreaP"
                         value={inputs.AreaP} 
                        onChange={handleChange} 
                           
                        required />
                    </label><br />
                    <button className='bg-slate-400 hover:bg-blue-800'type="submit">Design Column</button>
                    
                </form>
           
                    </div>
              
        
            <div className=' bg-slate-500 border border-black flex '>

                
                {result &&
                    (<>
                    
                    <div className=' w-60' > 
                        <h3 className='p-2 font-mono text-xl '>Design Results</h3>
                        <p className='font-semibold'>Provide:</p>
                        <p>{result.num_bars} D {result.main_diameter} Bars</p>
                        <p>Area of Steel : {result.area_of_steel} (mm^2)</p>
                        <p className='font-semibold'>Links: </p>
                        <p>{result.diameter_links} mm Links {result.spacing_links} mm c/c</p>
                        </div>
                    
                <DrawColumn result={result.num_bars} /> </>)}</div>
                    
        
                </div>
                </>
        
              )
}
export default ColumnPage