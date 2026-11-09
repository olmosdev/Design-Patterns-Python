from abc import ABC, abstractmethod
import zipfile  # Built-in module to create, read, write, append, and list ZIP files
import os       # Built-in module for interacting with the operating system (paths, directories)
from datetime import datetime  # Module to supply classes for manipulating dates and times
import shutil   # Built-in module for high-level file operations (copying, moving files)


class CompressorInterface(ABC):
    @abstractmethod
    def compress(self, file_path: str) -> str:
        """Compresses a given file and returns the output archive path."""
        pass


class BackupInterface(ABC):
    @abstractmethod
    def create(self, file_path: str) -> str:
        """Creates a backup of a given file and returns the backup path."""
        pass


class FileCompressor(CompressorInterface):
    def compress(self, file_path: str) -> str:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"The file {file_path} does not exist.")
            
        output_path = f"{file_path}.zip"
        with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zipf:
            zipf.write(file_path, os.path.basename(file_path))
        return output_path


class FileBackup(BackupInterface):
    def __init__(self, backup_dir: str = "backups") -> None:
        self.backup_dir = backup_dir
        os.makedirs(self.backup_dir, exist_ok=True)

    def create(self, file_path: str) -> str:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"The file {file_path} does not exist.")

        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        file_name = os.path.basename(file_path)
        backup_path = os.path.join(self.backup_dir, f"{file_name}_{timestamp}")
        
        shutil.copy2(file_path, backup_path)
        return backup_path


class FileFacade:
    def __init__(
        self,
        compressor: CompressorInterface,
        backup_service: BackupInterface
    ) -> None:
        self._compressor = compressor
        self._backup_service = backup_service

    def process(self, file_path: str) -> None:
        """Coordinates the backup and compression workflow for a file."""
        try:
            backup_path = self._backup_service.create(file_path)
            print(f"Backup successfully created at: {backup_path}")

            compressed_path = self._compressor.compress(file_path)
            print(f"File successfully compressed at: {compressed_path}")
            
        except Exception as e:
            print(f"An error occurred while processing the file: {e}")


if __name__ == "__main__":
    # Create a dummy file for demonstration purposes if it doesn't exist
    target_file = "doc2.txt"
    if not os.path.exists(target_file):
        with open(target_file, "w") as f:
            f.write("Sample content for testing file operations.")

    # Dependency Injection pattern applied to the Facade
    compressor_service = FileCompressor()
    backup_service = FileBackup()

    facade = FileFacade(
        compressor=compressor_service,
        backup_service=backup_service
    )
    
    facade.process(target_file)