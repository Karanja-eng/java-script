import React, { useState, useEffect, useCallback} from 'react'

import image1 from './assets/-1968152686.jpg'
import image2 from './assets/-506711947.jpg'
import image3 from './assets/-997986599.jpg'
import image4 from './assets/1717375361.jpg'
import image5 from './assets/1771442434.jpg'

const images = [image1, image2,image3, image4, image5]
const IMAGE_SIZE = 200
const isOverlapping = (newPos, existingPositions) => {
    for (let pos of existingPositions) {
        if (
            newPos.left < pos.left + IMAGE_SIZE &&
            newPos.left + IMAGE_SIZE > pos.left && 
            newPos.top < pos.top + IMAGE_SIZE &&
            newPos.top + IMAGE_SIZE > pos.top

        ){
            return true
        }
        
    }
    return false
}

//Funtion to generate a random position in percentages 

const getRandomPosition = (existingPositions, containerWidth, containerHeight) => {
   let newPos 
   let attempts = 0
   const maxAttempts = 100

   do {
    const left = Math.floor(Math.random() * (containerWidth - IMAGE_SIZE))
    const top = Math.floor(Math.random() * (containerHeight - IMAGE_SIZE))
    newPos = { left, top }
    attempts++

   }while (isOverlapping(newPos, existingPositions) && attempts < maxAttempts)
    return newPos
}
const RandomImageGallery = () => {
    const [positions, setPositions] = useState([])
    const [dimensions, setDimensions] = useState({
        width: window.innerWidth,
        height: window.innerHeight,
    })
    const computePositions = useCallback(() => {
        const newPositions = []
        for (let i = 0; i < images.length; i++){
            newPositions.push(getRandomPosition(newPositions, dimensions.width,dimensions.height))
        }
        setPositions(newPositions)
    }, [dimensions])

    useEffect(() => {
        const handleResize = () => {
            setDimensions({ width: window.innerWidth, height: window.innerHeight })
        }
        window.addEventListener('resize', handleResize)
        computePositions()

        return () => {
            window.removeEventListener('resize', handleResize)
        }
        
    }, [computePositions])

    useEffect(() => {
        computePositions()
    }, [dimensions, computePositions])

    return (
        <div className='overflow-y-auto p-5 relative w-full h-screen bg-black
        overflow-hidden'>{images.map((img, index) => (
            <div key={index} 
            className='absolute transition_transform duration-300
            ease-in-out transform hover:scale-110' style={{
                top:positions[index]?.top,
                left:positions[index]?.left,
                width:`${IMAGE_SIZE}px`,
                height:`${IMAGE_SIZE}px`,

            }}
            ><img
            src={img}
            alt={`Image ${index}`}
            className='w-full h-full object-cover rounded-lg shadow-lg animate-fade-in'/></div>
        ))}</div>
    )
}
export default RandomImageGallery


