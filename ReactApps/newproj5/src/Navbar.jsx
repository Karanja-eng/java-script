import React from 'react';
import { Link, NavLink } from 'react-router-dom';



function Navbar() {
  return (
    <nav className="bg-red-900  p-4 shadow-lg fixed top-0 w-full z-10 flex
     flex-wrap justify-center rounded">
        
     <div className='flex '>
      <div className="text-xl font-bold text-red-600 font-serif" 
      >
          <Link to="/">MWANGAZA ARTS.</Link>
        </div>
      
        </div>
      <div className="container mx-auto pt-2 flex justify-center">
        
        <div className="space-x-4">
          <NavLink 
            to="/" 
            className={({ isActive }) => isActive ? "text-red-500 font-plexSerif font-bold" : "hover:text-red-500"}
          >
            Home
          </NavLink>
          <NavLink 
            to="/portfolio" 
            className={({ isActive }) => isActive ? "text-red-500 font-plexSerif font-bold" : "hover:text-red-500"}
          >
            Portfolio
          </NavLink>
          <NavLink 
            to="/contact" 
            className={({ isActive }) => isActive ? "text-red-500 font-plexSerif font-bold" : "hover:text-red-500"}
          >
            Contact
          </NavLink>
          <NavLink 
            to="/booking" 
            className={({ isActive }) => isActive ? "text-red-500 font-plexSerif font-bold" : "hover:text-red-500"}
          >
            Booking
          </NavLink>
        </div>
      </div>
    </nav>
  );
}

export default Navbar;
