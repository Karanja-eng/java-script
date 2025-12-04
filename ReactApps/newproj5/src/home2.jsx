import React from 'react';
import BusinessCardQRCode from '../components/BusinessCardQRCode';

function Home() {
  return (
    <div className="mt-8 text-center">
      <h1 className="text-4xl font-bold mb-4 animate-fadeInDown">
        Welcome to the Artist’s World
      </h1>
      <p className="text-lg mb-8 animate-fadeInUp">
        Discover unique tattoo and piercing art that speaks to your individuality.
      </p>
      <a 
        href="/portfolio" 
        className="bg-yellow-500 text-black py-2 px-4 rounded-full transition transform hover:scale-105"
      >
        Explore Portfolio
      </a>
      <div className="mt-12">
        <BusinessCardQRCode />
      </div>
    </div>
  );
}

export default Home;
