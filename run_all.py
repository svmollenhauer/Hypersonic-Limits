from plots import make_all_plots

def main() -> None:
    paths = make_all_plots(save=True, show=True)
    print("\nSaved plots:")
    for p in paths:
        print(" -", p)

if __name__ == "__main__":
    main()
