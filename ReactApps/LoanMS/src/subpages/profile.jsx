import { BookCheckIcon, Heart, MessageCircle, MessageCircleHeart, MessageSquare, MessageSquareCode, MessageSquareDashedIcon, MessageSquareDot, MessageSquareQuote, Paperclip } from 'lucide-react'
import { auto } from 'openai/_shims/registry.mjs'
import React from 'react'
import { blur } from 'three/src/nodes/TSL.js'
import profile from '../assets/profile.jpg'

export default function Profile(){
    const studentData = {
        name : "Jane Doe", Sex : 'Female',Age : 7,
        AdmissionNumber : 336789,
        Class: '3W', ClassTeacher: "John Doe", TeacherPhone: +254709087654, 
        GurdianName: "John Doe", GurdianPhone: +254709087654, }

    return (
        <div className=' flex  flex-col items-center pb-4'> 
            <section className='p-6 bg-gray-100'>
                <h2 className='text-1xl font-semibold border-b-2 border-b-gray-200 mb-4'>
                    Fee Payment Overview
                </h2>
                <div className='grid grid-cols-1 md:grid-cols-3 gap-4'>
                    <div className='bg-white p-4 border  border-green-600 rounded shadow'>
                            <p className='font-bold font-serif text-green-600 justify-center '>Total</p>
                            <p className='font-bold font-serif  text-green-600 justify-center '>Ksh. 20,000</p>

                        
                    </div>
                    <div className='bg-white p-4  border-red-600 border rounded shadow'>
                            <p className='font-bold font-serif text-red-600 justify-center '>Paid</p>
                            <p className='font-bold font-serif text-red-600 justify-center '>Ksh. 15,000</p>

                        
                    </div>
                    <div className='bg-white p-4 border border-blue-600 rounded shadow'>
                            <p className='font-bold font-serif text-blue-600 justify-center '>Balance</p>
                            <p className='font-bold font-serif  text-blue-600 justify-center '>Ksh. 5000</p>

                        
                    </div>
                        
                </div>
            </section>
            
            <div  className=' mt-4 bg-gray-200  flex  flex-col  items-center w-64'>
                <img src={profile} alt='avatar' className='w-24 h-24 rounded-full object-cover mb-2' />
                <h2 className='mb-2  border-b-2 border-b-gray-300'>Student Details</h2>
                <div>
                    <p className='font-medium'><strong>Name:</strong>{studentData.name}</p>
                    <p className='font-medium'><strong>Age:</strong>{studentData.Age}</p>
                    <p className='font-medium'><strong>Sex:</strong>{studentData.Sex}</p>
                    <p className='font-medium'><strong> AdmissionNumber:</strong>{studentData.AdmissionNumber}</p>
                    <p className='font-medium'><strong> Class:</strong>{studentData.Class}</p>
                    <p className='font-medium'><strong> ClassTeacher:</strong>{studentData.ClassTeacher}</p>
                    <p className='font-medium'><strong> Teacher's Phone:</strong>{studentData.TeacherPhone}</p>
                    <p className='font-medium'><strong> Parent/Gurdian:</strong>{studentData.GurdianName}</p>
                    <p className='font-medium'><strong> Parent Phone:</strong>{studentData.GurdianPhone}</p>
                </div>

            </div>

        </div>
    )
}