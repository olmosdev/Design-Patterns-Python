from abc import ABC, abstractmethod

class FileComponent(ABC):
    @abstractmethod
    def show(self, space = 0):
        pass

class FileLeaf(FileComponent):
    def __init__(self, name):
        self.__name = name

    def show(self, space = 0):
        print(' ' * space + f"- File: {self.__name}")

class FolderComposite(FileComponent):
    def __init__(self, name):
        self.__name = name
        self.__children: list[FileComponent] = []

    def add(self, component: FileComponent):
        self.__children.append(component)

    def remove(self, component: FileComponent):
        self.__children.remove(component)

    def show(self, space = 0):
        print(' ' * space + f"+ Folder: {self.__name}")
        for child in self.__children:
            child.show(space + 2)

if __name__ == "__main__":
    file1 = FileLeaf("file1.txt")
    file2 = FileLeaf("file2.txt")
    file3 = FileLeaf("file3.txt")

    root = FolderComposite("root")
    folder1 = FolderComposite("folder1")

    root.add(folder1)
    folder1.add(file1)
    folder1.add(file2)
    folder1.add(file3)

    root.show()





