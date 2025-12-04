import React, {  useState } from 'react'
import {Book, Home, PersonStanding, PersonStandingIcon, SidebarIcon } from 'lucide-react' 

import Sidebar from '../Components/Sidebar2'
import Profile from '../subpages/profile'

export default function Dashboard(){
 
  const [activeTab, setActiveTab] = useState('profile')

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
            <TabButton id='menu'  icon={Book} label='Menu'/>
            <TabButton id='profile' icon={Home} label='Dashboard' />

        </div>
        </section>
      <div >
          {activeTab === 'menu' && <Sidebar />}
          {activeTab === 'profile' && <Profile />}
        </div>
      </div>
  </div>
  )
 
}