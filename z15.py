class Storage:
    def save(self, data):
        raise NotImplementedError("Реализуйте save в наследнике")


class MemoryStorage(Storage):
    def __init__(self):
        self.data=[]

    def save(self, data):
        self.data.append(data)
        print(f"MemoryStorage: сохранено «{data}», всего записей {len(self.data)}")


class FileStorage(Storage):
    def save(self, data):
        print(f"FileStorage: запись «{data}» в файл выполнена")

def main():
    try:
        Storage().save("данные")
    except NotImplementedError as error:
        print(f"Перехвачено NotImplementedError: {error}")

    memory=MemoryStorage()
    memory.save("первая запись")
    memory.save("вторая запись")

    file_storage=FileStorage()
    file_storage.save("отчёт")

if __name__=="__main__":
    main()