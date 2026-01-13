import os
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

# Initializes your app with your bot token and socket mode handler
app = App(token=os.environ.get("SLACK_BOT_TOKEN"))

@app.event("message")
def message_hello(message, say, client):
    if "67" in message["text"].lower() or "sixth seven" in message["text"].lower() or "sixtyseven" in message["text"].lower():
        # say("SIXTH SEVEN!!!")
        # Add a reaction to the original message
        client.reactions_add(
            channel=message["channel"],
            timestamp=message["ts"],
            name="six"  # emoji name without colons
        )
        client.reactions_add(
            channel=message["channel"],
            timestamp=message["ts"],
            name="seven"  # emoji name without colons
        )
        client.reactions_add(
            channel=message["channel"],
            timestamp=message["ts"],
            name="67"  # emoji name without colons
        )
        client.chat_postEphemeral(
            channel=message["channel"],
            user=message["user"],
            text="You typed 67!!! :67:"
        )
        client.chat_postMessage(
            channel=message["user"],
            text = f"You just typed 67! <@{message['user']}>!"
        )
        client.chat_postMessage(
            channel="U08HYM19NJE",
            text = f" <@{message['user']}>! just yaped 67 in <#{message["channel"]}>"
        )
# Start your app
if __name__ == "__main__":
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()