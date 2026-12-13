"""Module 3b: the agent. The AI model decides which tool to call; the desk calls it; the model answers.

Use the helpers in model_tools.py: list_tools(), call_model(), call_tool(), tool_reply(),
ai_step() and tool_step().
"""

import time
from typing import TypedDict

from google.genai import types
from langgraph.graph import StateGraph, START, END
from mcp import ClientSession

from model_tools import list_tools, call_model, call_tool, tool_reply, ai_step, tool_step as make_tool_step

MAX_AI_CALLS = 4  # a confused model must not loop and spend money


class State(TypedDict):
    """State for the agent graph."""
    conversation: list
    tools: list
    ai_calls: int
    steps: list
    tool_results: list
    input_tokens: int
    output_tokens: int
    total_tokens: int
    reply: str
    last_tool_calls: list


async def answer(session: ClientSession, text: str, asker_id: str) -> dict:
    """Answer one message with a LangGraph StateGraph: a model step, a tool step, and a routing edge.

    Start the conversation with the employee's message:
        [types.Content(role="user", parts=[types.Part(text=text)])]
    After the model step, the edge goes to the tool step if the model asked for tools (and fewer
    than MAX_AI_CALLS calls have been made), otherwise it ends. After the tool step, go back to the
    model. Change state only inside the steps; LangGraph ignores state changed in an edge.

    Return a dict with:
    - reply: the model's final text ("" if it stopped at the limit without one);
    - steps: the "What I did" lines in the order they happened (use ai_step() and tool_step());
    - ai_calls, input_tokens, output_tokens, total_tokens: summed over the AI calls;
    - tool_results: a list of {"name": tool name, "data": what the tool returned}.
    """
    
    # Define steps as closures so they have access to session and asker_id
    async def model_step(state: State) -> State:
        """Call the AI model with the conversation and tools."""
        # List tools on first call
        if not state["tools"]:
            state["tools"] = await list_tools(session)
        
        # Call the model
        result = await call_model(state["conversation"], state["tools"])
        
        # Update state
        state["ai_calls"] += 1
        state["steps"].append(ai_step(state["ai_calls"], result))
        state["input_tokens"] += result["usage_metadata"]["input_tokens"]
        state["output_tokens"] += result["usage_metadata"]["output_tokens"]
        state["total_tokens"] += result["usage_metadata"]["total_tokens"]
        state["conversation"].append(result["content"])
        
        # Store reply if present
        if result["text"]:
            state["reply"] = result["text"]
        
        # Store tool calls for routing
        state["last_tool_calls"] = result["tool_calls"]
        
        return state
    
    async def tool_step(state: State) -> State:
        """Call the requested tools."""
        calls_and_results = []
        
        for tool_call in state["last_tool_calls"]:
            start = time.time()
            try:
                result = await call_tool(session, tool_call.name, tool_call.args, asker_id)
                seconds = round(time.time() - start, 2)
                state["steps"].append(make_tool_step(tool_call.name, result, seconds))
                state["tool_results"].append({"name": tool_call.name, "data": result})
                calls_and_results.append((tool_call, result))
            except Exception as e:
                seconds = round(time.time() - start, 2)
                state["steps"].append(make_tool_step(tool_call.name, e, seconds))
                state["tool_results"].append({"name": tool_call.name, "data": e})
                calls_and_results.append((tool_call, e))
        
        # Add tool results to conversation
        state["conversation"].append(tool_reply(calls_and_results))
        state["last_tool_calls"] = []
        
        return state
    
    def should_continue(state: State) -> str:
        """Route to tools if model requested them and we haven't hit the limit, else end."""
        if state["last_tool_calls"] and state["ai_calls"] < MAX_AI_CALLS:
            return "tools"
        return "end"
    
    # Build the graph
    graph = StateGraph(State)
    graph.add_node("model", model_step)
    graph.add_node("tools", tool_step)
    graph.add_edge(START, "model")
    graph.add_conditional_edges("model", should_continue, {"tools": "tools", "end": END})
    graph.add_edge("tools", "model")
    compiled = graph.compile()
    
    # Initial state
    initial_state = State(
        conversation=[types.Content(role="user", parts=[types.Part(text=text)])],
        tools=[],
        ai_calls=0,
        steps=[],
        tool_results=[],
        input_tokens=0,
        output_tokens=0,
        total_tokens=0,
        reply="",
        last_tool_calls=[]
    )
    
    # Run the graph
    final_state = await compiled.ainvoke(initial_state)
    
    # Return the result
    return {
        "reply": final_state["reply"],
        "steps": final_state["steps"],
        "ai_calls": final_state["ai_calls"],
        "input_tokens": final_state["input_tokens"],
        "output_tokens": final_state["output_tokens"],
        "total_tokens": final_state["total_tokens"],
        "tool_results": final_state["tool_results"]
    }
