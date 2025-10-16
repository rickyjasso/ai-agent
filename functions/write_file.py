import os
def write_file(working_directory, file_path, content): 
    try:
        abs_wd = os.path.abspath(working_directory)
        abs_path = os.path.abspath(os.path.join(abs_wd , file_path))
        if not (abs_path == abs_wd or abs_path.startswith(abs_wd + os.sep)):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(abs_path):
            dirname = os.path.dirname(abs_path)
            if not dirname:
                os.makedirs(dirname, exist_ok=True)

        with open(abs_path, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
