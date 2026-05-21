from cx_Freeze import setup, Executable
import sys

build_exe_options = {
    "packages": ["tkinter", "sqlite3"],
    "include_files": [],
    "excludes": []
}

base = None
if sys.platform == "win32":
    base = "Win32GUI"

setup(
    name="SistemaVendasEcoBox",
    version="3.0",
    description="Sistema Completo de Vendas EcoBox",
    options={"build_exe": build_exe_options},
    executables=[Executable("main.py", base=base, icon=None)]
)