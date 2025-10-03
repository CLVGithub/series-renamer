import re
from os import listdir
from os.path import isfile, join


class Renamer:
    def __init__(self, directory, series_name):
        self._directory = directory
        self._series_name = series_name
        self._list_of_all_files()

    def _list_of_all_files(self):
        self._file_names = [
            f for f in listdir(self._directory) if isfile(join(self._directory, f))
        ]
        print(self._file_names)


if __name__ == "__main__":
    myrenamer = Renamer(
        "/mnt/External/Stuff/Video/Series/The Big Bang Theory/Season_3/",
        "Big Bang Theory",
    )
    for f in myrenamer._file_names:
        print(f)
