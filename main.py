from rename_series import Renamer


def main():
    renamer = Renamer(
        "/mnt/External/Stuff/Video/Series/The Big Bang Theory/Season_12/",
        "The_Big_Bang_Theory",
    )

    # renamer.rename_dummy_files()
    renamer.rename_files(False)


if __name__ == "__main__":
    main()
