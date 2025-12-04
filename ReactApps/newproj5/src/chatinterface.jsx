import React, { useState} from 'react'
const ChatInterface = () => {
    const [messages, setMessages] = useState([])
    const [input, setInput] = useState([])

    const handleSend = (e) => {
        e.preventDefault()
        if (!input.trim()) return

        //Adding customers message
        const customerMessage = {
            text: input,
            sender: 'customer',
            timestamp: new Date().toLocaleTimeString(),
        }
        setMessages([...messages, customerMessage])
        setInput('')
        // optionally simulate an artists reply after a delay
        setTimeout(() => {
            const artistReply = {
                text: "Thank you for your message, i'll get back to yoou shortly.",
                sender: 'artist',
                timestamp: new Date().toLocaleTimeString(),
            }
            setMessages((prevMessages) => [...prevMessages, artistReply])
        }, 1500)


    }
    return(
        <div className=' '>
        <div className='max-w-md mx-auto h-96 bg-red-900 p-4 rounded shadow-lg flex flex-col '>
            <div className='flex-1 overflow-y-auto mb-4'>{messages.map((msg,index) => (
                <div key={index} className={`mb-2 flex ${msg.sender === 'customer' ? 'justify-end' : 'justify-start'}`}>
                    <div className={`p-2 rounded ${msg.sender === 'customer' ? 'bg-black text-white' : 'bg-black font-bold font-plexSerif text-green-600'}`}>
                        <p>{msg.text}</p>
                        <span className='text-xs text-white'>{msg.timestamp}</span>
                    </div>
                </div>
            ))}</div>
            <form onSubmit={handleSend} className='flex  rounded-r  justify-center'>
                <input
                    type = "text"
                    value = {input}
                    onChange = {(e) => setInput(e.target.value)} 
                    placeholder='Type your mesage....'
                    className='"flex  p-2 rounded-r bg-black text-white focus:outline-none'
                    />
                <button 
                type="submit"
                className='p-2 bg-yellow-500 text-black rounded-r hover:bg-yellow-600'>
                    Send
                </button>
            </form>
        </div>
        </div>
    )
}
export default ChatInterface