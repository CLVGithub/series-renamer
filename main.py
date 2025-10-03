from rename_series import Renamer


def main():
    renamer = Renamer(
        "/mnt/External/Stuff/Video/Series/The Big Bang Theory/Season_12/",
        "The_Big_Bang_Theory",
    )

    # TODO: implement functionality to choose between dummy and normal

    # renamer.rename_dummy_files()
    renamer.rename_files(False)


if __name__ == "__main__":
    main()
