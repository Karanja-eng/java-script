import React, { useEffect, useRef } from 'react'
import * as THREE from 'three'

function TerrainThreeJs({gridLat, gridLon, gridElevation }){
    const mountRef = useRef(null)

    useEffect(() => {
        const scene = new THREE.Scene()
        const camera = new THREE.PerspectiveCamera(75, window.innerWidth / 
            window.innerHeight, 0.1, 1000
        )
        const renderer = new THREE.WebGLRenderer()

        renderer.setSize(window.innerWidth, window.innerHeight)
        mountRef.current.appendChild(renderer.domElement)

        //create Terrain Geometry
        const geometry = new THREE.PlaneGeometry(
            gridLat.length, gridLon.length, gridLat.length - 1, gridLon.length - 1
        )

        //set elevation data as vetex heights
        for (let i = 0; i < geometry.vertices.length; i++){
            geometry.vertices[i].z = gridEleveation[Math.floor(i / gridLat.length)][i % gridLat.length]
        }
        const material = new THREE.MeshBasicMaterial({color: 0x8fbc8f, wireframe: true})
        const terrain = new THREE.Mesh(geometry, material)
        scene.add(terrain)

        camera.getWorldPosition.z = 100

        const animate = () => {
            requestAnimationFrame(animate)
            terrain.rotation.x += 0.01
            terrain.rotation.y += 0.01
            render.render(scene, camers)
        }
        animate()

        return () => mountRef.current.removeChild(renderer.domElement)
    }, [gridLat, gridLon, gridElevation])

    return <div ref={mountRef}></div>
}
export default TerrainThreeJs