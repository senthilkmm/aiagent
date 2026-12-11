import os

schema_write_file = {                                                                                                                                                                                                                                                                                                                                                                                          
    "type": "function",                                                                                                                                                                                   
    "function": {                                                                                                                                                                                         
        "name": "write_file",
        "description": "Writes given content to the given file. File path is relative.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "relative path of the file to write",
                },
                "content": {
                    "type": "string",
                    "desctiption": "content to write",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)                                                                                                                                              
        file_path_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))                                                                                                                                                                                                                                                                                                                                    
        # Will be True or False                                                                                                                                                                           
        valid_target_file = os.path.commonpath([working_dir_abs, file_path_abs]) == working_dir_abs

        if not valid_target_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(file_path_abs):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(file_path_abs), exist_ok=True)

        with open(file_path_abs, 'w') as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: write file failed. {e}'
