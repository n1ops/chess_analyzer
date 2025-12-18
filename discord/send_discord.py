import requests

DISCORD_CHAR_LIMIT = 2000

def send_to_discord(webhook_url, message):
    chunks = _split_message(message, DISCORD_CHAR_LIMIT)

    for chunk in chunks:
        payload = {"content": chunk}
        resp = requests.post(webhook_url, json=payload, timeout=10)

        if resp.status_code not in (200, 204):
            raise RuntimeError(
                f"Discord webhook failed: {resp.status_code} {resp.text}"
            )


def _split_message(message, limit):
    """
    Split message into <= limit char chunks, preserving paragraphs.
    """
    chunks = []
    current = ""

    for paragraph in message.split("\n\n"):
        if len(current) + len(paragraph) + 2 <= limit:
            current += paragraph + "\n\n"
        else:
            chunks.append(current.rstrip())
            current = paragraph + "\n\n"

    if current.strip():
        chunks.append(current.rstrip())

    return chunks
