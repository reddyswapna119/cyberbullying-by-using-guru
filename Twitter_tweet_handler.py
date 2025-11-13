import tweepy
import predictUsingModel as pum
import tweetDeletion as td

# Replace with your actual Bearer Token from the dev portal
bearer_token = "AAAAAAAAAAAAAAAAAAAAAJKSxAEAAAAAB8qi6rL2eOO%2FMQEbmN%2BBaISL198%3DZFh0jx8dAqgVK4C84R0tdoKZCpgzbw39dWZ6dJtub0PznJUodW"

client = tweepy.Client(bearer_token=bearer_token)

def get_tweet_list_v2(username, limit=30):
    try:
        # First, get the user's ID from username
        user = client.get_user(username=username)
        user_id = user.data.id

        # Get tweets from user's timeline
        tweets = client.get_users_tweets(id=user_id, max_results=limit)

        for tweet in tweets.data:
            print(f"Tweet ID: {tweet.id}")
            print(f"Text: {tweet.text}\n")

        return tweets.data
    except Exception as e:
        print(f"Error: {e}")
        return []

def fetchTweets(username, limit=30):
    try:
        # First, get the user's ID from username
        user = client.get_user(username=username)
        user_id = user.data.id

        # Get tweets from user's timeline
        tweets = client.get_users_tweets(id=user_id, max_results=limit)
        return tweets
    
    except Exception as e:
        print(f"Error: {e}")
        return []

def removeBullyingTweets(username, callback):

    callback("🔐 Authenticating Twitter...")
    tweets = fetchTweets(username)

    for tweet in tweets.data:
        tweetContent = tweet.text
        tweetTheID = tweet.id
        isCyberbully = pum.easyPredict(tweetContent)
        callback(f"label is : {isCyberbully} Text is: {tweetContent}")
        print(f"label is : {isCyberbully} Text is: {tweetContent}")

        if(isCyberbully == 1):
            print("************************************************************************")
            td.delete_tweet(tweetTheID, callback)
            print(f"Deleted Tweet ID: {tweetTheID} \n")
            print(f"Deleted Tweet is: {tweetContent}")

            callback(f"Deleted Tweet ID: {tweetTheID} \n")
            callback(f"Deleted Tweet ID: {tweetTheID} \n")
            
    
username = "reddyswapna119"
# removeBullyingTweets(username)

def run_twitter_logic(callback):
    # Hardcoded for now; can pass dynamically from GUI
    removeBullyingTweets(username, callback)