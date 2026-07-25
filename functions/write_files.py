import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_working_dir, file_path))

        if os.path.commonpath([abs_working_dir, target_file]) != abs_working_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        for dir_name in file_path:
            if dir_name is None:
                os.makedirs(file_path, exist_ok=True)

        with open(target_file, mode = 'w') as file:
            file.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as e:
         return f"Error: {e}"
        
schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes to the specified file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the specified file",
                    
                },
                "content": {
                    "type": "string",
                    "description": "The contents of the file"
                }
            },
        },
    },
}
    