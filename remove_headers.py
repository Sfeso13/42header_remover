import os
import re

HEADER_START = r"/\* \*{74} \*/"
HEADER_END   = r"/\* \*{74} \*/"

pattern = re.compile(HEADER_START + r"(.*?)" + HEADER_END, re.DOTALL)

def remove_header_from_file(path):
    with open(path, "r") as f:
        content = f.read()

    new_content = re.sub(pattern, "", content, count=1)

    if new_content != content:
        print(f"Removed header from: {path}")
        with open(path, "w") as f:
            f.write(new_content)

for root, _, files in os.walk("."):
    for name in files:
        if name.endswith(".c") or name.endswith(".h"):
            remove_header_from_file(os.path.join(root, name))
