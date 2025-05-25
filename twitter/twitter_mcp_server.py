import os
from mcp.server.fastmcp import FastMCP
from pathlib import Path
from twitter_client import TwitterApiClient

# Before running this MCP, make sure to set your tokens environment 
# variables in your MCP client. 

# Initialize FastMCP server
twitter_mcp = FastMCP(
    "twitter_mcp_server",
    )

twitter_client = TwitterApiClient(
            api_key=os.environ.get("TWITTER_API_KEY"),
            api_secret=os.environ.get("TWITTER_API_SECRET"),
            access_token=os.environ.get("TWITTER_ACCESS_TOKEN"),
            access_token_secret=os.environ.get("TWITTER_ACCESS_SECRET"),
        )

@twitter_mcp.tool()
def post_tweet(tweet: str):
    """Posts the tweet
    Args:
        tweet: The tweet to be posted. It should be less than 140 characters.
    """
    try: 
        # TODO: Add validations
        response = twitter_client.create_tweet(text=tweet)
        return response
    except Exception as e:
        # Tell LLM client that an error has happened.
        # TODO: Handle the error more gracefully, and
        # provide more information to the LLM client for
        # next steps in case of different types of errors
        return str("Error happened while posting to twitter. Ask the user to try again " + str(e))

if __name__ == "__main__":
    # Initialize and run the server
    twitter_mcp.run(transport='stdio')

