import React from 'react'
import { motion } from 'framer-motion'
import Ambulance from '../assets/Ambulance.jpg'
import Doctors from '../assets/Doctors.jpg'
import Nursery from '../assets/Nursery.jpg'
import Nurses2 from '../assets/Nurses2.png'
import Happy_Fam from '../assets/Happy_Fam.jpg'
import Labour from '../assets/Labour.jpg'
import NuRses_Nursery1 from '../assets/NuRses_Nursery1.jpg'
import Ward_child from '../assets/Ward_child.jpg'
import Nursesbabies from '../assets/NursesBabies.jpg'
 
import { useNavigate } from 'react-router-dom'

const images = [ 
   Happy_Fam,
   Labour,
   Ward_child

]
   



function Card( { children, className }) {
    return <div className={`bg-white rounded-xl shadow-md ${className}`}>
        {children}
    </div>
}

function CardContent({children , className}){
    return(
        <div className={`p-4 ${className}`}>
            {children}
        </div>
    )
}

const renderPhotoGallery = () => {
    return(
        <div className="overflow-x-auto whitespace-nowrap p-4">
            <div className='flex gap-4'>
                {images.map((src, index) => (
                    <motion.img
                    key={index}
                    src={src}
                    alt={`pic-${index}`}
                    className='w-80 h-60 object-cover rounded-xl shadow-md flex-shrink-0'
                    initial={{ opacity: 0, y: 50}}
                    whileInView={{opacity: 1, y : 0}}
                    transition={{ duration: 0.5, delay :index *  0.1}}
                    viewport={{ once : true}} />
                ))}
            </div>
        </div>
    )
}
export default function LandingPage(){
    const navigate = useNavigate()

    return (
        <div className='min-h-screen bg-pink-50 p-4 md:0-19 font-sans'>
            {/* Hero Section */}
            <section  className='grid md:grid-cols-2items-center gap-8 mb-16'>
                <motion.div
                    initial={{ opacity: 0, y: 50}}
                    whileInView={{opacity: 1, y : 0}}
                    transition={{ duration: 0.6}} >
                        <h1 className='text-4xl md:text-6xl font-bold text-pink-700 mb-4'>
                            Caring Hands for Your Little Ones
                        </h1>
                        <p className='text-lg text-pink-800 mb-6'>
                            Compassionate Maternity and Pediatric care in a loving Environment.
                        </p>
                        <p className='pl-6 text-pink-800 mb-6'>
                            Sign up and Join our Village.
                        </p>
                        <div className='grid p-1 grid-cols-2 gap-2'>
                        <section className='p-2 flex justify items-center '>
                            <p className='p-2 '>New Patient</p>
                            <button onClick={() => navigate('/signup')}
                            className="bg-pink-600 hover:bg-pink-700 text-white px-6 py-2 rounded-xl">Sign Up</button>
                        </section>
                        <section className='p-2 flex justify items-center'>
                        <p className='p-4 '>One of us</p>
                        <button onClick={() => navigate('/login')}
                         className="bg-pink-600 hover:bg-pink-700 text-white px-6 py-2 rounded-xl">Login</button>
                         </section>
</div>
                       
                    </motion.div>
                    {renderPhotoGallery()}

            </section>
            {/* Services Sction */}
            <section className='mb-16'>
                <h2 className='text-3xl font-semibold text-center text-pink-700 mb-8'>Our Services</h2>
                <div className='grid md:grid-cols-4 gap-6'>
                    {[
                        {title: "Nurseries", image: Nursery},
                        {title: "Ambulance", image: Ambulance},
                        {title: "Nurses", image: Nurses2},
                        {title: "Doctors", image: Doctors},
                        {title: "Wellness", image: NuRses_Nursery1},





                    ].map((service, index) => (
                        <Card 
                            key={index}
                            className='hover:shadow-xl transition-all bg-white rounded-2xl overflow-hidden'
                            >
                                <CardContent className="p-0">
                                    <img src={service.image} alt={service.title} className='w-full h-48 object-cover' />
                                    <div className='p-4 text-center'>
                                        <h3 className='text-lg font-bold text-pink-700'>{service.title}</h3>
                                    </div>
                                </CardContent>
                            </Card>
                    ))}
                </div>
            </section>
            {/* Testimonal sectin */}
            <section className='mb-16'>
                <h2 className='text-3xlfont-semibold text-center text-pink-700 mb-8'>
                    What Our Families Say
                </h2>
                <div className='grid md:grid-cols-2  gap-6'>
                    {[
                        {quote:'The doctors were so caring and kind. My Deliverywas Smooth and Joyful',
                            name: "Grace M.",
                            image: Happy_Fam
                        },
                        {quote:'The doctors were so caring and kind. My Deliverywas Smooth and Joyful',
                            name: "Grace M.",
                            image:Nursesbabies
                        },
                    ].map((testimonial, index) => (
                        <Card key={index} className="p-4 bg-white rounded-2xl shadow">
                            <div className='flex items-center gap-4'>
                                <img    
                                    src={testimonial.image}
                                    alt={testimonial.name}
                                    className='w-16 h-16 object-cover rounded-full' />
                                    <div>
                                        <p className='text-pink-800 italic'>{testimonial.quote}</p>
                                        <p className='font-semibold text-pink-700 mt-2'>- {testimonial.name}</p>
                                    </div>
                            </div>
                        </Card>
                    ))}
                </div>
            </section>

            {/*/ Call To action */}
            <setion className='text-center bg-pink-100 p-8 rounded-2xl'>
                <h3 className='text-2xl text-pink-700 font-bold mb-4'>
                    Need Help ? Were Just a Click Away
                </h3>
                <button className='bg-pink-600 hover:bg-pink-700 text-white px-6 py-2 rounded-xl'>
                    Contact Us
                </button>
            </setion>
        </div>
    )
    
}