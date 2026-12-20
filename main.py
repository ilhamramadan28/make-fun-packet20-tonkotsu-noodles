import os

# One sentence only (178 chars): the egg-yolk and Kewpie mayo
# emulsion is the single upgrade, turning the seasoning packet
# into a glossy, tonkotsu-like sauce in seconds.
LINE = (
    "Whisk an egg yolk with Kewpie mayo and the seasoning packet, "
    "then toss in steaming noodles until every strand turns glossy, "
    "silky, and savory-rich like tonkotsu ramen in seconds."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
