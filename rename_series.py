import re
from os import listdir, rename
from os.path import isfile, join


class Renamer:
    def __init__(self, directory, series_name):
        self._directory = directory
        self._series_name = series_name
        self._re = "^[\D]*[0]*(\d)\D*[0]*(\d*).*\.(avi|mp4|mov|mkv|flv|wmv|webm|mpeg|mpg|m4v|3gp|3g2|vob|ogv|ts|mts|m2ts|mxf|f4v|rm|rmvb|asf|divx|xvid)$"
        self._file_names = [
            f for f in listdir(self._directory) if isfile(join(self._directory, f))
        ]

    def rename_files(self):
        print("File names before change:")
        for f in self._file_names:
            open("testfiles/" + f, "w").close()
            print(f)

        for f in self._file_names:
            pattern = rf"{self._re}"
            matches = re.findall(pattern, f)
            if len(matches) == 1:
                matches_tuple = matches[0]
                rename(
                    "testfiles/" + f,
                    "testfiles/"
                    + self._series_name
                    + "_S"
                    + matches_tuple[0]
                    + "E"
                    + ("0" if int(matches_tuple[1]) < 10 else "")
                    + matches_tuple[1]
                    + "."
                    + matches_tuple[2],
                )


if __name__ == "__main__":
    myrenamer = Renamer(
        "/mnt/External/Stuff/Video/Series/The Big Bang Theory/Season_1/",
        "The_Big_Bang_Theory",
    )

    myrenamer.rename_files()
