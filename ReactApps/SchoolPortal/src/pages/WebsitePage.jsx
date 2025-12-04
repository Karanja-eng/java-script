import React from 'react'
import { useNavigate } from 'react-router-dom'
import compschool from '../assets/compschool.jpg'
import Painting from '../assets/Painting.jpg'
import lbschool from '../assets/lbschool.jpg'
import InteriorDesign from '../assets/InteriorDesign.jpg'
import paintsschool from '../assets/paintschool.jpg'
import Science from '../assets/Science.jpg'
import poolschool from '../assets/poolschool.jpg'
import pgschool2 from '../assets/pgschool2.jpg'
import busschool from '../assets/busschool.jpg'
import happyschool from '../assets/happyschool.jpg'






export default function Website(){
    const navigate = useNavigate()
    return(
        <div className=''>
            <header className='  text-white p-6 text-center bg-blue-950'  style={{
                fontFamily: '-moz-initial'
            }}>
                <h1 className='text-3xl font-bold '>ChesterBrook Academy</h1>
                <p style={{fontFamily: '-moz-initial'}}>Excellence in Education</p>
            </header>
            

            <div className="flex items-center flex-col    bg-cover bg-center h-svh w-full "
                    style={{ backgroundImage: `url(${happyschool})` , }} 
            >
                
                <div className='bg-black/50 flex flex-col p-4 items-center w-full min-h-screen'>
                    <button className='bg-blue-900 rounded w-32 hover:bg-blue-800
                    text-white  p-1' 
                            onClick={() => navigate('/login')}>School Portal</button>
                    <section className=' flex items-center mt-2 flex-col'>
                        <h2 className='text-2xl pt-4 font-semibold mb-4  text-white'>About Us</h2>
                        <p2 className='font-medium text-white'>
                            ChesterBrook is a leading insitution offering quality education 
                            with modern facilities and experienced teachers.
                        </p2>
                        <h2 className='text-2xl pt-4 font-semibold mb-4  text-white'>Motto</h2>
                        <p2 className='font-medium text-white'>
                            Excellence in Education </p2>
                            <h2 className='text-2xl pt-4 font-semibold mb-4  text-white'>Values</h2>
                        <p2 className='font-medium text-white'>Discipline </p2>
                        <p2 className='font-medium text-white'>Dedication </p2>
                        <p2 className='font-medium text-white'>Humility </p2>


                    </section>
                </div>
            </div>
            <section className='p-6 bg-gray-100'>
                <h2 className='text-2xl font-semibold mb-4 border-b-2 border-b-gray-200'>We Offer...</h2>
                <div className='grid grid-cols-1 md:grid-cols-3 gap-4'>
                    <div className='bg-white p-4 border rounded shadow'>
                        <p className='font-bold font-serif justify-center '>Computer classes</p>
                    <img src={compschool} alt='imported' />
                        
                    </div>
                    <div className='bg-white p-4 border rounded shadow'>
                        <p className='font-bold font-serif justify-center'>Sciences</p>
                        <img src={lbschool} alt='imported' />
                        

                    </div>
                    <div className='bg-white p-4 border rounded shadow'>
                        <p className='font-bold font-serif justify-center'>Arts</p>
                        <img src={paintsschool} alt='imported' />
                    </div>
                    
                    
                </div>
                <p className='p-2 font-medium '>We Equip students with skills in digital literacy for the ever changing technology,
                    Sciences for our Next Doctors and Engineers,
                    Arts to Grow talents.
                </p>
            </section>
  
            <section className='p-6 bg-gray-100'>
                <h2 className='text-2xl font-semibold border-b-2 border-b-gray-200 mb-4'>
                    Meet our Staff
                </h2>
                <div className='grid grid-cols-1 md:grid-cols-3 gap-4'>
                    <div className='bg-white p-4 border rounded shadow'>
                            <p className='font-bold font-serif justify-center '>Head Teacher</p>
                        <img src={InteriorDesign} alt='imported' />
                    </div>
                    <div className='bg-white p-4 border rounded shadow'>
                            <p className='font-bold font-serif justify-center '>Science Teachers</p>
                        <img src={Science} alt='imported' />
                    </div>
                    <div className='bg-white p-4 border rounded shadow'>
                            <p className='font-bold font-serif justify-center '>Art Teacher</p>
                        <img src={Painting} alt='imported' />
                    </div>
                        
                </div>
            </section>
            <section className='p-6 bg-gray-100'>
                <h2 className='text-2xl font-semibold border-b-2  border-b-gray-200 mb-4'>
                    Our Facilities
                </h2>
                <div className='grid grid-cols-1 md:grid-cols-3 gap-4'>
                    <div className='bg-white p-4 border rounded shadow'>
                            <p className='font-bold font-serif justify-center '> Safe Swimming Pools</p>
                        <img src={poolschool} alt='imported' />
                    </div>
                    <div className='bg-white p-4 border rounded shadow'>
                            <p className='font-bold font-serif justify-center '>Safe Play Areas</p>
                        <img src={pgschool2} alt='imported' />
                    </div>
                    <div className='bg-white p-4 border rounded shadow'>
                            <p className='font-bold font-serif justify-center '>Transport</p>
                        <img src={busschool} alt='imported' />
                    </div>
                        
                </div>
            </section>
            <section className=' bg-white p-4 border  flex flex-col items-center rounded shadow'>
                <h2 className='text-2xl font-semibold mb-4'>Contact Info</h2>
                <p className=''>Tel : +254 722 255 667</p>
                <p className=''>email : chesterBrook@gmail.com </p>

            </section>

            <section className='p-6 bg-gray-100 flex items-center flex-col'>
                <h2 className='text-2xl font-semibold mb-4'>For Queries</h2>
                <h2 className='text-1xl font-semibold mb-4'>Contact Us</h2>

                <form className='grid gap-4 max-w-md'>
                    <input type='text' placeholder='Your Name' 
                        className='border p-2 rounded'/>
                    <input type='email' placeholder='Email' 
                        className='border p-2 rounded'/>
                    <textarea placeholder='Message' className='border p-2 rounded'></textarea>
                    <button className='bg-blue-900 text-white py-2 rounded hover:bg-blue-700'>
                        Send Message
                        </button> 
                </form>
            </section>

            <footer className='bg-blue-950 text-white p-4 text-center'>
                &copy; 2025 ChesterBrook Academy
            </footer>
        </div>
    )
}