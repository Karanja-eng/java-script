import React from 'react';

function Contact() {
  return (
    <div className="mt-8 text-center">
      <h2 className="text-3xl font-bold mb-4 animate-fadeInDown">Contact</h2>
      <p className="mb-8 animate-fadeInUp">
        Connect with the artist on social media:
      </p>
      <div className="flex justify-center space-x-6 animate-fadeInUp">
        <a 
          href="https://facebook.com/artist" 
          target="_blank" 
          rel="noopener noreferrer" 
          className="hover:text-yellow-500 transition"
        >
          Facebook
        </a>
        <a 
          href="https://WWW.instagram.com/mwangaza_tattoos_and_piercings?utm_source=qr&igsh=cTRyeHQ5YmY5Mnkw" 
          target="_blank" 
          rel="noopener noreferrer" 
          className="hover:text-yellow-500 transition"
        >
          Instagram
        </a>
        <a 
          href="https://twitter.com/artist" 
          target="_blank" 
          rel="noopener noreferrer" 
          className="hover:text-yellow-500 transition"
        >
          Twitter
        </a>
        <a 
          href="https://WWW.tiktok.com/@mwangazatattoospiercings?_t=ZM-8uVxRQbBSFj&_r=1" 
          target="_blank" 
          rel="noopener noreferrer" 
          className="hover:text-yellow-500 transition"
        >
          LinkedIn
        </a>
      </div>
    </div>
  );
}

export default Contact;
