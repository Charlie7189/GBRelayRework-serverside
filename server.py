from aiohttp import web
import socketio

roomPeers = {}
sio = socketio.AsyncServer(cors_allowed_origins="*")
app = web.Application()
sio.attach(app)

@sio.on("broadcast")
async def broadcast(sid, message):
    print("[+] Message ", message["data"]," to room ",message['room']," received from ", message["myGB"],".")
    await sio.emit(message["room"], {'data':message["data"], 'sender':message["myGB"], 'receivers':roomPeers[message["room"]],'room':message["room"] })

@sio.on("join")
async def join(sid, message):
    print("[+] Room ", message["room"]," joined. For ", message["myGB"])
    if message["room"] in roomPeers:
        roomPeers[message["room"]] += ";"+message["myGB"]
    else:
        roomPeers[message["room"]] = message["myGB"]
    await sio.emit(message["room"], {'data': roomPeers[message["room"]], 'receivers':roomPeers[message["room"]],'room':message["room"]})

@sio.event
async def connect(sid, msg):
    print("[+] SID ",sid," connected.")

if __name__ == '__main__':
    web.run_app(app)
