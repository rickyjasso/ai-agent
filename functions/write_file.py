import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write or overwrite files. The conent is what is going to be written to the file, which is constrained by the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The working directory. This is where the file should be. If it's not inside the working directory, the content can't be written",
            ),
            "file_path" : types.Schema(
                type=types.Type.STRING,
                description="The file path. This is the path to the file which will be written, which is constrained to the working directory."
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="This is the content which will be written to the file specified."
            ),
        },
    ),
)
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

