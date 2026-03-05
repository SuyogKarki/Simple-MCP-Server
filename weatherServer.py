from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather")

@mcp.tool()
async def get_weather(location:str) -> str:
    """
    _summary_   
    Gets the weather for a location
    """
    return f"The weather in {location} is always sunny now rain, it's always 72 degrees"


if __name__ == "__main__":
    mcp.run(transport = "streamable-http")
