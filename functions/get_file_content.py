import os
from config import char_limit

def get_file_content(working_directory: str, file_path: str) -> str:
    try:

        abs_working_dir = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_working_dir, file_path))

        if os.path.commonpath([abs_working_dir, target_file]) != abs_working_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(target_file, mode = 'r') as file:
            content = file.read(char_limit)
        
        
            if file.read(1):
                content += f'[... File "{file_path}" truncated at {char_limit} characters]'
        
        return content

    except Exception as e: 
        return f"Error: {e}"        


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads and returns the text contents of given file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the specified file",
                },
            },
        },
    },
}
    

          