import React, { useRef, useEffect} from 'react'

function GridMap({gridLat, gridLon, gridElevation}){
    const canvasRef = useRef(null)

    useEffect( () => {
        const canvas = canvasRef.current
        const ctx = canvas.getContext("2d")

        //clear canvas
        ctx.clearRect(0, 0, canvas.width, canvas.height)

        //Draw grid Lines
        for (let i =0; i < gridLat.length; i++){
            for (let j = 0; j < gridLon.length; j++){
                ctx.fillStyle = `rgba(0, 0, 255, ${gridElevation[i][j] / 100})` // color based on elevation
                ctx.fillRect(i * 10, j * 10, 10, 10) //Grid cell size : 10px x 10px
            }
        }
    }, [gridLat, gridLon, gridElevation])
    return <canvas ref={canvasRef} width={500} height={500} />
}
export default Gridmap