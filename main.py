import os
_raw_out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if not _raw_out_dir and os.path.isdir("/output"):
    _raw_out_dir = "/output"
if _raw_out_dir:
    try:
        os.makedirs(_raw_out_dir, exist_ok=True)
        _probe_path = os.path.join(_raw_out_dir, ".write-probe")
        with open(_probe_path, "w", encoding="utf-8") as _probe_file:
            _probe_file.write("")
        os.remove(_probe_path)
    except OSError:
        os.environ["MAKEFUN_OUTPUT_DIR"] = os.getcwd()

ENTRY_TEXT = "Ninety-nine deploys went fine this year. I have earned this one, and the 1% is not scheduled for a Friday."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        output_dir = "/output" if os.path.isdir("/output") else os.getcwd()
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
