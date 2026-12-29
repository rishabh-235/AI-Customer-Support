from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage
from app.config.llm import llm
from app.tools.order_tools import get_order_status

tools = [get_order_status]
tool_map = {tool.name: tool for tool in tools}

# In LangChain, bind_tools() makes tools available to a chat model.
llm_with_tools = llm.bind_tools(tools)

async def handle_order_query(customer_message: str):
    
    message = [
        SystemMessage(
            content = (
                "You are a customer support assistant. "
                "Use the order status tool when the customer "
                "asks about an order. Never invent order details."
            )
        ),
        HumanMessage(content = customer_message)
    ]

    response = await llm_with_tools.ainvoke(message)
    # response = {tool_calls: [
    #     {
    #         "name": "get_order_status",
    #         "args": {
    #             "order_id": "ORD1024"
    #         },
    #         "id": "call_123",
    #         "type": "tool_call"
    #     }
    # ]}
    message.append(response)

    if not response.tool_calls: 
        return response.content
    
    for tool_call in response.tool_calls:
        selected_tool = tool_map.get(tool_call["name"])

        if selected_tool is None:
            raise ValueError("Unknown tool requested by model")
        
        result = await selected_tool.ainvoke(tool_call["args"])

        message.append(
            ToolMessage(
                content = str(result),
                tool_call_id = tool_call["id"]
            )
        )

    final_response = await llm_with_tools.ainvoke(message)

    return final_response.content
