# youtube_module.py

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import predictUsingModel as pum

SCOPES = ["https://www.googleapis.com/auth/youtube.force-ssl"]


# pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import predictUsingModel as pum

SCOPES = ["https://www.googleapis.com/auth/youtube.force-ssl"]


def authenticate_youtube():
    flow = InstalledAppFlow.from_client_secrets_file("client_secret.json", SCOPES)
    credentials = flow.run_local_server(port=8080, state=None)
    return build("youtube", "v3", credentials=credentials)

youtube = authenticate_youtube()

def delete_comment(comment_id):
    youtube.comments().delete(id=comment_id).execute()

def get_video_comments(video_id):
    comments = []
    request = youtube.commentThreads().list(
        part="snippet",
        videoId=video_id,
        textFormat="plainText",
        maxResults=100
    )
    response = request.execute()
    return response

def removeBullyComments(video_id, callback):
    callback("🔐 Authenticating YouTube...")
    authenticate_youtube()

    # callback(f"📥 Fetching comments for video ID: {video_id}")
    response = get_video_comments(video_id)

    for item in response.get("items", []):
        comment = item["snippet"]["topLevelComment"]["snippet"]
        comment_id = item["id"]
        text = comment["textDisplay"]

        isCyberbully = pum.easyPredict(text)
        callback(f"Label: {isCyberbully} | Comment: {text}")
        print(f"label is : {isCyberbully} Text is: {text}, ID is: {comment_id}")

        if isCyberbully == 1:
            delete_comment(comment_id)
            callback(f"🧹 Deleted Comment ID: {comment_id}")
            callback(f"Content: {text[:100]}")

            print(f"Deleted comment ID: {comment_id}")
            print(f"Deleted comment is: {text}\n")

    print("\n\n\n")
    callback("✅ YouTube moderation complete.")

def run_youtube_logic(callback):
    # Hardcoded for now; can pass dynamically from GUI
    video_id = "kFWh-FQj7KQ"
    removeBullyComments(video_id, callback)