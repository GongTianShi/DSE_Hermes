"""Display the current Hermes inputs. Engineering models will be added after review."""

from inputs.mission_analysis import hermes_1, hermes_2


def main():
    print("Hermes mission inputs")
    print(f"{'Parameter':<34} {'Hermes 1':>12} {'Hermes 2':>12}")
    for name, value in vars(hermes_1).items():
        if name.startswith("_"):
            continue
        other = getattr(hermes_2, name)
        first = "TBD" if value is None else str(value)
        second = "TBD" if other is None else str(other)
        print(f"{name:<34} {first:>12} {second:>12}")


if __name__ == "__main__":
    main()
