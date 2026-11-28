def main():
    records = []
    valid_count = 0

    with open("scores.txt", "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            parts = line.split(",")

            if len(parts) < 2:
                continue

            name = parts[0].strip()
            raw_score = parts[1].strip()

            score = int(raw_score)

            valid_count = valid_count + 1
            records.append([name, score])


    karim_score = 0
    for row in records:
        if row[0] == "Karim":
            karim_score = row[1]
            break

    print(karim_score)
    print(valid_count)

    updated = []
    for row in records:
        n = row[0]
        s = row[1]
        if n == "Nour":
            continue
        if n == "Maya":
            s = 88
        updated.append([n, s])

    with open("scores.txt", "w") as f_out:
        for row in updated:
            f_out.write(f"{row[0]}, {row[1]}\n")

    with open("pass.txt", "w") as f_pass:
        for row in updated:
            if row[1] >= 60:
                f_pass.write(f"{row[0]}\n")


if __name__ == "__main__":
    main()
