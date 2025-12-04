import { iconPropTypes } from 'lucid-ui/dist/esm/components/Icon/AddURLIcon/AddURLIcon'
import React, {  useState } from 'react'
import {Book, Home, PersonStanding, PersonStandingIcon, SidebarIcon } from 'lucide-react' 
import {useNavigate} from 'react-router-dom'
import Sidebar from '../Components/Sidebar'
import Profile from '../subpages/profile'

export default function Dashboard(){
  const navigate = useNavigate('/sidebar')
  const [activeTab, setActiveTab] = useState('menu')

  const TabButton = ({ id, icon: Icon, label }) => (
    <button
    onClick={() => setActiveTab(id)}
    className={`flex items-center  gap-2 p-3 rounded-lg transition-colors
        ${activeTab === id ? 'bg-blue-400 text-white' : 'hover:bg-blue-300'}`}
    >
    <Icon size={30} />
    <span>{label}</span>
    </button>
);

  return(
    <div className='bg-blue-300  min-h-screen flex flex-col  pt-10'>
      <div className=' border-b gap-2  flex'>
        <TabButton id='menu'  icon={Book} label='Menu'/>
        <TabButton id='profile' icon={Home} label='Dashboard' />

    </div>
    <div >
        {activeTab === 'menu' && <Sidebar />}
        {activeTab === 'profile' && <Profile />}

        
    </div>

      
      
      
      
      
    </div>
  )
 
}