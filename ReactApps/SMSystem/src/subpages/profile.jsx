import { BookCheckIcon, Heart, MessageCircle, MessageCircleHeart, MessageSquare, MessageSquareCode, MessageSquareDashedIcon, MessageSquareDot, MessageSquareQuote, Paperclip } from 'lucide-react'
import { auto } from 'openai/_shims/registry.mjs'
import React from 'react'
import { blur } from 'three/src/nodes/TSL.js'

export default function Profile(){

    return (
        <div className=' flex items-center'>
            <div style={{width: '90%' }}className=' flex bg-blue-200 flex-col justify-center border-4 border-red-600'>
                <h1 className='p-1'>Fee Payment Summary</h1>
                <div style={{width:'90%' }}
                    className='bg-red-700 h-25 flex flex-row border-2
                         border-red-400  w-90  rounded mt-1 '>
                    
                    <MessageSquare className='' />
                    <section style={{width: '99%'}} className='bg-blue-200 h-25  flex flex-row border-2
                         border-red-400   rounded'>
                    <p className='p-2 text-lg'>Total</p>
                    <p className='p-2 text-lg'>Ksh. 7000</p>

                    </section>

                </div>
                <div style={{width: '90%' }}
                    className='bg-green-700 h-25 flex flex-row border-2
                         border-green-400    rounded mt-1 '>
                    
                    <MessageSquare className='' />
                    <section style={{width: '99%' }} 
                    className='bg-blue-200 h-25 w-80
                     flex flex-row border-2
                         border-green-400  rounded'>
                    <p className='p-2 text-lg'>Payed</p>
                    <p className='p-2 text-lg'>Ksh. 1000</p>

                    </section>

                </div>
                <div style={{width: '90%' }} 
                    className='bg-blue-700 h-25   flex flex-row border-2
                         border-blue-400    rounded mt-1 '>
                    
                    <MessageSquare className='' />
                    <section style={{width: '99%' }} 
                        className='bg-blue-200 h-25 w-80 flex flex-row  border-2
                         border-blue-400  rounded'>
                    <p className='p-2 text-lg'>Balance</p>
                    <p className='p-2 text-lg'>Ksh. 7000</p>

                    </section>

                </div>
                
            </div>
            <div  className='border-4 mt-4 border-green-700 bg-blue-200 flex  flex-col items-center'>
                <h2 className='p-1 pl-16'>Student Details</h2>
                <div>
                    <p>Name : John Doe</p>
                    <p>Admission Number : 369369</p>
                    <p>Class : 7J </p>
                    <p>Class Teacher : John Doe</p>
                    <p>Sex : Male</p>
                    <p>Age : 7</p>
                    <p>Guardian Name : Jane Doe</p>
                    <p>Phone : 0709087654</p>
                </div>

            </div>

        </div>
    )
}