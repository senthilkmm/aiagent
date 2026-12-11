import os
import config

schema_get_file_content = {                                                                                                                                                                                 
    "type": "function",                                                                                                                                                                                   
    "function": {                                                                                                                                                                                         
        "name": "get_file_content",                                                                                                                                                                         
        "description": "Returns content of the given file",                                                                
        "parameters": {                                                                                                                                                                                   
            "type": "object",                                                                                                                                                                             
            "properties": {                                                                                                                                                                               
                "file_path": {                                                                                                                                                                            
                    "type": "string",                                                                                                                                                                     
                    "description": "relative file path to get the contents from",                                                      
                },                                                                                                                                                                                        
            },                                                                                                                                                                                            
            "required": ["file_path"],
        },                                                                                                                                                                                                
    },                                                                                                                                                                                                    
} 

def get_file_content(working_directory: str, file_path: str) -> str:
    try:                                                                                                                                                                                                  
        working_dir_abs = os.path.abspath(working_directory)                                                                                                                                              
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))                                                                                                                           
        # Will be True or False                                                                                                                                                                           
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs                                                                                                           
        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file, 'r') as f:
            file_content_string = f.read(config.MAX_CHARS)
            # After reading the first MAX_CHARS...
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {config.MAX_CHARS} characters]'

        return file_content_string

    except Exception as e:
        return f'error while getting file content: {e}'

