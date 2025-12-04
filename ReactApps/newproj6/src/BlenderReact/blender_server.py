import bpy
import asyncio
import websockets
import json

async def handle_connection(websocket, path):
    print("✅ Client connected:", websocket.remote_address)
    try:
        async for message in websocket:
            data = json.loads(message)
            cmd = data.get("command")
            print("📩 Received:", data)

            if cmd == "create_cube":
                size = data.get("size", 2)
                bpy.ops.mesh.primitive_cube_add(size=size)
                await websocket.send(json.dumps({"status": "ok", "action": "cube_created"}))

            elif cmd == "clear_scene":
                bpy.ops.object.select_all(action='SELECT')
                bpy.ops.object.delete(use_global=False)
                await websocket.send(json.dumps({"status": "ok", "action": "scene_cleared"}))

            elif cmd == "render":
                filepath = "C:\\temp\\react_render.png"
                bpy.context.scene.render.filepath = filepath
                bpy.ops.render.render(write_still=True)
                await websocket.send(json.dumps({"status": "ok", "action": "render_done", "path": filepath}))

            else:
                await websocket.send(json.dumps({"status": "error", "msg": "Unknown command"}))
    except Exception as e:
        print("❌ Connection error:", e)

async def main():
    print("🚀 Blender WebSocket server starting on ws://localhost:8765")
    async with websockets.serve(handle_connection, "localhost", 8765):
        await asyncio.Future()  # run forever

asyncio.run(main())
