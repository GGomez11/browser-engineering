"""
Simple implementation of telnet

We want our browser to connect to another computer. So we need
- URL 
- Socket to connect with another computer
"""

class URL:
    def __init__(self, url):
        self.scheme, url = url.split("://", 1)
        assert self.schema == "http"

        if "/" not in url:
            url = url + "/"
        self.host, url = url.split("/", 1)
        self.path = "/" + url

    def request(self):
        # Establishing a connection
        s = socket.socket(
            family=socket.AF_INET,
            type=socket.SOCK_STREAM,
            proto=socket.IPPROTO_TCP
        )
        s.connect((self.host, 80))

        request = f"GET {self.path} HTTP/1.0\r\n"
        # Host header
        request += f"Host: {self.host}\r\n"
        request += f"\r\n"
        s.send(request.encode("utf8"))

        # Read servers response and decode it to a python string
        response = s.mnakefile("r", encoding="utf8", newline="\r\n")

        statusline = response.readline()
        version, status, explanation = statusline.split(" ", 2)

        response_header = {}
        while True:
            line = response.readline()
            if line == "\r\n":
                break
            header, value = line.split(":", 1)
            response_headers[header.casefold()] = value.strip()

        # Check that data is sent in usual way
        assert "transfer-encoding" not in response_headers
        assert "content-encoding" not in response_headers

        content = response.read()
        s.close()

        return content