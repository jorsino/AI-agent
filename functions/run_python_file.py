import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:

        abs_working_dir = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_working_dir, file_path))

        if os.path.commonpath([abs_working_dir, target_file]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]
        if args is not None:
            command.extend(args)

        process = subprocess.run(
            command,
             cwd=abs_working_dir,
              capture_output=True,
              text=True,
              timeout=30,
            )

        output_string = ""

        if process.returncode != 0:
            output_string += f"Process exited with code {process.returncode}\n"

        if not process.stdout and not process.stderr:
             output_string += "No output produced"

        if process.stdout:
            output_string += f"STDOUT: {process.stdout}\n" 
        if process.stderr:
            output_string += f"STDERR: { process.stderr}\n"

        return output_string


    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a Python file and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the specified file",
                    
                },
                "args": {
                    "type": "array",
                    "description": "The arguments passed through the run command"
                }
            },
        },
    },
}
    