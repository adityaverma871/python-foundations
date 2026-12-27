from pathlib import Path
file_path = Path("abc.txt")

print(file_path.exists())
print(file_path.name)
print(file_path.suffix)


#creating a directory. 
folder = Path("data")
folder.mkdir(exist_ok = True)                                  #exist_ok=True prevents an error if the directory already exists.

#creating a file inside a directory
file_path = folder / "notes.txt"
file_path.write_text("learning python",encoding="utf-8")

#reading 
content = file_path.read_text(encoding="utf-8")
print(content)