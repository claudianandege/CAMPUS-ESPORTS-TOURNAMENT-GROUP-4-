from datetime import datetime, timedelta
from models import Player, Referee, Coach, Team, TournamentManager


def attempt_invalid(label, action):
    try:
        action()
    except (ValueError, TypeError) as error:
        print(f"REJECTED ({label}): {error}")


def main():
    manager = TournamentManager()
    print("\n=== 1. REGISTER PARTICIPANTS ===")
    players = [
        Player("P001", "Amina", "amina@example.com", "AminaPro", 88),
        Player("P002", "Brian", "brian@example.com", "BrianPlays", 76),
        Player("P003", "Chloe", "chloe@example.com", "ChloeGG", 92),
        Player("P004", "Daniel", "daniel@example.com", "DanX", 81),
    ]
    referee = Referee("R001", "Mr. Okello", "okello@example.com", "Level 2")
    coach = Coach("C001", "Ms. Nansubuga", "coach@example.com", 4)
    for person in players + [referee, coach]:
        manager.register_participant(person)
        print(person.introduce())

    print("\n=== 2. CREATE TEAMS ===")
    team_a = Team("T001", "UCU Falcons", players[:2], coach)
    team_b = Team("T002", "UCU Titans", players[2:])
    manager.add_team(team_a)
    manager.add_team(team_b)
    print(team_a.get_team_details())
    print(team_b.get_team_details())

    print("\n=== 3. CREATE LEAGUE TOURNAMENT ===")
    tournament = manager.create_tournament(
        "league", "TR001", "UCU FIFA League", "EA Sports FC", 4
    )
    manager.register_team(team_a, tournament)
    manager.register_team(team_b, tournament)
    tournament.start_tournament()
    for home, away in tournament.generate_fixtures():
        print("Fixture:", home.team_name, "vs", away.team_name)

    print("\n=== 4. SCHEDULE AND COMPLETE A MATCH ===")
    match = manager.schedule_match(
        tournament, team_a, team_b, referee, datetime.now() + timedelta(days=1)
    )
    print("Scheduled:", match)
    manager.record_result(match, 3, 1)
    print("Completed:", match)
    winner = match.get_winner()
    print("Winner:", winner.team_name if winner else "Draw")
    print("Referee matches officiated:", referee.matches_officiated)

    print("\n=== 5. LEAGUE STANDINGS ===")
    for position, row in enumerate(tournament.calculate_standings(), 1):
        print(f"{position}. {row['team'].team_name} | Played {row['played']} | "
              f"W {row['wins']} | D {row['draws']} | L {row['losses']} | "
              f"Points {row['points']}")

    print("\n=== 6. VALIDATION DEMONSTRATIONS ===")
    attempt_invalid("negative skill rating", lambda: players[0].update_skill_rating(-5))
    attempt_invalid("rating above 100", lambda: setattr(players[0], "skill_rating", 120))
    attempt_invalid("empty player name", lambda: setattr(players[0], "name", " "))
    attempt_invalid("duplicate participant", lambda: manager.register_participant(players[0]))
    attempt_invalid("restart completed match", lambda: match.start_match())
    attempt_invalid("negative score", lambda: match.record_score(-1, 2))

    print("\n=== 7. TOURNAMENT MANAGER SUMMARY ===")
    print(manager.display_tournaments())


if __name__ == "__main__":
    main()
