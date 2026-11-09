import zipfile  # Built-in module to create, read, write, append, and list ZIP files
import os       # Built-in module for interacting with the operating system (paths, directories)
from datetime import datetime  # Module to supply classes for manipulating dates and times
import shutil   # Built-in module for high-level file operations (copying, moving files)


class FileCompressor:
    def compress(self, file_path: str) -> str:
        output_path = file_path + ".zip"
        with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zipf:
            zipf.write(file_path, os.path.basename(file_path))
        return output_path


class FileBackup:
    def __init__(self, backup_dir: str = 'backups') -> None:
        self.backup_dir = backup_dir
        os.makedirs(backup_dir, exist_ok=True)

    def create(self, file_path: str) -> str:
        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        backup_path = os.path.join(self.backup_dir, f"{file_path}_{timestamp}")
        shutil.copy2(file_path, backup_path)
        return backup_path


class FileFacade:
    def __init__(self) -> None:
        self.compressor = FileCompressor()
        self.backup = FileBackup()

    def process(self, file_path: str) -> None:
        backup_path = self.backup.create(file_path)
        print(f"Backup created at: {backup_path}")

        compressed_path = self.compressor.compress(file_path)
        print(f"File compressed at: {compressed_path}")


if __name__ == "__main__":
    facade = FileFacade()
    facade.process("doc.txt")