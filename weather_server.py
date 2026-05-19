from mcp.server.fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("WeatherServer")


# Tool 1
@mcp.tool()
def get_weather(city: str) -> str:
    """
    Get weather for a city.
    """

    fake_weather_data = {
        "bangalore": "22°C, Cloudy",
        "delhi": "35°C, Sunny",
        "mumbai": "30°C, Humid",
    }

    return fake_weather_data.get(
        city.lower(),
        f"No weather data found for {city}"
    )


# Tool 2
@mcp.tool()
def get_temperature(city: str) -> str:
    """
    Get temperature for a city.
    """

    fake_temp_data = {
        "bangalore": "22°C",
        "delhi": "35°C",
        "mumbai": "30°C",
    }

    return fake_temp_data.get(
        city.lower(),
        f"No temperature found for {city}"
    )


if __name__ == "__main__":
    mcp.run()