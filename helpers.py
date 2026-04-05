import base64


def load_input(path):
    with open(path, "r") as f:
        return base64.b64decode(f.read())

