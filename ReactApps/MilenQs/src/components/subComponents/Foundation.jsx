import React, { useState, useRef} from 'react'
import axios from 'axios'

function FoundationPage(){
    const [inputs, setInputs] = useState({
        Span: '', 
        Fy : '', 
        Fcu: '', 
        depth : '', 
        breadth: '', 
        fyv: '', 
        cover: '', 
        main: '', 
        tens: '', 
        link: '', 
        Qk: '', 
        Gk: '', 
        
        })
   

    const [result, setResult] = useState('')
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
                    Span: parseFloat(inputs.Span),
                    Fy: parseFloat(inputs.Fy),
                    Fcu: parseFloat(inputs.Fcu),
                    depth: parseFloat(inputs.depth),
                    fyv: parseFloat(inputs.fyv),
                    breadth: parseFloat(inputs.breadth),
                    cover: parseFloat(inputs.cover),
                    main: parseFloat(inputs.main),
                    tens: parseFloat(inputs.tens),
                    link: parseFloat(inputs.link),
                    Qk: parseFloat(inputs.Qk),
                    Gk: parseFloat(inputs.Gk)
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
        <div className='flex  h-screen'>
        <div className='text-center w-75 '>
            <div className='bg-slate-500 h-auto'>
                <h2 className='font-mono  mb-2 font-semibold'>Beam Design Inputs</h2>
                <form className='flex flex-col ' onSubmit={handleSubmit}>
                    <label className='font-sans '>
                        Span (M): <input className='bg-gray-300 'type="number" value={inputs.Span} 
                        placeholder='Enter span'
                        onChange={handleChange} 
                        required />
                    </label><br />
                    <label >
                        Fcu (KN/m): <input  className='bg-gray-300 'type="number" value={inputs.Fcu} 
                        placeholder='Enter Fcu'
                        onChange={handleChange} 
                            required />
                    </label><br />
                    <label>
                        Fy (KN/m): <input className='bg-gray-300 'type="number" value={inputs.Fy} 
                        placeholder='Enter Fy'
                        onChange={handleChange} 
                            
                         required />
                    </label><br />
                    <label>
                        Depth (mm): <input className='bg-gray-300 ' type="number" value={inputs.depth} 
                        placeholder='Enter Depth'
                        onChange={handleChange} 
                            
                            
                         required />
                    </label><br />
                    <label>
                        Breadth (mm): <input className='bg-gray-300 ' type="number" value={inputs.breadth} 
                        placeholder='Enter Breadth'
                        onChange={handleChange} 
                            
                            
                         required />
                    </label><br />
                    <label>
                        Fyv (KN/m): <input className='bg-gray-300 ' type="number" value={inputs.fyv} 
                        placeholder='Enter Fyv'
                        onChange={handleChange} 
                            
                            
                        required />
                    </label><br />
                    <label>
                        Cover (mm): <input className='bg-gray-300 ' type="number" value={inputs.cover} 
                        placeholder='Enter Cover'
                        onChange={handleChange} 
                            
                            
                         required />
                    </label><br />
                    <label>
                        Main Bar (mm): <input className='bg-gray-300 ' type="number" value={inputs.main} 
                        placeholder='Enter Compression Diameter'
                        onChange={handleChange} 
                            
                           
                        required />
                    </label><br />
                    <label>
                        Tension Bar (mm): <input className='bg-gray-300 ' type="number" value={inputs.tens} 
                        placeholder='Enter Tension Diameter'
                        onChange={handleChange} 
                            
                            
                        required />
                    </label><br />
                    <label>
                        Links (mm): <input className='bg-gray-300 ' type="number" value={inputs.link} 
                        placeholder='Enter Links'
                        onChange={handleChange} 
                            
                            
                         required />
                    </label><br />
                    <label>
                        Gk (KN): <input className='bg-gray-300 ' type="number" value={inputs.Gk} 
                        placeholder='Enter Gk'
                        onChange={handleChange} 
                            
                            
                        required />
                    </label><br />
                    <label>
                        Qk (KN): <input className='bg-gray-300 ' type="number" value={inputs.Qk} 
                        placeholder='Enter Qk'
                        onChange={handleChange} 
                            
                            
                        required />
                    </label><br />
                    <button className='bg-slate-400 hover:bg-blue-800'type="submit ">Calculate</button>
                    
                </form>
               
                    </div>
                    </div>
     
            <div className='bg-slate-500 '>
            
            {result &&
                (<><div > 
                    
                    <p>Diameter: {result.diameter} (mm)</p>
                    <p># Bars : {result.num_bars}</p>
                    <p>Area_s : {result.area} (mm)</p>
                    <p>spacing : {result.side} (mm)</p>


                    </div>
                 
                </>)}</div>
                  </div>

        
    )

}
export default FoundationPage