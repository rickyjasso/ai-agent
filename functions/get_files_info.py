import os

def get_files_info(working_directory, directory="."):
    try:
        wd_abs = os.path.abspath(working_directory)
        target_abs = os.path.abspath(os.path.join(wd_abs, directory))
        if not (target_abs == wd_abs or target_abs.startswith(wd_abs+os.sep)):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_abs):
            return f'Error: "{directory}" is not a directory'
        new_list = []
        for name in os.listdir(target_abs):
            temp = os.path.join(target_abs, name)
            size = os.path.getsize(temp)
            is_dir = os.path.isdir(temp)
            new_list.append(f" - {name}: file_size={size} bytes, is_dir={is_dir}")
        return "\n".join(new_list)
    except Exception as e:
        return f"Error: {e}"
            
