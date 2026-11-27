import os
try:
    def point_by_team(scores,teams):
        pbt = {}
        for team in teams:
            names = teams[team]
            score = 0
            for name in names:
                score += scores[name]
            pbt[team] = score
        return pbt
    players = open('C:\\Users\\Ali Jalloul\\players.txt', 'r')
    scores = {}
    teams = {}
    for line in players:
        line = line.split()
        if line[0] != '':
            scores[line[0]] = int(line[1])
            if line[2] not in teams:
                teams[line[2]] = [line[0]]
            else:
                teams[line[2]].append(line[0])
    print(f'Scores: {scores}')
    print(f'Teams: {teams}')
    print(f'Points by team: {point_by_team(scores,teams)}')

    players.close()
except FileNotFoundError:
    print('File not found.')