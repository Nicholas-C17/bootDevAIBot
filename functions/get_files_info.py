import os
from google import genai
from google.genai import types

def get_files_info(working_directory,directory="."):
    try:
        workingDirectoryPath= os.path.abspath(working_directory)
        targetDirectoryPath= os.path.normpath(os.path.join(workingDirectoryPath,directory))
        validTargetDirectory = os.path.commonpath([workingDirectoryPath, targetDirectoryPath]) == workingDirectoryPath

        if validTargetDirectory == False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        if os.path.isdir(targetDirectoryPath) == False:
            return f'Error: "{directory}" is not a directory'
        
        directoryItems=[]

        schema_get_files_info = types.FunctionDeclaration(
        name="get_files_info",
        description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
        parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
                        ),
                     },
                    ),
                    )

        for item in os.listdir(targetDirectoryPath):
            full_path = os.path.join(targetDirectoryPath, item)
            directoryItems.append(f"- {item}: file_size={os.path.getsize(full_path)} bytes, is_dir={os.path.isdir(full_path)}")
        
        return "\n".join(directoryItems)
    
    


        


    except Exception as e:
        return f"Error: {e}"

schema_get_files_info = types.FunctionDeclaration(
        name="get_files_info",
        description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
        parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
                        ),
                     },
                    ),
                    )
            
