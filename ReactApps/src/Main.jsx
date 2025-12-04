import React, { useState} from 'react'
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import Login from './pages/Login'
import Dashboard from './pages/Dashboard'
import Activities from './pages/Activities'
import ClassReports from './pages/ClassReports'
import Finances from './pages/Finances'
import Website from './pages/WebsitePage'
import SignIn from './pages/SignIn'
import Results from './pages/Results'
import Payments from './pages/Payments'
import Homeworks from './pages/Homeworks'
import SchoolFeePage from './subpages/SchoolFee'
import ActivityPaymentPage from './subpages/Activity'
import TuitionPayment from './subpages/Tuition'
import Sidebar from './Components/Sidebar2'
import Profile from './subpages/profile'




export default function Main(){
    const [isSignedIn , setIsSignedIn] = useState(false)
    const [isLoggedin, setIsLoggedin] = useState(false)

    return (
        <Router>
            <Routes>
                <Route path='/' element={  <Website /> }
                /> 
                <Route path="/signIn" element={<SignIn onSignIn={() =>
                    setIsSignedIn(true)}  />  } />
                <Route path="/login" element={<Login onLogin={() =>
                    setIsLoggedin(true)}  />  } />
                <Route path="/dashboard" element={ isLoggedin ? <Dashboard /> : 
                    <Navigate to='/' /> } /> 
                <Route path="/activities" element={ isLoggedin ? <Activities /> : 
                    <Navigate to='/' /> } /> 
                <Route path="/ClassReports" element={ isLoggedin ? <ClassReports /> : 
                    <Navigate to='/' /> } /> 
                <Route path="/Finances" element={ isLoggedin ? <Finances /> : 
                    <Navigate to='/' /> } /> 
                <Route path="/Homeworks" element={ isLoggedin ? <Homeworks /> : 
                    <Navigate to='/' /> } /> 
                <Route path="/Payments" element={ isLoggedin ? <Payments /> : 
                    <Navigate to='/' /> } /> 
                <Route path="/Results" element={ isLoggedin ? <Results /> : 
                    <Navigate to='/' /> } /> 
                <Route path="/schoolfee" element={ isLoggedin ? <SchoolFeePage /> : 
                    <Navigate to='/' /> } /> 
                <Route path="/activityfee" element={ isLoggedin ? <ActivityPaymentPage /> : 
                    <Navigate to='/' /> } />
                <Route path="/tuitionfee" element={ isLoggedin ? <TuitionPayment /> : 
                    <Navigate to='/' /> } />
                <Route path="/sidebar" element={ isLoggedin ? <Sidebar /> : 
                    <Navigate to='/' /> } />
                <Route path="/profile" element={ isLoggedin ? <Profile /> : 
                    <Navigate to='/' /> } />
            </Routes>
        </Router>
    )

}