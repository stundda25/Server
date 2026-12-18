import json

class Res:
    def __init__(self, body: dict | str, status: str = "200 OK", content_type: str = "application/json", version: str = "HTTP/1.1", connection: str = "close"):
        self.body = body
        self.status = status
        self.content_type = content_type
        self.version = version
        self.connection = connection
    def to_bytes(self) -> bytes:
        if isinstance(self.body, dict):
            body_str = json.dumps(self.body)
        else:
            body_str = self.body
        body_bytes = body_str.encode("utf-8")
        headers = (
            f"{self.version} {self.status}\r\n"
            f"Content-Type: {self.content_type}\r\n"
            f"Content-Length: {len(body_bytes)}\r\n"
            f"Connection: {self.connection}\r\n"
            "\r\n"
        )
        return headers.encode("utf-8") + body_bytes