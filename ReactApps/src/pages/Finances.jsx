import { BookOpen, Download } from 'lucide-react'
import React , { useRef, useState} from 'react'
 export default function Finances(){
    const studentData = {
        name: "John Doe",
        studentId : "S123456",
        semester: "Jan_Apr 2025",
        fees: [
            {description: "Tuition Fee", amount: 30000 },
            {description: " Library Fee", amount: 2000 },
            {description: "Hostel Fee", amount: 10000 },
        
        ],
    }

    return(
        <div className='p-6 max-w-lg mx-auto bg-white rounded-xl shadow-md space-y-4'>
            <h1 className='text-2xl font-bold' > Fee Statement</h1>
            <p><strong>Name:</strong>{studentData.name}</p>
            <p><strong>Student ID:</strong>{studentData.studentId}</p>
            <p><strong>Semester:</strong>{studentData.semester}</p>
            <ul className='list-disc list-inside'>
                {studentData.fees.map((fee, index) => (
                    <li key={index}>
                        {fee.description}: KES {fee.amount.toLocaleString()}
                    </li>
                ))}
            </ul>
            <p className='font-bold'>Total: Kes {}</p>
            <button className='mt-4 px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700'>
                Download PDF
            </button>



        </div>
    )
    
 }