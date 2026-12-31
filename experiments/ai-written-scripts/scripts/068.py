# packages: slack-sdk
# task: send Slack messages with blocks (mocked)
from unittest.mock import patch

from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from slack_sdk.models.blocks import ActionsBlock, ButtonElement, HeaderBlock, SectionBlock
from slack_sdk.signature import SignatureVerifier
from slack_sdk.web import SlackResponse

client = WebClient(token="xoxb-fake")

blocks = [
    HeaderBlock(text="Deploy finished"),
    SectionBlock(text="*Service:* api\n*Status:* success"),
    ActionsBlock(elements=[ButtonElement(text="View logs", action_id="logs", value="123")]),
]


def fake_api_call(self, api_method, **kwargs):
    return SlackResponse(client=self, http_verb="POST", api_url=api_method, req_args=kwargs,
                         data={"ok": True, "ts": "1700000000.000100", "channel": "C123"},
                         headers={}, status_code=200)


with patch.object(WebClient, "api_call", fake_api_call):
    try:
        resp = client.chat_postMessage(channel="#ops", text="Deploy finished", blocks=blocks)
        print("sent", resp["ts"])
        client.reactions_add(channel=resp["channel"], timestamp=resp["ts"], name="tada")
        client.chat_postMessage(channel="C123", thread_ts=resp["ts"], text="details in thread")
    except SlackApiError as e:
        print("error:", e.response["error"])

for block in blocks:
    print(block.to_dict())

verifier = SignatureVerifier(signing_secret="shhh")
signature = verifier.generate_signature(timestamp="1700000000", body="payload=1")
print("signature:", signature)
