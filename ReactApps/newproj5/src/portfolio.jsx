import React from 'react';


const Portfolio = () =>  {
  const Images = [
   "src/assets/Screenshot_20250309-144318.jpg",
   "./assets/Screenshot_20250309-144403.jpg",
   "/assets/-997986599.jpg"
  ];
  
  return (
    <div className="bg-black text-white min-h-screen p-8">
      <h1 className='text-4xl font-bold text-center mb-6'>Portfolio</h1>
      <div className='grid grid-cols-1 md:grid-cols-3 gap-4'>
        {Images.map((img, index) => (
          <div key={index} className='overflow-hidden rounded-lg shadow-lg'>
            <img 
              src={`/assets/${img}`}
              alt={`Tatoo Work ${index + 1}`}
              className='w-full h-64 object-cover transform hover:scale-105 transition duration-300'/>
              </div>
        ))}
      </div>
      
       
    </div>
  );
}

export default Portfolio;
