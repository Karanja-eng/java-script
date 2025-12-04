import React from 'react';
import heroImage from './assets/Mwangaza.jpg';
import tatoo2 from './assets/-1968152686.jpg'
function Home() {
  
  return (
    <div className="mt-8 text-center min-h-screen bg-black">
  
      <div
        className="relative w-full h-[40vh] bg-cover bg-center rounded-full flex items-center justify-center"
        style={{ backgroundImage: `url(${heroImage})` }}
      >
        <div className="absolute inset-0 bg-opacity-40" />
        
      </div>
      <h1 className='font-barricito text-3xl p-6 font-bold  text-white'>Artistry in Ink and Steel. 
      </h1>
      <p className='text-red-700 font-bold font-lobster text-xl'>
        For over 4 years, I've been turning skin into canvases and ears into masterpieces.
        The journey of an artist isn't just about the ink and needles it's about weving stories, emotions 
        and identities into every design.
        The world of Tatoos and piercing's has shaped my perspective and beauty, 
        expression and connection in ways i never imagined.
      </p>
      <div className='pt-6 flex '> 
      <div
        className="relative w-60 h-[40vh] bg-cover bg-center rounded-3xl flex items-center justify-center"
        style={{ backgroundImage: `url(${tatoo2})` }}
      >
        <div className="absolute inset-0 bg-opacity-40">
         
        </div>
        
      </div>
      <div className='w-20'> <p className=' font-lobster text-red-700  font-semibold'>
            Every Stroke of ink Carries an Emotion a Story.
            To Evoke the same Feeling in Others 
            through my Art is Nothing Short of Magical.

          </p></div>
      </div>
      
      <div className='p-6'>
      <a 
        href="/portfolio" 
        className="bg-red-800 text-white font-mono py-2 px-4 rounded-full transition transform hover:scale-105"
      >
        Explore Portfolio
      </a>
      </div>
    </div>
  );
}

export default Home;
