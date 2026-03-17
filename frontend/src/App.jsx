import { useState } from "react";
import "./index.css";

function App() {
  const [command, setCommand] = useState("");
  const [response, setResponse] = useState("Jarvis ready hai.");
  const [state, setState] = useState("idle");
  const [heardText, setHeardText] = useState("");
  const [activeWindow, setActiveWindow] = useState(null);

  const sendCommand = async () => {
    if (!command.trim()) return;

    setState("thinking");

    try {
      const res = await fetch("http://127.0.0.1:8000/command", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ text: command })
      });

      const data = await res.json();

      setResponse(data.message || "Done");
      setState(data.state || "idle");
      setHeardText(command);
    //   //setActiveWindow(data.active_window || null);
      setCommand("");
    // eslint-disable-next-line no-unused-vars
    } catch (error) {
      setResponse("Backend connection failed");
      setState("idle");
      setActiveWindow(null);
    }
  };

  const startListening = async () => {
    setState("listening");
    setResponse("Listening...");

    try {
      const res = await fetch("http://127.0.0.1:8000/listen");
      const data = await res.json();

      setHeardText(data.heard_text || "");
      setResponse(data.message || "No response");
      setState(data.state || "idle");
      setActiveWindow(data.active_window || null);
    // eslint-disable-next-line no-unused-vars
    } catch (error) {
      setResponse("Voice listening failed");
      setState("idle");
      setActiveWindow(null);
    }
  };

  const getAvatarEmoji = () => {
    switch (state) {
      case "listening":
        return "👂";
      case "thinking":
        return "🤔";
      case "speaking":
        return "🗣️";
      case "executing":
        return "⚡";
      default:
        return "🙂";
    }
  };

  return (
    <div className="app">
      <h1 className="title">Jarvis Desktop Assistant</h1>

      <div className="avatar-section">
        <div className={`avatar avatar-${state}`}>
          <span>{getAvatarEmoji()}</span>
        </div>
        <p className="state-text">State: {state}</p>
      </div>

      <div className="response-box">
        <strong>Assistant:</strong>
        <p>{response}</p>

        {heardText && (
          <>
            <strong>You said:</strong>
            <p>{heardText}</p>
          </>
        )}

        {activeWindow?.title && (
          <>
            <strong>Active Window:</strong>
            <p>{activeWindow.title}</p>
          </>
        )}

        {activeWindow?.app && (
          <>
            <strong>Detected App:</strong>
            <p>{activeWindow.app}</p>
          </>
        )}

        {activeWindow?.site && (
          <>
            <strong>Detected Site:</strong>
            <p>{activeWindow.site}</p>
          </>
        )}
      </div>

      <div className="command-box">
        <input
          type="text"
          placeholder="Command likho... example: chrome kholo"
          value={command}
          onChange={(e) => setCommand(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") sendCommand();
          }}
        />
        <button onClick={sendCommand}>Send</button>
        <button onClick={startListening}>🎤 Mic</button>
      </div>
    </div>
  );
}

export default App;