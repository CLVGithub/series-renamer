import re
from os import listdir, rename, makedirs
from os.path import isfile, join


class Renamer:
    def __init__(self, directory, series_name):
        self._directory = directory
        self._series_name = series_name
        # TODO: add regex functionality to extract season supplied by user for multi-digit recognition
        self._re = r"^\D*[0]*(\d)\D*[0]*(\d*).*\.(avi|mp4|mov|mkv|flv|wmv|webm|mpeg|mpg|m4v|3gp|3g2|vob|ogv|ts|mts|m2ts|mxf|f4v|rm|rmvb|asf|divx|xvid)$"
        self._test_directory = directory + "rename_test/"
        self._file_names = [
            f for f in listdir(self._directory) if isfile(join(self._directory, f))
        ]

    def _create_dummy_files(self):
        # create dummy empty files to be renamed
        for f in self._file_names:
            open(self._test_directory + f, "w").close()

    def rename_dummy_files(self):
        makedirs(self._test_directory)
        self._create_dummy_files()
        self.rename_files(dummy=True)

    def rename_files(self, dummy):
        for f in self._file_names:
            pattern = self._re
            matches = re.findall(pattern, f)
            if matches:
                matches_tuple = matches[0]
                directory = self._test_directory if dummy else self._directory

                rename(
                    directory + f,
                    directory
                    + self._series_name
                    + "_S"
                    + matches_tuple[0]
                    + "E"
                    + ("0" if int(matches_tuple[1]) < 10 else "")
                    + matches_tuple[1]
                    + "."
                    + matches_tuple[2],
                )
