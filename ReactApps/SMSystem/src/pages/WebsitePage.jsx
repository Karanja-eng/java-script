import React from 'react'
import { useNavigate } from 'react-router-dom'



export default function Website(){
    const navigate = useNavigate()
    return(
        <div className='font-sans '>
            <header className='  text-white p-6 text-center bg-blue-950'  style={{
                fontFamily: '-moz-initial'
            }}><image ></image>
                <h1 className='text-3xl font-bold '>Chelsea Academy</h1>
                <p style={{fontFamily: '-moz-initial'}}>Excellence in Education</p>
            </header>
            

            <section className='p-6 bg-gray-100' >
                <section className='flex flex-col '>
                <p style={{font: 'bold', fontFamily: 'cursive'}} className=''>log in to continue...</p>
            <button className='bg-blue-900 rounded w-16 hover:bg-blue-800
             text-white ml-16 p-1' 
                    onClick={() => navigate('/login')}>Log In</button>
                    </section>
                <h2 className='text-2xl font-semibold mb-4'>About Us</h2>
                <p2>
                    Chealsea is a leading insitution offerig quality education 
                    with modern facilities and experienced teachers.
                </p2>
            </section>
            <section className='p-6 bg-blue-600'>
                <h2 className='text-2xl font-semibold mb-4'>Our Classes</h2>
                <ul className='grid grid-cols-1 md:grid-cols-3 gap-4'>
                    {['Kindergarten', 'Primary', 'Junior Seconday'].map((cls) => 
                    (
                        <li className='border p-4 shadow rounded bg-white' key={cls}>
                            <h3 className='font-bold'>{cls}</h3>
                            <p>Modern curriculumn and experienced faculty.</p>
                        </li>
                    ))}
                </ul>
            </section>

            <section className='p-6 bg-gray-100'>
                <h2 className='text-2xl font-semibold mb-4'>
                    Meet our Teachers
                </h2>
                <div className='grid grid-cols-1 md:grid-cols-3 gap-4'>
                    {[1, 2, 3]. map((i) => (
                        <div key={i} className='bg-white p-4 border rounded shadow'>
                            <p className='font-bold'>Mr. John Doe </p>
                            <p>Science Teacher</p>
                            </div>
                    ))}
                </div>
            </section>

            <section className='p-6 bg-blue-400'>
                <h2 className='text-2xl font-semibold mb-4'>Contact Us</h2>
                <form className='grid gap-4 max-w-md'>
                    <input type='text' placeholder='Your Name' 
                        className='border p-2 rounded'/>
                    <input type='email' placeholder='Email' 
                        className='border p-2 rounded'/>
                    <textarea placeholder='Message' className='border p-2 rounded'></textarea>
                    <button className='bg-blue-600 text-white py-2 rounded hover:bg-blue-700'>
                        Send Message
                        </button> 
                </form>
            </section>

            <footer className='bg-blue-800 text-white p-4 text-center'>
                &copy; 2025 Greenwood Intenational School
            </footer>
        </div>
    )
}