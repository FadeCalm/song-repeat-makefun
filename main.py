"""Write the song-on-repeat line to the output file.

Honours $MAKEFUN_OUTPUT_DIR when set, defaulting to /output.
The line (187 characters) is written as UTF-8 followed by a
single trailing newline.
"""

import os

LINE = "“Dreams” by Fleetwood Mac — I replay it for the moment the bass settles under Stevie Nicks like a car finding the coast road at 1:47 a.m., gas-station coffee going cold in the cup holder."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
