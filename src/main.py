import math
import os

import pandas as pd


DATA_FILE = "data/lakers_2025_26_games_clean.csv"
RESULTS_FOLDER = "results"


def binomial_probability_exact(n, p, k):
    return math.comb(n, k) * (p ** k) * ((1 - p) ** (n - k))


def binomial_probability_at_least(n, p, k):
    probability_total = 0

    for wins in range(k, n + 1):
        probability_total += binomial_probability_exact(n, p, wins)

    return probability_total


def binomial_probability_at_most(n, p, k):
    probability_total = 0

    for wins in range(0, k + 1):
        probability_total += binomial_probability_exact(n, p, wins)

    return probability_total


def build_probability_distribution(n, p):
    possible_wins = []
    probability_distribution = []

    for wins in range(0, n + 1):
        possible_wins.append(wins)
        probability_distribution.append(binomial_probability_exact(n, p, wins))

    return possible_wins, probability_distribution


def find_most_likely_wins(possible_wins, probability_distribution):
    highest_probability = max(probability_distribution)
    most_likely_wins = possible_wins[0]

    for i in range(len(probability_distribution)):
        if probability_distribution[i] == highest_probability:
            most_likely_wins = possible_wins[i]

    return most_likely_wins, highest_probability


def build_distribution_dataframe(n, p, label):
    wins_list, probability_list = build_probability_distribution(n, p)

    distribution_df = pd.DataFrame({
        "scenario": label,
        "wins": wins_list,
        "probability": probability_list
    })

    distribution_df["probability"] = distribution_df["probability"].round(6)

    return distribution_df


def clamp_probability(p):
    if p < 0:
        return 0
    elif p > 1:
        return 1
    else:
        return p


def get_positive_integer(message):
    user_input = input(message)

    while user_input.isdigit() == False or int(user_input) <= 0:
        user_input = input("Please enter a positive whole number: ")

    return int(user_input)


def get_target_wins(message, number_of_games):
    user_input = input(message)

    while user_input.isdigit() == False or int(user_input) < 0 or int(user_input) > number_of_games:
        user_input = input("Please enter a whole number of wins between 0 and the number of future games: ")

    return int(user_input)


def print_line(length=60):
    print("-" * length)


def main():
    df = pd.read_csv(DATA_FILE)

    number_of_games = len(df)
    number_of_wins = df["lakers_win"].sum()
    number_of_losses = number_of_games - number_of_wins

    home_games = df[df["game_location"] == "Home"]
    away_games = df[df["game_location"] == "Away"]

    home_wins = home_games["lakers_win"].sum()
    away_wins = away_games["lakers_win"].sum()

    home_losses = len(home_games) - home_wins
    away_losses = len(away_games) - away_wins

    average_points_scored = df["lakers_score"].mean()
    average_points_allowed = df["opponent_score"].mean()
    average_point_margin = df["point_margin"].mean()

    p_win = number_of_wins / number_of_games
    p_home = home_wins / len(home_games)
    p_away = away_wins / len(away_games)

    print_line()
    print("USER-DEFINED SCENARIO MODELLING")
    print_line()

    user_n_games = get_positive_integer("Enter the number of future games you want to model: ")
    user_k_wins = get_target_wins("Enter the number of wins you want to test: ", user_n_games)

    user_expected_wins = user_n_games * p_win
    user_variance_wins = user_n_games * p_win * (1 - p_win)
    user_standard_deviation_wins = math.sqrt(user_variance_wins)

    user_probability_exactly_k_wins = binomial_probability_exact(user_n_games, p_win, user_k_wins)
    user_probability_at_least_k_wins = binomial_probability_at_least(user_n_games, p_win, user_k_wins)
    user_probability_at_most_k_wins = binomial_probability_at_most(user_n_games, p_win, user_k_wins)

    possible_wins, probability_distribution = build_probability_distribution(user_n_games, p_win)
    most_likely_wins, highest_probability = find_most_likely_wins(possible_wins, probability_distribution)

    standard_error_p = math.sqrt((p_win * (1 - p_win)) / number_of_games)
    confidence_interval_lower = clamp_probability(p_win - (1.96 * standard_error_p))
    confidence_interval_upper = clamp_probability(p_win + (1.96 * standard_error_p))

    p_pessimistic = clamp_probability(p_win - 0.05)
    p_base = p_win
    p_optimistic = clamp_probability(p_win + 0.05)

    probability_exactly_k_pessimistic = binomial_probability_exact(user_n_games, p_pessimistic, user_k_wins)
    probability_exactly_k_base = binomial_probability_exact(user_n_games, p_base, user_k_wins)
    probability_exactly_k_optimistic = binomial_probability_exact(user_n_games, p_optimistic, user_k_wins)

    probability_at_least_k_pessimistic = binomial_probability_at_least(user_n_games, p_pessimistic, user_k_wins)
    probability_at_least_k_base = binomial_probability_at_least(user_n_games, p_base, user_k_wins)
    probability_at_least_k_optimistic = binomial_probability_at_least(user_n_games, p_optimistic, user_k_wins)

    user_probability_exactly_k_home = binomial_probability_exact(user_n_games, p_home, user_k_wins)
    user_probability_exactly_k_away = binomial_probability_exact(user_n_games, p_away, user_k_wins)

    user_probability_at_least_k_home = binomial_probability_at_least(user_n_games, p_home, user_k_wins)
    user_probability_at_least_k_away = binomial_probability_at_least(user_n_games, p_away, user_k_wins)

    overall_distribution_df = build_distribution_dataframe(user_n_games, p_win, "overall")
    home_distribution_df = build_distribution_dataframe(user_n_games, p_home, "home")
    away_distribution_df = build_distribution_dataframe(user_n_games, p_away, "away")
    pessimistic_distribution_df = build_distribution_dataframe(user_n_games, p_pessimistic, "pessimistic")
    optimistic_distribution_df = build_distribution_dataframe(user_n_games, p_optimistic, "optimistic")

    all_distributions_df = pd.concat(
        [
            overall_distribution_df,
            home_distribution_df,
            away_distribution_df,
            pessimistic_distribution_df,
            optimistic_distribution_df
        ],
        ignore_index=True
    )

    scenario_summary_df = pd.DataFrame({
        "scenario": ["pessimistic", "base", "optimistic", "home", "away"],
        "probability_used": [p_pessimistic, p_base, p_optimistic, p_home, p_away],
        "probability_exactly_k_wins": [
            probability_exactly_k_pessimistic,
            probability_exactly_k_base,
            probability_exactly_k_optimistic,
            user_probability_exactly_k_home,
            user_probability_exactly_k_away
        ],
        "probability_at_least_k_wins": [
            probability_at_least_k_pessimistic,
            probability_at_least_k_base,
            probability_at_least_k_optimistic,
            user_probability_at_least_k_home,
            user_probability_at_least_k_away
        ],
        "probability_at_most_k_wins": [
            binomial_probability_at_most(user_n_games, p_pessimistic, user_k_wins),
            binomial_probability_at_most(user_n_games, p_base, user_k_wins),
            binomial_probability_at_most(user_n_games, p_optimistic, user_k_wins),
            binomial_probability_at_most(user_n_games, p_home, user_k_wins),
            binomial_probability_at_most(user_n_games, p_away, user_k_wins)
        ]
    })

    scenario_summary_df["probability_used"] = scenario_summary_df["probability_used"].round(6)
    scenario_summary_df["probability_exactly_k_wins"] = scenario_summary_df["probability_exactly_k_wins"].round(6)
    scenario_summary_df["probability_at_least_k_wins"] = scenario_summary_df["probability_at_least_k_wins"].round(6)
    scenario_summary_df["probability_at_most_k_wins"] = scenario_summary_df["probability_at_most_k_wins"].round(6)

    os.makedirs(RESULTS_FOLDER, exist_ok=True)

    overall_distribution_df.to_csv("results/overall_distribution.csv", index=False)
    home_distribution_df.to_csv("results/home_distribution.csv", index=False)
    away_distribution_df.to_csv("results/away_distribution.csv", index=False)
    pessimistic_distribution_df.to_csv("results/pessimistic_distribution.csv", index=False)
    optimistic_distribution_df.to_csv("results/optimistic_distribution.csv", index=False)
    all_distributions_df.to_csv("results/all_distributions.csv", index=False)
    scenario_summary_df.to_csv("results/scenario_summary.csv", index=False)

    print()
    print_line(43)
    print("****** LAKERS 2025-26 SEASON SUMMARY ******")
    print_line(43)
    print(f"Total number of games: {number_of_games}")
    print(f"Wins: {number_of_wins}")
    print(f"Losses: {number_of_losses}")
    print()
    print(f"Home record: {home_wins}-{home_losses}")
    print(f"Away record: {away_wins}-{away_losses}")
    print()
    print(f"Average points scored: {average_points_scored:.2f}")
    print(f"Average points allowed: {average_points_allowed:.2f}")
    print(f"Average point margin: {average_point_margin:.2f}")
    print()
    print(f"Overall win probability: {p_win:.3f}")
    print(f"Home win probability: {p_home:.3f}")
    print(f"Away win probability: {p_away:.3f}")
    print_line(43)
    print()

    print_line()
    print("USER-DEFINED SCENARIO RESULTS")
    print_line()
    print(f"Future games selected by user: {user_n_games}")
    print(f"Target wins selected by user: {user_k_wins}")
    print(f"Expected wins in this scenario: {user_expected_wins:.3f}")
    print(f"Variance in this scenario: {user_variance_wins:.3f}")
    print(f"Standard deviation in this scenario: {user_standard_deviation_wins:.3f}")
    print(f"Probability of exactly {user_k_wins} wins: {user_probability_exactly_k_wins:.3f}")
    print(f"Probability of at least {user_k_wins} wins: {user_probability_at_least_k_wins:.3f}")
    print(f"Probability of at most {user_k_wins} wins: {user_probability_at_most_k_wins:.3f}")
    print(f"Most likely number of wins in this scenario: {most_likely_wins}")
    print(f"Highest probability in this scenario distribution: {highest_probability:.3f}")
    print_line()
    print()

    print_line()
    print("UNCERTAINTY AROUND THE ESTIMATED WIN PROBABILITY")
    print_line()
    print(f"Estimated season win probability: {p_win:.3f}")
    print(f"Standard error of estimated win probability: {standard_error_p:.4f}")
    print(f"Approximate 95% confidence interval for true win probability: [{confidence_interval_lower:.3f}, {confidence_interval_upper:.3f}]")
    print_line()
    print()

    print_line()
    print("SENSITIVITY ANALYSIS")
    print_line()
    print(f"Pessimistic probability used: {p_pessimistic:.3f}")
    print(f"Base probability used: {p_base:.3f}")
    print(f"Optimistic probability used: {p_optimistic:.3f}")
    print()
    print(f"P(exactly {user_k_wins} wins) - pessimistic: {probability_exactly_k_pessimistic:.3f}")
    print(f"P(exactly {user_k_wins} wins) - base: {probability_exactly_k_base:.3f}")
    print(f"P(exactly {user_k_wins} wins) - optimistic: {probability_exactly_k_optimistic:.3f}")
    print()
    print(f"P(at least {user_k_wins} wins) - pessimistic: {probability_at_least_k_pessimistic:.3f}")
    print(f"P(at least {user_k_wins} wins) - base: {probability_at_least_k_base:.3f}")
    print(f"P(at least {user_k_wins} wins) - optimistic: {probability_at_least_k_optimistic:.3f}")
    print_line()
    print()

    print_line()
    print("HOME / AWAY / OVERALL SCENARIO COMPARISON")
    print_line()
    print(f"Overall p used: {p_win:.3f}")
    print(f"Home p used: {p_home:.3f}")
    print(f"Away p used: {p_away:.3f}")
    print()
    print(f"P(exactly {user_k_wins} wins) using OVERALL probability: {user_probability_exactly_k_wins:.3f}")
    print(f"P(exactly {user_k_wins} wins) using HOME probability: {user_probability_exactly_k_home:.3f}")
    print(f"P(exactly {user_k_wins} wins) using AWAY probability: {user_probability_exactly_k_away:.3f}")
    print()
    print(f"P(at least {user_k_wins} wins) using OVERALL probability: {user_probability_at_least_k_wins:.3f}")
    print(f"P(at least {user_k_wins} wins) using HOME probability: {user_probability_at_least_k_home:.3f}")
    print(f"P(at least {user_k_wins} wins) using AWAY probability: {user_probability_at_least_k_away:.3f}")
    print_line()
    print()

    print_line(43)
    print("****** FULL PROBABILITY DISTRIBUTION ******")
    print_line(43)

    for i in range(len(possible_wins)):
        print(f"Probability of exactly {possible_wins[i]} wins: {probability_distribution[i]:.3f}")

    print_line(43)
    print()

    print_line()
    print("FILES EXPORTED TO RESULTS FOLDER")
    print_line()
    print("overall_distribution.csv")
    print("home_distribution.csv")
    print("away_distribution.csv")
    print("pessimistic_distribution.csv")
    print("optimistic_distribution.csv")
    print("all_distributions.csv")
    print("scenario_summary.csv")
    print_line()
    print()


if __name__ == "__main__":
    main()
