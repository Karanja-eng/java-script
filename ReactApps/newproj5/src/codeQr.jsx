import React from 'react';
import { QRCodeCanvas } from 'qrcode.react';

const BusinessCardCode = () => {
  // Replace with your website's URL
  const websiteUrl = "http://192.168.192.1:3000http://192.168.192.1:3000";

  return (
    <div className="flex flex-col items-center p-4 bg-gray-900 rounded-lg shadow-lg">
      <QRCodeCanvas 
        value={websiteUrl} 
        size={200} 
        bgColor="black" 
        fgColor="white"  // Use a contrasting color for your black theme
        level="H"
        includeMargin={true}
      />
      <p className="mt-4 text-white text-center">Scan to visit the website</p>
    </div>
  );
};

export default BusinessCardCode;
