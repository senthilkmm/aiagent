import os
import subprocess

schema_run_python_file = {                                                                                                                                                                                                                                                                                                                                                                                         
    "type": "function",
    "function": {                                                                                                                                                                                         
        "name": "run_python_file",                                                                                                                                                                                                                                                                                                                                                                                 
        "description": "Runs the given python file with given optional args and returns stdout/stderr",                                                                                                                                               
        "parameters": {                                                                                                                                                                                   
            "type": "object",                                                                                                                                                                             
            "properties": {                                                                                                                                                                               
                "file_path": {                                                                                                                                                                            
                    "type": "string",                                                                                                                                                                     
                    "description": "relative path of the python file to run",                                                                                                                         
                },                                                                                                                                                                                        
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "desctiption": "args to pass to the python file",
                },
            },                                                                                                                                                                                            
            "required": ["file_path"],                                                                                                                                                                    
        },                                                                                                                                                                                                
    },                                                                                                                                                                                                    
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)                                                                                                                                              
        file_path_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Will be True or False                                                                                                                                                                           
        valid_target_file = os.path.commonpath([working_dir_abs, file_path_abs]) == working_dir_abs

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(file_path_abs):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ['python', file_path_abs]
        if args:
            command.extend(args)

        result = subprocess.run(command, capture_output=True, text=True, timeout=30)

        output_str = ""
        if result.returncode != 0:
            output_str += "Process exited with code X"
        if result.stdout == '' and result.stderr == '':
            output_str += "No output produced"
        else:
            output_str += f"STDOUT: {result.stdout}\nSTDERR: {result.stderr}"

        return output_str

    except Exception as e:
        return f"Error: executing Python file: {e}"
