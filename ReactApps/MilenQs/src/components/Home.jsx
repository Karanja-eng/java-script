

import React, { useState, useRef } from 'react';
import { Camera, Save, Edit3, FileText, Layout, Grid } from 'lucide-react';
import MainTab from './mainTab';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip } from 'recharts';

const StructuralAnalysisApp = () => {
  const [activeTab, setActiveTab] = useState('scan');
  const [activeSubTab, setActiveSubTab] = useState("")
  const canvasRef = useRef(null);
  
  // Mock data for demonstration
 
  const renderCanvas = () => {
    const canvas = canvasRef.current;
    if (canvas) {
      const ctx = canvas.getContext('2d');
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      // Drawing logic will go here
    }
  };

 
   
  return(
    <>
    <div className=' bg-slate-600  p-3 border-b-2 border-black'>
                <h1 className=' text-4xl text-white font-mono'>Milen.</h1>
        </div>
    <MainTab />
        
        </>
  )
};

export default StructuralAnalysisApp;