import random
import timeit


def measure_sorted(values, repeat=5):
    """Đo thời gian trung bình một lần gọi sorted() tính theo ms."""
    total_sec = timeit.timeit(lambda: sorted(values), number=repeat)
    return (total_sec / repeat) * 1000


def main():
    n = 200000
    rng = random.Random(42)

    random_data = [rng.randint(0, 1000000) for _ in range(n)]
    sorted_data = list(range(n))
    reversed_data = list(range(n, 0, -1))

    nearly_sorted = list(range(n))
    for _ in range(n // 100):
        i = rng.randrange(n)
        j = rng.randrange(n)
        nearly_sorted[i], nearly_sorted[j] = nearly_sorted[j], nearly_sorted[i]

    datasets = [
        ("Ngẫu nhiên", random_data),
        ("Đã xếp", sorted_data),
        ("Xếp ngược", reversed_data),
        ("Đã xếp, đảo 1%", nearly_sorted),
    ]

    print("Dữ liệu 200.000 số | Thời gian sorted (ms)")
    for label, data in datasets:
        print(f"{label} | {measure_sorted(data):.2f}")

    # Minh họa tính ổn định bằng ví dụ bằng điểm
    players = [
        ("A_1", 1500),
        ("B_1", 1500),
        ("C_1", 1500),
        ("D_1", 1500),
    ]
    after_sort = sorted(players, key=lambda item: -item[1])
    print("\nMinh họa tính ổn định (cùng 1500 điểm):")
    print("Trước:", players)
    print("Sau  :", after_sort)


if __name__ == "__main__":
    main()