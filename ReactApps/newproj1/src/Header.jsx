import { PlusSquare,Heart, MessageCircle} from 'lucide-react'
import { useState } from 'react'

export default function Header(){

    const [activetab,setActiveTab] = useState('sell')
    return(
    <div className='flex justify-between items-center p-4 border-b'>
        <div className=''></div>
        <div className='flex  font-bold '>
            <button className={`pb-4 px-4 ${activetab === 'sell' ? 'border-b-2 border-blue-500' : ''}`}
            onClick={() => setActiveTab('sell')}>Sell</button>
            
        </div>
       
    </div> )
        
}