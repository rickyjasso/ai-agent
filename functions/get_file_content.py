import os

MAX_CHARS = 10000

def get_file_content(working_directory, file_path):
    try:
        abs_wd = os.path.abspath(working_directory)
        abs_path = os.path.abspath(os.path.join(abs_wd, file_path))
        if not (abs_path == abs_wd or abs_path.startswith(abs_wd + os.sep)):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(abs_path, "r") as f: 
            file_content_string = f.read(MAX_CHARS)
            print(file_content_string)
            if len(f.read()) > MAX_CHARS:
                file_content_string += f"[...File \"{file_path}\" truncated at 10000 characters]"
            return file_content_string
    except Exception as e:
        return f"Error: {e}"
