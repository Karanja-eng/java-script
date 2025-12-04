import React, { useState, useEffect } from 'react'
import { MenuIcon } from 'lucide-react'
import Payments from '../pages/Payments';  
import Finances from '../pages/Finances';  
import NewsPostingPage from '../pages/ClassReports';  
import Homeworks from '../pages/Homeworks';  
import Results from '../pages/Results';  
import Activities from '../pages/Activities';  
import SchoolFee from '../subpages/SchoolFee'
import ActivityPaymentPage from '../subpages/Activity'
import TuitionPayment from '../subpages/Tuition';
import Profile from '../subpages/profile'

const SidebarContent = ({ isOpen, toggleSidebar, activePage, setActivePage }) => {
    const links = [
        { to: '/', label: "Profile" },
        { to: '/payments', label: "Payments" },
        { to: '/statements', label: "Statement" },
        { to: '/results', label: "Results" },
        { to: '/activities', label: "Activities" },
        { to: '/reports', label: "Announcements" },
        { to: '/homeworks', label: "Homeworks" },




    ];

    // Removed duplicate state declaration for activePage

    return (
        <div className={`transition-all duration-500 ease-in-out bg-blue-950 
            text-white h-full z-50 ${isOpen ? 'w-64' : 'w-10'} overflow-auto md:overflow-visible
             fixed md:relative top-0 left-0`}>
            <div className='p-2 font-bold text-lg flex items-center justify-between 
                border-b border-gray-700'>
                <span className='pl-2'>{isOpen ? 'Pages' : 'P'}</span>
                <button className='md:hidden pr-2 ' onClick={toggleSidebar}><MenuIcon /></button>
            </div>
            <ul>
                {links.map(link => (
                    <li key={link.to}
                        className={`p-2 hover:bg-blue-700 
                            ${activePage === link.to ? 'bg-blue-400' : ''}`}>
                        <button
                            onClick={() => {
                                setActivePage(link.to); // Update the active page
                                if (window.innerWidth < 768) toggleSidebar(); // Close sidebar on small screens
                            }}
                            className="w-full text-left "
                        >
                            {isOpen ? link.label : link.label[0]}
                        </button>
                    </li>
                ))}
            </ul>
        </div>
    );
}

export default function Sidebar(){
    const [ sidebarOpen, setSidebarOpen] = useState(window.innerWidth >= 768)

    useEffect(() => {
        const handleResize = ()  => {
            setSidebarOpen(window.innerWidth >= 768)
        }
        window.addEventListener('resize', handleResize)
        return () => window.removeEventListener('resize', handleResize)
    }, [])

    const toggleSidebar = () => setSidebarOpen(prev => !prev)

    const [currentPage, setCurrentPage] = useState('/');

    const renderPage = () => {
        switch (currentPage) {
            case '/':
                return <Profile />;
            case '/payments':
                return <Payments />;
            case '/statements':
                    return <Finances />
            case '/results':
                return <Results />;
            case '/activities':
                    return <Activities />;
            case '/reports':
                        return <NewsPostingPage />;
            case '/homeworks':
                            return <Homeworks />
            
            default:
                return <Profile />;
        }
    };

    return (
        <div className='flex h-screen overflow-auto bg-blue-300'>
            <SidebarContent 
                isOpen={sidebarOpen} 
                toggleSidebar={toggleSidebar} 
                activePage={currentPage} 
                setActivePage={setCurrentPage} 
            />
            <div className='flex-1 ml-0 md:ml-64 transition-all duration-500'>
                {/* topbar with hamburger menu */}
                <div className='md:hidden p-4 shadow bg-white sticky top-0 z-40 flex items-center'>
                    <button onClick={toggleSidebar} className='text-2xl'>
                        <MenuIcon />
                    </button>
                    <h1 className='px-16 mr-4 text-lg font-medium'>Pages</h1>
                    
                </div>
                {/* Main content */}
                <div className='p-8'>
                    {renderPage()}
                </div>
            </div>
        </div>
    );

}