import os
import subprocess
import sys
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python file, specified by the file path which is constrained to the working directory, with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The working directory. This is where the file should be. If it's not inside the working directory, the content can't be read",
            ),
            "file_path" : types.Schema(
                type=types.Type.STRING,
                description="The file path. This is the path to the python file which will be executed, which is constrained to the working directory. The file has a .py extension"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="These are the command line arguments that will be passed to our python executable file."
            ),
        },
    ),
)
def run_python_file(working_directory, file_path, args=[]):
    try:
        abs_wd = os.path.abspath(working_directory)
        abs_path = os.path.abspath(os.path.join(abs_wd, file_path))

        if not (abs_path == abs_wd or abs_path.startswith(abs_wd + os.sep)):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
       
        if not os.path.exists(abs_path):
            return f'Error: File "{file_path}" not found.'
        
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file.'
        
        command = [sys.executable, abs_path, *args]

        completed_process = subprocess.run(command, cwd=abs_wd, capture_output=True, timeout=30, text=True)
        
        if completed_process.returncode != 0:
            exitcode = "Process exited with code X"
            return f"STDOUT: {completed_process.stdout}, STDERR: {completed_process.stderr}. {exitcode}"
        if completed_process.stdout == None:
            return "No output produced."
        return f"STDOUT: {completed_process.stdout}, STDERR: {completed_process.stderr}."
    except Exception as e:
        return f"Error: executing Python file: {e}"
