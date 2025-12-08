# End-to-End Application Development
In this homework, we'll build an end-to-end application with AI.

You can use any tool you want: ChatGPT, Claude, GitHub Copilot, Codex, Cursor, Antigravity, etc.

With chat-based applications you will need to copy code back-and-forth, so we recommend that you use an AI assistant in your IDE with agent mode.

We will implement a platform for online coding interviews.

The app should be able to do the following:

Create a link and share it with candidates
Allow everyone who connects to edit code in the code panel
Show real-time updates to all connected users
Support syntax highlighting for multiple languages
Execute code safely in the browser
You can choose any technologies you want. For example:

Frontend: React + Vite
Backend: Express.js
We recommend using JavaScript for frontend, because with other technologies, some of the homework requirements may be difficult to implement.

But you can experiment with alternatives, such as Streamlit.

You don't need to know these technologies for doing this homework.

## Question 1: Initial Implementation
What's the initial prompt you gave to AI to start the implementation?
**Answer:**
I’m doing Homework 2 of the AI Dev Tools Zoomcamp.

I need to build an end-to-end web application for online coding interviews with the following requirements:

- Users can create a unique link (or room) and share it with candidates.
- Everyone who opens the link sees a shared code editor.
- All connected users see real-time updates to the code (collaborative editing).
- The code editor should support syntax highlighting for at least JavaScript and Python.
- Code must be executed safely in the browser:
  - JavaScript executed on the client side.
  - Python executed using WebAssembly in the browser (e.g., Pyodide).
- The stack I want to use is:
  - Frontend: React + Vite (JavaScript).
  - Backend: Node.js with Express and Socket.IO for real-time communication.
  - Code editor: a React-based editor like @uiw/react-codemirror with language support for JS and Python.
- I want a monorepo-style structure:
  - root folder with:
    - client/  (React + Vite)
    - server/  (Express + Socket.IO)
    - package.json at the root to run both client and server with concurrently.

Please:
1. Scaffold the project structure (client and server).
2. Implement the backend:
   - An Express server with Socket.IO.
   - Endpoints for creating/joining rooms (or using room IDs in the URL).
   - Broadcasting code changes to all clients in the same room.
3. Implement the frontend:
   - React + Vite app.
   - A home page to create or join a room.
   - A code editor page that connects to the backend via Socket.IO.
   - The editor should support syntax highlighting for JavaScript and Python using @uiw/react-codemirror.
   - Add buttons to run JS code directly in the browser and Python code using WebAssembly (Pyodide or similar).
4. Add basic integration tests to verify that:
   - The server starts correctly.
   - WebSocket communication between client and server works (for example, broadcasting code changes).
5. Add an npm script setup so that:
   - `npm run dev` from the root runs both client and server at the same time using concurrently.
6. Provide a README.md with all the commands to install dependencies, run tests, run the dev server, build, and run the production build.

Start by giving me the proposed folder structure, package.json files, and then the implementation step by step.

## Question 2: Integration Tests
Ask AI to write integration tests that check that the interaction between client and server works.
**Prompt:**
Now write integration tests using Jest and supertest to check the interaction between server (Express + Socket.IO) and the client API/WS endpoints. Add npm scripts to run tests

What's the terminal command you use for executing tests?
**Answer:**
```bash
npm test
```

## Question 3: Running Both Client and Server
Now let's make it possible to run both client and server at the same time. Use concurrently for that.
```bash
npm init -y
npm install concurrently
```
What's the command you have in package.json for npm dev for running both?
**Answer:**
```json
"dev": "concurrently \"npm run dev --prefix client\" \"npm run dev --prefix server\""
```

## Question 4: Syntax Highlighting
Let's now add support for syntax highlighting for JavaScript and Python.
```bash
cd client
npm install @uiw/react-codemirror @codemirror/lang-javascript @codemirror/lang-python
```
Which library did AI use for it?
**Answer:**
@uiw/react-codemirror (with @codemirror/lang-javascript and @codemirror/lang-python)

## Question 5: Code Execution
Now let's add code execution.

For security reasons, we don't want to execute code directly on the server. Instead, let's use WASM to execute the code only in the browser.

Which library did AI use for compiling Python to WASM?
**Answer:**
Pyodide

## Question 6: Containerization
Now let's containerize our application. Ask AI to help you create a Dockerfile for the application. Put both backend and frontend in one container.
**Prompt:**
Use a single Dockerfile at the root that builds the client and server in one Node image and serves the built client with the Node backend.

What's the base image you used for your Dockerfile?
**Answer:**
node:20-alpine

## Question 7: Deployment
Now let's deploy it. Choose a service to deploy your application.

Which service did you use for deployment?
**Answer:**
Render

# AI Coding Interview Platform (Local)

End-to-end collaborative coding interview platform with real-time editing and in-browser execution.

## Stack

- Frontend: React + Vite
- Backend: Node.js + Express + Socket.IO
- Code Editor: @uiw/react-codemirror
- Python Execution: Pyodide (WebAssembly)

---

## Install All Dependencies

```bash
npm install
npm run install:all
```

## Run Dev Server
```bash
npm run dev
```
Frontend: http://localhost:5173
Backend: http://localhost:3001

## Run Backend Tests
```bash
npm test --prefix server
```

## Build Frontend
```bash
npm run build --prefix client
```