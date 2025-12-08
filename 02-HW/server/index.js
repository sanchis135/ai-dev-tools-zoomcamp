import express from "express";
import http from "http";
import { Server } from "socket.io";
import cors from "cors";
import { v4 as uuidv4 } from "uuid";

const app = express();
app.use(cors());

const server = http.createServer(app);
const io = new Server(server, {
  cors: { origin: "*" },
});

const rooms = {};

// ✅ Health check
app.get("/health", (req, res) => {
  res.json({ status: "ok" });
});

// ✅ Create room
app.post("/api/room", (req, res) => {
  const roomId = uuidv4();
  rooms[roomId] = { code: "" };
  res.json({ roomId });
});

io.on("connection", (socket) => {
  console.log("User connected:", socket.id);

  socket.on("join-room", ({ roomId }) => {
    socket.join(roomId);
    socket.emit("sync-code", rooms[roomId]?.code || "");
  });

  socket.on("code-change", ({ roomId, code }) => {
    rooms[roomId].code = code;
    socket.to(roomId).emit("code-update", code);
  });

  socket.on("disconnect", () => {
    console.log("User disconnected:", socket.id);
  });
});

server.listen(3001, () => {
  console.log("✅ Server running on http://localhost:3001");
});
