import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { socket } from "../socket";
import CodeMirror from "@uiw/react-codemirror";
import { javascript } from "@codemirror/lang-javascript";
import { python } from "@codemirror/lang-python";

export default function Room() {
  const { roomId } = useParams();
  const [code, setCode] = useState("");
  const [lang, setLang] = useState("js");
  const [output, setOutput] = useState("");

  useEffect(() => {
    socket.emit("join-room", { roomId });

    socket.on("sync-code", setCode);
    socket.on("code-update", setCode);

    return () => socket.off();
  }, [roomId]);

  const onChange = (value) => {
    setCode(value);
    socket.emit("code-change", { roomId, code: value });
  };

  const runCode = async () => {
    setOutput("");

    if (lang === "js") {
      try {
        const result = eval(code);
        setOutput(String(result));
      } catch (e) {
        setOutput(e.message);
      }
    }

    if (lang === "py") {
      const pyodide = await window.loadPyodide();
      const result = await pyodide.runPythonAsync(code);
      setOutput(String(result));
    }
  };

  return (
    <div style={{ padding: 20 }}>
      <h2>Room: {roomId}</h2>

      <select onChange={(e) => setLang(e.target.value)}>
        <option value="js">JavaScript</option>
        <option value="py">Python</option>
      </select>

      <CodeMirror
        value={code}
        height="400px"
        extensions={[lang === "js" ? javascript() : python()]}
        onChange={onChange}
      />

      <button onClick={runCode}>Run</button>
      <pre>{output}</pre>
    </div>
  );
}
