import React , { useState} from 'react'
const Activities = () => {
    const [newsList, setNewsList] = useState([])
    const [title, setTitle] = useState("")
    const [content, setContent] = useState("")

    const handlePost = () => {
        if (title.trim() === "" || content.trim() === "") return
        const newPost = { 
            id: Date.now(), 
            title, 
            content, 
            date: new
            Date().toLocaleString(),
        }
    setNewsList([newPost, ...newsList])
        setTitle("")
        setContent("")
}
return (
    <div className='max-w-2xl mx-auto p-6 bg-white shadow rounded space-y-6'>
        <h2 className='text-2xl font-bold'>Activities </h2>
        <div className='space-y-4'>
            <input type='text' placeholder='News Title' value={title}
                onChange={(e) => setTitle(e.target.value)}
                    className='w-full p-2 border-gray-300 rounded' />
            <textarea placeholder='News Content'
                value={content}
                onChange={(e) => setContent(e.target.value)}
                className='w-full p-2 border border-gray-300 rounded h-32' />
                <button onClick={handlePost}
                    className='bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700'
                    >Post Activities</button>
                    <div>
                        <h3 className='text-xl font-semibold mb-2 '>Recent Activities</h3>
                        {newsList.length === 0 ? (
                            <p className='text-gray-500'>No Activities Posted yet</p>
                        ) : (<ul className='space-y-4'>
                            {newsList.map((news) => (
                                <li key={news.id} className='border-b pb-2'>
                                    <h4 className='font-bold'>{news.title}</h4>
                                    <p className='text-sm text-gray-600'>{news.date}</p>
                                    <p>{news.content}</p></li>
                                ))}</ul>)}
                    </div>

        </div>
    </div>

)
}
export default Activities
