import React, { useState } from 'react'
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend } from 'recharts'

export default function StudentResultPage(){
    const [results , setResult] = useState([
        { name: 'John', subject: 'Math', score: 75, date: '2025-01-10'},
        { name: 'John', subject: 'Science', score: 80, date: '2025-01-10'},
        { name: 'John', subject: 'English', score: 90, date: '2025-01-10'},
        { name: 'John', subject: 'Math', score: 20, date: '2025-02-30'},
        { name: 'John', subject: 'Science', score: 30, date: '2025-02-30'},
        { name: 'John', subject: 'English', score: 25, date: '2025-02-30'},
        { name: 'John', subject: 'Math', score: 50, date: '2025-03-30'},
        { name: 'John', subject: 'Science', score: 60, date: '2025-03-30'},
        { name: 'John', subject: 'English', score: 70, date: '2025-03-30'},
        { name: 'John', subject: 'Math', score: 82, date: '2025-04-30'},
        { name: 'John', subject: 'Science', score: 60, date: '2025-04-30'},
        { name: 'John', subject: 'English', score: 50, date: '2025-04-30'},



    ])
    const [formData, setFormData] = useState({
        name: "", subject: "", score: "", date: "" })

    const handleSubmit = (e) => {
        e.preventDefault()
        setResult([ ...results, { ...formData, score:Number(formData.score)
        }])
        
        setFormData({ name: "", subject: "", score: "", date: ""  })
    }

    //collect all subjects 
    const subjects = [...new Set(results.map(r => r.subject))]

    // Group scores by date and subjects
    const grouped = {}

    results.forEach(({date, subject, score }) => {
        if (!date || isNaN(score)) return
        if (!grouped[date]) grouped[date] = {}
        if (!grouped[date][subject])grouped[date][subject] = {total: 0, count: 0}
        grouped[date][subject].total += Number(score)
        grouped[date][subject].count += 1
    })

    //Prepare chart data
    const chartData = Object.entries(grouped).map(([date, subjectsObj]) => {
        const entry = { date }
        subjects.forEach(sub => {
            if (subjectsObj[sub]){
                entry[sub] = parseFloat((subjectsObj[sub].total / 
                    subjectsObj[sub].count
                ).toFixed(2))
            }
        })
        return entry
    })
    
    
    for (const [date, { total, count }]
        of Object.entries(grouped)) {
            chartData.push({
                date,
                average: parseFloat((total / count).toFixed(2))
            })
        }
    console.log("Chart Data", chartData)

    return(
        <div className='p-4 max-w-4xl mx-auto'>
            <h1 className='text-xl font-bold mb-4'>Student Results</h1>
            <form onSubmit={handleSubmit} className='grid grid-cols-4 gap-4 mb-6'>
                <input type='text' placeholder='Name' value={formData.name}
                    onChange={e => setFormData({ ...formData, name:e.target.value})} required />
                <input type='text' placeholder='Subject' value={formData.subject}
                    onChange={e => setFormData({ ...formData, subject:e.target.value})} required />
                <input type='number' placeholder='Score' value={formData.score}
                    onChange={e => setFormData({ ...formData, score:e.target.value})} required />
                <input type='date' value={formData.date}
                    onChange={e=> ({ ...formData, date:e.target.value})}  />
                <button type='submit' className='col-span-4 bg-blue-500 txt-white p-2 rounded'>submit</button>
            </form>
            <table className='w-full border mb-6'>
                <thead>
                    <tr className='bg-gray-100'>
                        <th>Name</th>
                        <th>Subject</th>
                        <th>Score</th>
                        <th>Date</th>


                    </tr>
                </thead>
                <tbody>
                    {results.map((res, i) => (
                        <tr key={i} className='text-center border-t'>
                            <td>{res.name}</td>
                            <td>{res.subject}</td>
                            <td>{res.score}</td>
                            <td>{res.date}</td>

                        </tr>

                    ))}
                </tbody>
            </table>
            <section className='bg-white'>
            <h2 className='text-lg font-semibold mb-2'>Performance Trend</h2>
            <LineChart width={600} height={300} data={chartData} >
                <CartesianGrid strokeDasharray='3 3' />
                <XAxis dataKey='date' />
                <YAxis />
                <Tooltip />
                <Legend />
                {subjects.map((sub, index) => (
                    <Line 
                    key={sub}
                    type='monotone'
                    dataKey={sub}
                     stroke= {['#8884d8', '#82ca9d', '#ff7300', '#ff0000'][index % 4]}
                     name={sub}
                     strokeWidth={2}
                     dot={{r: 3}}
                     />

                ))}
                
            </LineChart>
            </section>
        </div>
    )

}