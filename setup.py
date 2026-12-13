from os import path

with open("Program.dig", "r") as f:
    file: str = f.read()
with open("Program.dig", "w") as f:
    f.write(file[:file.index("<file>") + 6:] + path.abspath("BINARY/program.hex") + file[file.index("</file>")::])
