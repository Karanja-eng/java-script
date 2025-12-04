

// src/PortfolioPage.js
import React from 'react';
import Slider from 'react-slick';

// Import slick-carousel CSS files
import 'slick-carousel/slick/slick.css';
import 'slick-carousel/slick/slick-theme.css';

// Import local images from your assets folder
import heroImage from './assets/1717375361.jpg';
import tattoo1 from './assets/Tatoo1.jpg';
import tattoo2 from './assets/Tatoo2.jpg';
import tattoo3 from './assets/Tatoo3.jpg';
import tattoo4 from './assets/Tatoo4.jpg';
import tattoo5 from './assets/Tatoo6.jpg';
import tattoo6 from './assets/Tatoo7.jpg';
import tattoo8 from './assets/Tatoo8.jpg';
import piercing1 from './assets/Piercing1.jpg'
import piercing2 from './assets/piercing2.jpg'
import piercing3 from './assets/piercing3.jpg'
import piercing4 from './assets/Piercing4.jpg'
import piercing5 from './assets/Piercing5.jpg'
import piercing6 from './assets/Piercing6.jpg'






const PortfolioPage = () => {
  // Slider settings for react-slick
  const settings = {
    dots: true,
    infinite: true,
    speed: 500,
    slidesToShow: 3,
    slidesToScroll: 1,
    responsive: [
      { breakpoint: 1024, settings: { slidesToShow: 2 } },
      { breakpoint: 640, settings: { slidesToShow: 1 } },
    ],
  };

  return (
    <div className="w-full min-h-screen bg-black text-white">
      {/* Hero Section */}
      <div
        className="relative w-full h-[60vh] bg-cover bg-center flex items-center rounded-full justify-center"
        style={{ backgroundImage: `url(${heroImage})` }}
      >
        <div className="absolute inset-0 bg-black bg-opacity-40" />
     
      </div>

      {/* Slider Section */}
      <div className="container mx-auto py-10 px-4">
        <h2 className="text-3xl font-bold mb-6 font-barricito text-center">Tatoos</h2>
        <Slider {...settings}>
          {/* Slide 1 */}
          <div className="p-2">
            <div className="relative overflow-hidden rounded-lg">
              <img
                src={tattoo8}
                alt="Tattoo 1"
                className="w-full h-64 object-cover transition-transform duration-300 ease-in-out hover:scale-105"
              />
            </div>
          </div>
          {/* Slide 2 */}
          <div className="p-2">
            <div className="relative overflow-hidden rounded-lg">
              <img
                src={tattoo2}
                alt="Tattoo 2"
                className="w-full h-64 object-cover transition-transform duration-300 ease-in-out hover:scale-105"
              />
            </div>
          </div>
          {/* Slide 3 */}
          <div className="p-2">
            <div className="relative overflow-hidden rounded-lg">
              <img
                src={tattoo3}
                alt="Tattoo 3"
                className="w-full h-64 object-cover transition-transform duration-300 ease-in-out hover:scale-105"
              />
            </div>
          </div>
           {/* Slide 3 */}
      <div className="p-2">
            <div className="relative overflow-hidden rounded-lg">
              <img
                src={tattoo4}
                alt="Tattoo 3"
                className="w-full h-64 object-cover transition-transform duration-300 ease-in-out hover:scale-105"
              />
            </div>
          </div>
          {/* Add more slides as needed */}
       {/* Slide 3 */}
       <div className="p-2">
            <div className="relative overflow-hidden rounded-lg">
              <img
                src={tattoo5}
                alt="Tattoo 3"
                className="w-full h-64 object-cover transition-transform duration-300 ease-in-out hover:scale-105"
              />
            </div>
          </div>
         {/* Slide 3 */}
      <div className="p-2">
            <div className="relative overflow-hidden rounded-lg">
              <img
                src={tattoo6}
                alt="Tattoo 3"
                className="w-full h-64 object-cover transition-transform duration-300 ease-in-out hover:scale-105"
              />
            </div>
          </div>
 {/* Slide 3 */}
  <div className="p-2">
            <div className="relative overflow-hidden rounded-lg">
              <img
                src={tattoo1}
                alt="Tattoo 3"
                className="w-full h-64 object-cover transition-transform duration-300 ease-in-out hover:scale-105"
              />
            </div>
          </div>
          {/* Add more slides as needed */}
        </Slider>
      </div>
     

       {/* Slider Section */}
       <div className="container mx-auto py-10 px-4">
        <h2 className="text-3xl font-bold mb-6  font-barricito text-center">Piercings.</h2>
        <Slider {...settings}>
          {/* Slide 1 */}
          <div className="p-2">
            <div className="relative overflow-hidden rounded-lg">
              <img
                src={piercing1}
                alt="Tattoo 1"
                className="w-full h-64 object-cover transition-transform duration-300 ease-in-out hover:scale-105"
              />
            </div>
          </div>
          {/* Slide 2 */}
          <div className="p-2">
            <div className="relative overflow-hidden rounded-lg">
              <img
                src={piercing2}
                alt="Tattoo 2"
                className="w-full h-64 object-cover transition-transform duration-300 ease-in-out hover:scale-105"
              />
            </div>
          </div>
          {/* Slide 3 */}
          <div className="p-2">
            <div className="relative overflow-hidden rounded-lg">
              <img
                src={piercing3}
                alt="Tattoo 3"
                className="w-full h-64 object-cover transition-transform duration-300 ease-in-out hover:scale-105"
              />
            </div>
          </div>
         {/* Slide 3 */}
      <div className="p-2">
            <div className="relative overflow-hidden rounded-lg">
              <img
                src={piercing4}
                alt="Tattoo 3"
                className="w-full h-64 object-cover transition-transform duration-300 ease-in-out hover:scale-105"
              />
            </div>
          </div>
         {/* Slide 3 */}
      <div className="p-2">
            <div className="relative overflow-hidden rounded-lg">
              <img
                src={piercing5}
                alt="Tattoo 3"
                className="w-full h-64 object-cover transition-transform duration-300 ease-in-out hover:scale-105"
              />
            </div>
          </div>
         {/* Slide 3 */}
      <div className="p-2">
            <div className="relative overflow-hidden rounded-lg">
              <img
                src={piercing6}
                alt="Tattoo 3"
                className="w-full h-64 object-cover transition-transform duration-300 ease-in-out hover:scale-105"
              />
            </div>
          </div>
          {/* Add more slides as needed */}
        </Slider>
      </div>


    </div>
  );
};

export default PortfolioPage;