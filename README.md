# 42header_remover

This is a simple Python script that helped me remove the "42-style" headers from all .c and .h files in a specified directory. And if no directory is specified, it defaults to the current directory.

## Features

 - Recursively searches through the specified directory.
 - Removes the first header block in each .c and .h file that matches the 42 header style.
 - Prints a message for each file it modifies.

## Usage

```bash
git clone https://github.com/Sfeso13/42header_remover.git
cd 42header_remover

# Remove headers from the current directory
python remove_headers.py

# Remove headers from a specific directory
python remove_headers.py /path/to/your/project
```
