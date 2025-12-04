import React, {useState} from 'react'
import { ArrowLeftIcon } from 'lucide-react'
import { useNavigate } from 'react-router-dom'

export default function SchoolFeePage(){
    const navigate = useNavigate()
    const students = [ 
                    { name : 'Alice' , phone: '232425'},
                    { name : 'Mary' , phone: '432425'},
                    { name : 'John' , phone: '32425'}   ]
            const [selectedStudent , setselectedStudent] = useState('')
        
            const [admNumber, setAdmNumber] = useState('')
            const habdleStudentChange = (e) => {
                const selected = e.target.value;
                setselectedStudent(selected)
                const student = students.find(p => p.name === selected)
                setAdmNumber(student ? student.phone : '')
        
            }

    return(

    
    
    
    <div className=' flex flex-col items-center justify-center'>
      
        <section  className='bg-gray-200 p-6'>
        <div className='pb-4'>
            <p style={{ fontFamily: 'cursive' }}>1. To make paymnent</p>
            <p style={{ fontFamily: 'cursive' }}>2. Enter your mpesa number</p>
            <p style={{ fontFamily: 'cursive' }}>3. Enter amount </p>
            <p style={{ fontFamily: 'cursive' }}>4. hit make payment</p>



        </div>
        <form className=' pb-4'>
            <p style={{ fontFamily: 'sans-serif'  }}>Enter Mpesa Number</p>
            <input type='text' placeholder='0722273738' className='rounded ' />
            <p className='pt-4'>Enter Amount</p>
            <input type='text' placeholder='4000' />
            <p className='pt-4' >select Student</p>
            <select value={selectedStudent} onChange={habdleStudentChange} className='w-40 rounded' > 
                    <option value="">--Select a name--</option>{students.map((student, index) =>
                    (<option key={index} value={student.name}>{student.name}</option>))}
            </select>
            <p className='pt-4' >Student Admission</p>
            <input type='text' value={admNumber} readOnly  className='rounded ' />
            
        </form>
        <button className='bg-blue-600 rounded w-32 p-1 hover:bg-blue-800'>Make Payment</button>
        </section>
    </div>
    
    )
}