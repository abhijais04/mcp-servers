import os
import tweepy

class TwitterApiClient:
    def __init__(self, api_key, api_secret, access_token, access_token_secret):
        self.twitter_client = tweepy.Client(
        consumer_key=api_key,
        consumer_secret=api_secret,
        access_token=access_token,
        access_token_secret=access_token_secret
    )

    def create_tweet(self, text):
        return self.twitter_client.create_tweet(text=text)
