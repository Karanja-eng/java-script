

// src/ContactPage.js
import React from 'react';
import { Facebook, Instagram,   Mail, Phone } from 'lucide-react';
import {FaTiktok, FaWhatsapp } from 'react-icons/fa'
import BusinessCardCode from './codeQr';
const ContactPage = () => {
  return (
    <div className="w-full min-h-screen  flex flex-col items-center  p-4">
      
      <h2 className="text-4xl font-bold font-barricito mb-8">Contact Me</h2>
       
      
      {/* Contact Information */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-8 w-full max-w-4xl">
        {/* Social Icons */}
       <div className="bg-red-900 p-6 pb-4 rounded-lg shadow-md flex flex-col items-center gap-6">
          <h3 className="text-2xl font-semibold font-mono ">Follow Me</h3>
          <div className="flex gap-6">
            <a
              href="https://facebook.com"
              target="_blank"
              rel="noreferrer"
              className="text-white hover:text-red-600 transition-colors"
            >
              <Facebook size={32} />
            </a>
            <a
              href="https://WWW.instagram.com/mwangaza_tattoos_and_piercings?utm_source=qr&igsh=cTRyeHQ5YmY5Mnkw" 
              target="_blank"
              rel="noreferrer"
              className="text-white hover:text-red-600 transition-colors"
            >
              <Instagram size={32} />
            </a>
            <a
              href="https://WWW.tiktok.com/@mwangazatattoospiercings?_t=ZM-8uVxRQbBSFj&_r=1"
              target="_blank"
              rel="noreferrer"
              className="text-white hover:text-red-600 transition-colors"
            >
              <FaTiktok size={32} />
            </a>
            <a
              href="https://ticktock.com"
              target="_blank"
              rel="noreferrer"
              className="text-white hover:text-red-600 transition-colors"
            >
              <FaWhatsapp size={32} />
            </a>
          </div>
        </div>
        {/* Quick Contact Info */}
        <div className="bg-red-900 p-6 rounded-lg shadow-md flex flex-col gap-4">
          <h3 className="text-2xl font-semibold mb-4">Get in Touch</h3>
         
          <div className="flex items-center gap-3">
            <Phone className="text-white" />
            <span className="text-white">+254728532757</span>
          </div>
        </div>

       
      </div>
      <div className='mt-12'>
        <BusinessCardCode />
      </div>
    </div>
  );
};

export default ContactPage;