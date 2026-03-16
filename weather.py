import os

import requests

from dotenv import  load_dotenv
from mcp.server.fastmcp import FastMCP

#Load the env variables
load_dotenv()

#Intialize the MCP server
mcp = FastMCP()

#get the env variable values
OPENWEATHERMAP_API_KEY = os.getenv('OPENWEATHERMAP_API_KEY')
OPM_WEATHER_URL = os.getenv('OPM_WEATHER_URL')
print("Weather MCP server started!")
@mcp.tool()
def get_weather(city:str) -> str:
    """
    Fetch the current weather from the OPENWEATHERMAP For the given city
    """
    try:
        url="https://api.openweathermap.org/data/2.5/weather"
        params = {
            'q':city,
            'appid':OPENWEATHERMAP_API_KEY,
            'units':'metric'
        }
        response = requests.get(url,params=params)
        data = response.json()

        if response.status_code !=200 or "weather" not in data:
            return f"could not fetch weather for '{city}'."
        desc = data["weather"][0]["description"].capitalize()
        temp = data["main"]["temp"]
        location = data["name"]
        return f"{location} : {desc},{temp}"
    except Exception as e:
        return f"Error fetching the weather {str(e)}"
if __name__ == "__main__":
    mcp.run(transport="stdio")