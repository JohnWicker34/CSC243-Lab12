



def points_by_team(scores, teams):
    totals = {}

    for t_name, members in teams.items():
        total_pts = 0
        for player in members:
            if player in scores:
                total_pts += scores[player]

        totals[t_name] = total_pts

    return totals


def main():
    scores = {}
    teams = {}

    with open("players.txt", "r") as file:
        for line in file:
            clean_line = line.strip()

            stuff = clean_line.split()

            p_name = stuff[0]
            pts = int(stuff[1])
            t_name = stuff[2]

            scores[p_name] = pts

            if t_name not in teams:
                teams[t_name] = []

            teams[t_name].append(p_name)

    print("Scores:", scores)
    print("Teams:", teams)
    res = points_by_team(scores, teams)
    print("Points by team:", res)


if __name__ == "__main__":
    main()
