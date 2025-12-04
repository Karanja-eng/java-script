import React, {  useState } from 'react'
import {Book, Home, PersonStanding, PersonStandingIcon, SidebarIcon } from 'lucide-react' 

import Activity from '../subpages/Activity'
import SchoolFee from '../subpages/SchoolFee'
import Tuition from '../subpages/Tuition'

export default function Payments(

    
){
 
  const [activeTab, setActiveTab] = useState('schoolfee')

  const TabButton = ({ id, icon: Icon, label }) => (
    <button
    onClick={() => setActiveTab(id)}
    className={`flex items-center  gap-2 p-3 rounded-lg transition-colors
        ${activeTab === id ? 'bg-blue-400 text-white' : 'hover:bg-blue-300'}`}
    >
    <Icon size={20} />
    <span>{label}</span>
    </button>
);

  return(
    <div>
      <div className='bg-blue-100  min-h-screen flex flex-col  pt-10'>
        <section className=' w-full flex flex-col  justify-center Sitems-center  '>
          <div className='   justify-center  flex items-center'>
            <TabButton id='schoolfee'  icon={Book} label='School Fees'/>
            <TabButton id='activity' icon={Home} label='Activity' />
            <TabButton id='tuition' icon={Home} label='Tuition' />


        </div>
        </section>
      <div >
          {activeTab === 'schoolfee' && <SchoolFee />}
          {activeTab === 'activity' && <Activity />}
          {activeTab === 'tuition' && <Tuition />}

        </div>
      </div>
  </div>
  )
 
}