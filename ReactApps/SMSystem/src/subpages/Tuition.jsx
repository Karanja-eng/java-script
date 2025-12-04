import React from 'react'
import { ArrowLeftIcon } from 'lucide-react'
import { useNavigate } from 'react-router-dom'

export default function TuitionPayment(){
    const navigate = useNavigate()
    const options = [ 'karanja', 'wakaba', 'Nderitu']
    

    return(

    <div className='bg-gray-300 min-h-screen'>
    <div className='pb-20 pt-6 p-2'>
        <button onClick={() => navigate('/dashboard')}>
            <ArrowLeftIcon size={20} color='black'/>
        </button>

    </div>
    
    <div className=' flex flex-col items-center justify-center'>
      
        <section  className='bg-gray-200 p-6'>
        <div className='pb-4'>
            <p style={{ fontFamily: 'cursive' }}>1. To make paymnent</p>
            <p style={{ fontFamily: 'cursive' }}>2. Enter your mpesa number</p>
            <p style={{ fontFamily: 'cursive' }}>3. Enter amount </p>
            <p style={{ fontFamily: 'cursive' }}>4. Select the teacher </p>
            <p style={{ fontFamily: 'cursive' }}>5. Select the student </p>
            <p style={{ fontFamily: 'cursive' }}>6. hit make payment</p>



        </div>
        <form className=' pb-4'>
            <p className='f'>Enter Mpesa Number</p>
            <input type='text' placeholder='0722273738' className='rounded ' />
            <p className='pt-4'>Enter Amount</p>
            <input type='text' placeholder='70' className='rounded ' />
            <p className='pt-4' >select Teacher</p>
            <select className='w-40 rounded' ></select>
            <p className='pt-4'>select Student</p>
            <select className='w-40 rounded'></select>

            
            
        </form>
        <button className='bg-blue-600 rounded w-32 p-1 hover:bg-blue-800'>Make Payment</button>
        </section>
    </div>
    </div>
    )
}