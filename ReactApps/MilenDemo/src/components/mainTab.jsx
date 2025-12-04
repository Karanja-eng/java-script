
import React, {useState} from 'react'
import {Camera, FileText} from 'lucide-react'
import AutomaticPage from './Automatic';
import Manualpage from './Manual';
function MainTab(){
    const [activeTab, setActiveTab] = useState('manual')

    const TabButton = ({ id, icon: Icon, label }) => (
        <button
        onClick={() => setActiveTab(id)}
        className={`flex items-center  gap-2 p-3 rounded-lg transition-colors
            ${activeTab === id ? 'bg-blue-600 text-white' : 'hover:bg-gray-100'}`}
        >
        <Icon size={30} />
        <span>{label}</span>
        </button>
    );

    return (
        <>
        
        <div className='bg-slate-600 border-b gap-2  flex'>
            <TabButton id='manual'  icon={FileText} label='Manual'/>
            <TabButton id='automatic' icon={Camera} label='Automatic' />

        </div>
        <div >
            {activeTab === 'automatic' && <AutomaticPage />}
            {activeTab === 'manual' && <Manualpage />}

            
        </div>
        

        

        
        </>
        
            
    )}
export default MainTab