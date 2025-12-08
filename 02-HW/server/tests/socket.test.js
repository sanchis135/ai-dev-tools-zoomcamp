import { describe, it, expect } from "vitest";
import io from "socket.io-client";

const URL = "http://localhost:3001";

describe("WebSocket", () => {
  it("broadcasts code changes", async () => {
    const c1 = io(URL);
    const c2 = io(URL);

    c1.emit("join-room", { roomId: "test" });
    c2.emit("join-room", { roomId: "test" });

    await new Promise((resolve) => {
      c2.on("code-update", (code) => {
        expect(code).toBe("hello");
        c1.disconnect();
        c2.disconnect();
        resolve();
      });

      c1.emit("code-change", { roomId: "test", code: "hello" });
    });
  });
});
