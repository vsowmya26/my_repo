Important pathlib methods
Method	Purpose
Path.exists()	Check whether a path exists
Path.is_file()	Check whether it is a file
Path.is_dir()	Check whether it is a directory
Path.iterdir()	List directory contents
Path.glob("*.log")	Find matching files
Path.rglob("*.log")	Find matching files recursively
Path.mkdir()	Create a directory
Path.rename()	Rename a file or directory
Path.unlink()	Delete a file



Method	Purpose
shutil.copy2()	Copy file and preserve metadata
shutil.move()	Move a file or directory
shutil.disk_usage()	Get total, used and free disk space
shutil.make_archive()	Create ZIP or other supported archives


exist_ok=True
Prevents FileExistsError when the target directory already exists.
parents=True
Creates missing parent directories as well as the target directory.

shutil.copy() copies file contents and permission mode.
shutil.copy2() copies file contents and attempts to preserve additional metadata, including modification and access timestamps.

Path.cwd() - Returns the current working directory from which the Python process is running.
Path(__file__).resolve().parent - Returns the absolute directory path containing the currently executing Python script..

Path("logs").glob("*.log") - Finds .log files directly inside logs (non-recursive).
Path("logs").rglob("*.log") -Finds .log files inside logs and all its nested subdirectories (recursive).

directory.mkdir(parents=True, exist_ok=True) 
parents= True -> It means Python creates any missing parent directories in the specified path.
exist_ok = True -> It prevents FileExistsError when the target directory already exists.