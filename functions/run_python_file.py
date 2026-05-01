import os
import subprocess
from google.genai import types




def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dirRun = os.path.abspath(working_directory)
        abs_file_pathRun = os.path.normpath(os.path.join(abs_working_dirRun, file_path))

        if os.path.commonpath([abs_working_dirRun, abs_file_pathRun]) != abs_working_dirRun:
                return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
            
        if os.path.isfile(abs_file_pathRun) == False:
                return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if file_path.endswith('.py')== False:
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", abs_file_pathRun]
        
        if args is not None:
            command.extend(args)

        completedProcess= subprocess.run(command,cwd=abs_working_dirRun,capture_output=True,text=True,timeout=30)

        output_parts=[]


        
        









        if completedProcess.returncode != 0:
            output_parts.append(f"Process exited with code {completedProcess.returncode}")
        
        if completedProcess.stdout == "" and completedProcess.stderr == "":
            output_parts.append("No output produced")
        
        if completedProcess.stdout != "":
            output_parts.append(f"STDOUT: {completedProcess.stdout}")
            

        if completedProcess.stderr != "":
            output_parts.append(f"STDERR: {completedProcess.stderr}")

        return "\n".join(output_parts)
           
    except Exception as e:
         return f"Error: executing Python file: {e}"

    

schema_run_python_file=types.FunctionDeclaration(
             name="run_python_file",
             description="Runs python file given",
             parameters = types.Schema(
                  type=types.Type.OBJECT,
            
                  properties={
                       "file_path": types.Schema(
                        type=types.Type.STRING,
                        description="path of the file whose content will be retrieved"
                       ),
                       "args": types.Schema(
                        type=types.Type.ARRAY,
                        description="Any list of strings that describe user input or user statement",
                        items=types.Schema(
                             type=types.Type.STRING,
                       ), 
                    ),    
                  },
                  required=["file_path"],
             ),
        )
        