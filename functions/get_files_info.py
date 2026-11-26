import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abspath = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abspath, directory))
        valid_target_dir = os.path.commonpath([abspath, target_dir]) == abspath
        if valid_target_dir == False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if os.path.isdir(directory) == False:
            return f'Error: "{directory}" is not a directory'
        if valid_target_dir == True:
            return f'Success: "{directory}" is within the working directory'
    except Exception as e:
        return f"Error: {e}"
