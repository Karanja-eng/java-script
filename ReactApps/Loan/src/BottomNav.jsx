// src/components/VideoFeed.jsx  
import React from 'react';  

const videos = [  
    {  
        id: 1,  
        title: 'First Video',   
        url: 'https://www.w3schools.com/html/mov_bbb.mp4' // Add your sample video url  
    },  
    {  
        id: 2,  
        title: 'Second Video',   
        url: 'https://www.w3schools.com/html/mov_bbb.mp4' // Add your sample video url  
    }  
];  

const VideoFeed = () => {  
    return (  
        <div className="flex flex-col items-center">  
            {videos.map((video) => (  
                <div key={video.id} className="mb-8 w-full max-w-md">  
                    <video className="w-full" controls>  
                        <source src={video.url} type="video/mp4" />  
                    </video>  
                    <h3 className="mt-2 text-lg font-semibold">{video.title}</h3>  
                </div>  
            ))}  
        </div>  
    );  
}  

export default VideoFeed;