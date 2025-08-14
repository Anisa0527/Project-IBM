# ibm_client.py
from ibm_watson import AssistantV2
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
import os

class IBMClient:
    def __init__(self, api_key=None, url=None, assistant_id=None):
        api_key = api_key or os.getenv("IBM_API_KEY")
        url = url or os.getenv("IBM_URL")
        self.assistant_id = assistant_id or os.getenv("IBM_ASSISTANT_ID")
        auth = IAMAuthenticator(api_key)
        self.client = AssistantV2(version='2024-04-04', authenticator=auth)
        self.client.set_service_url(url)
        # session cache simple
        self.sessions = {}

    def create_session(self, user_id='default'):
        if user_id in self.sessions:
            return self.sessions[user_id]
        resp = self.client.create_session(assistant_id=self.assistant_id).get_result()
        session_id = resp["session_id"]
        self.sessions[user_id] = session_id
        return session_id

    def send_message(self, text, user_id='default'):
        session_id = self.create_session(user_id)
        resp = self.client.message(
            assistant_id=self.assistant_id,
            session_id=session_id,
            input={'message_type': 'text', 'text': text}
        ).get_result()
        # Navigate JSON response to get text
        try:
            out = ""
            for r in resp.get("output", {}).get("generic", []):
                if r.get("response_type") == "text":
                    out += r.get("text", "") + "\n"
            return out.strip()
        except Exception:
            return "Sorry — I couldn't get a reply from Watson."

# if you want to call watsonx/Granite via a different SDK/endpoint, add wrappers here.
