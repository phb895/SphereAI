import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abspath = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abspath, directory))
        valid_target_dir = os.path.commonpath([abspath, target_dir]) == abspath
        if valid_target_dir == False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir) == False:
            return f'Error: "{directory}" is not a directory'
        dir_entries : list = os.listdir(target_dir)
        print(dir_entries)
        dir_str_list = list()
        for entry in dir_entries:
            entry_path = os.path.join(target_dir, entry)
            file_size = os.path.getsize(entry_path)
            is_dir = os.path.isdir(entry_path)
            entry_str = f"- {entry}: file_size={file_size} bytes, is_dir={is_dir}"
            dir_str_list.append(entry_str)
        dir_str_final = "\n".join(dir_str_list)
        return dir_str_final

    except Exception as e:
        return f"Error: {e}"



schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
