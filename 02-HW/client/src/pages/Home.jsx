import { useState } from "react";
import { useNavigate } from "react-router-dom";

export default function Home() {
  const [roomId, setRoomId] = useState("");
  const navigate = useNavigate();

  const createRoom = async () => {
    const res = await fetch("http://localhost:3001/api/room", { method: "POST" });
    const data = await res.json();
    navigate(`/room/${data.roomId}`);
  };

  return (
    <div style={{ padding: 40 }}>
      <h1>Online Coding Interview</h1>

      <button onClick={createRoom}>Create Room</button>

      <br /><br />

      <input
        placeholder="Enter Room ID"
        value={roomId}
        onChange={(e) => setRoomId(e.target.value)}
      />
      <button onClick={() => navigate(`/room/${roomId}`)}>Join</button>
    </div>
  );
}
