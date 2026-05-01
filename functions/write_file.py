import os
from google.genai import types



def write_file(working_directory,file_path,content):

    try:
        abs_working_dirWrite = os.path.abspath(working_directory)
        abs_file_pathWrite = os.path.normpath(os.path.join(abs_working_dirWrite, file_path))



        if os.path.commonpath([abs_working_dirWrite, abs_file_pathWrite]) != abs_working_dirWrite:
                return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(file_path):
                return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(os.path.dirname(abs_file_pathWrite),exist_ok=True)






        with open(abs_file_pathWrite, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

        






    except Exception as e:
          return f"Error: {e}"
schema_write_file=types.FunctionDeclaration(
            name="write_file",
            description="Writes to a python file given",
            parameters = types.Schema(
                  type=types.Type.OBJECT,

                  properties={
                        "file_path": types.Schema(
                        type=types.Type.STRING,
                        description="path of the file whose content will be retrieved"
                       ),

                       "content":types.Schema(
                        type=types.Type.STRING,
                        description="The content that will be written to the file"
                       ),


            
                  },
                  required=["file_path","content"],
        ),
        )
