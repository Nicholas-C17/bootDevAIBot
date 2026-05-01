import os

from prompts import system_prompt

from google.genai import types

from google import genai
from google.genai import types

from functions.get_files_info import schema_get_files_info, get_files_info
from functions.write_file import schema_write_file, write_file
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.get_file_content import schema_get_file_content, get_file_content


available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_write_file,
        schema_run_python_file,
        schema_get_file_content,
    ],
)


def call_function(function_call, verbose=False):
    functionCallName = function_call.name or ""
    functioncallArgs = function_call.args

    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")

    function_map = {
        "get_file_content": get_file_content,
        "write_file": write_file,
        "run_python_file": run_python_file,
        "get_files_info": get_files_info,
    }

    if functionCallName not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=functionCallName,
                    response={"error": f"Unknown function: {functionCallName}"},
                )
            ],
        )

    args = dict(functioncallArgs) if functioncallArgs else {}
    args["working_directory"] = "./calculator"

    right_function = function_map[functionCallName]
    result = right_function(**args)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=functionCallName,
                response={"result": result},
            )
        ],
    )