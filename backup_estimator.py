from math import isfinite


def read_positive(prompt, number_type=float):
    while True:
        try:
            value = number_type(input(prompt))
            if value > 0 and (number_type is int or isfinite(value)):
                return value
        except ValueError:
            pass

        if number_type is int:
            print("Enter a whole number greater than zero.")
        else:
            print("Enter a number greater than zero.")


def main():
    count = read_positive("Number of files: ", int)
    total_mb = 0
    for i in range(1, count + 1):
        total_mb += read_positive(f"Size of file {i} (MB): ")

    available_gb = read_positive("Available storage (GB): ")
    speed = read_positive("Transfer speed (Mbps): ")
    available_mb = available_gb * 1024
    seconds = total_mb * 8 / speed

    print(f"Total size: {total_mb:.2f} MB")
    print(f"Estimated time: {seconds:.2f} seconds")
    if total_mb <= available_mb:
        print("The backup fits.")
        remaining = available_mb - total_mb
        print(f"Space left: {remaining:.2f} MB")
        if remaining < available_mb * 0.10:
            print("Warning: less than 10% of the available space will remain.")
    else:
        print("The backup does not fit.")
        print(f"Extra space needed: {total_mb - available_mb:.2f} MB")


if __name__ == "__main__":
    main()
