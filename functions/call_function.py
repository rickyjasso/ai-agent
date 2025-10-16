import os
from google.genai import types
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file
from functions.write_file import write_file

def call_function(function_call_part, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    result = ""
    function_name = function_call_part.name
    
    args = dict(function_call_part.args)
    args["working_directory"] = "./calculator"
    match function_name:
        case ("get_file_content"):
            result = get_file_content(**args)
        case ("write_file"):
            result = write_file(**args) 
        case ("run_python_file"):
            result = run_python_file(**args)
        case("get_files_info"):
            result = get_files_info(**args)
        case _:
            return types.Content(
                role="tool",
                parts=[
                    types.Part.from_function_response(
                        name=function_name,
                        response={"error": f"Unknown function: {function_name}"},
                    )
                ],
            )
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": result},
            )
        ],
    )

