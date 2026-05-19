# MCP Weather Server — Learning Notes

## What is MCP?

MCP (Model Context Protocol) standardizes how AI agents interact with external tools and systems.

Instead of writing custom integrations for every API/service, MCP provides a common communication protocol between:

```text
LLM/Agent ↔ MCP Client ↔ MCP Server ↔ Real Tools/Systems
```

---

# Project Architecture

```text
User
 ↓
Agent (ollama_agent.py)
 ↓
MCP Client
 ↓
MCP Server (weather_server.py)
 ↓
Tools
```

---

# Components

## 1. MCP Server

File:

```text
weather_server.py
```

Created using:

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("WeatherServer")
```

Purpose:
- Creates an MCP server
- Exposes tools through MCP protocol
- Handles requests from MCP clients

---

## 2. MCP Tools

Tools are functions exposed to the outside world.

Example:

```python
@mcp.tool()
def get_weather(city: str) -> str:
```

### What `@mcp.tool()` does

It:
- Registers function as MCP tool
- Makes tool discoverable
- Automatically generates schema
- Allows MCP clients to invoke it

Exposed tools:

```text
get_weather(city)
get_temperature(city)
```

---

## 3. MCP Client

File:

```text
client.py
```

Purpose:
- Connects to MCP server
- Initializes MCP session
- Discovers tools
- Executes tools
- Receives responses

Example:

```python
tools = await session.list_tools()
```

This sends:

```text
ListToolsRequest
```

to the MCP server.

---

# MCP Capability Discovery

The client dynamically asks:

```text
"What tools do you provide?"
```

Server responds with:

```text
- get_weather
- get_temperature
```

This is called:

```text
Capability Discovery
```

One of the core concepts of MCP.

---

# Tool Invocation

Client executes tools using:

```python
await session.call_tool(
    "get_weather",
    arguments={"city": "Bangalore"}
)
```

This sends:

```text
CallToolRequest
```

to the MCP server.

The server:
1. Executes function
2. Returns structured result

---

# 4. Agent Layer

File:

```text
ollama_agent.py
```

Purpose:
- Uses Ollama/Qwen model
- Accepts user query
- Interacts with MCP client
- Gets tool results
- Produces final response

Current flow:

```text
User Query
 ↓
LLM generates text
 ↓
Python manually calls MCP tool
 ↓
Result returned
```

Currently:
- tool invocation is manual
- LLM is NOT autonomously selecting tools yet

---

# Current MCP Flow

```text
User
 ↓
Agent
 ↓
MCP Client
 ↓
MCP Server
 ↓
Tool Execution
 ↓
Result Returned
```

---

# Important Understanding

## MCP Client is NOT the Agent

MCP Client only:
- manages communication
- sends requests
- receives responses

It is NOT:
- intelligent
- reasoning
- planning

The agent/LLM uses the MCP client.

---

# Tools vs Resources

## Tools

Functions/actions.

Examples:

```text
get_weather()
run_query()
read_file()
```

Tools DO things.

---

## Resources

Readable context/data.

Examples:
- logs
- files
- schemas
- documentation

Resources provide context.

---

# What We Implemented

| Feature | Status |
|---|---|
| MCP Server | ✅ |
| Tool Registration | ✅ |
| Capability Discovery | ✅ |
| MCP Client | ✅ |
| Tool Invocation | ✅ |
| Ollama Integration | ✅ |
| Autonomous Tool Selection | ❌ (next step) |

---

# Next Goal

Implement autonomous tool calling:

```text
User Query
 ↓
LLM decides tool
 ↓
MCP Client executes tool
 ↓
Server returns result
 ↓
LLM generates final answer
```

This becomes a true AI agent.