import pandas as pd
#basically loads the pandas library - pandas helps us work with tables (data tables)
# as pd is just a short nickname 
#whenever pd is mentioned in the code - we use pandas to do something

import math #were gonna need it to calculate the square root for standard deviation and combinations 
import os


# --------------------------- Extra helper functions for the analytical model ------------------------------------------------------------------------------

def binomial_probability_exact(n, p, k): #this will provide us with the P of EXACTLY getting k wins in n games
    return math.comb(n, k) * (p ** k) * ((1 - p) ** (n - k)) # the binomial formula 
# since there are 2 outcomes: win/lose, and there are many games (attempts) - binomial

# n = num of games 
# p = probability of winning 
# k = desired number of games won 



def binomial_probability_at_least(n, p, k): #basically calculates P(X >= k) for when we want at least k wins. 
    #(alternative) we could program the code using the logic P(X >= k)=1-F(k-1) - where F(X) = cumulative distribution function 
    probability_total = 0 #counter for all the probabilities included 

    for wins in range(k, n + 1): #we use comb to do the combination of n and the wins 
        probability_current = math.comb(n, wins) * (p ** wins) * ((1 - p) ** (n - wins))
        probability_total = probability_total + probability_current

    return probability_total


def binomial_probability_at_most(n, p, k): #same, but now its P(X <= k) = F(k) in distribution func. = P(X = k) + P(X = k-1)...+ P(X = 0)
    probability_total = 0 #make countee to store all of the probabilities 

    for wins in range(0, k + 1): ##range does not include the final value, so we write k + 1 to make it specific to k
        probability_current = math.comb(n, wins) * (p ** wins) * ((1 - p) ** (n - wins))
        probability_total = probability_total + probability_current

    return probability_total


def build_probability_distribution(n, p): #this is the f(X) = probability function 
    possible_wins_local = [] # list with the possible number of wins
    probability_distribution_local = [] # list with the probabilities for each of those wins to happen (independent)

    for wins in range(0, n + 1):
        probability_current = math.comb(n, wins) * (p ** wins) * ((1 - p) ** (n - wins))
        possible_wins_local.append(wins) 
        probability_distribution_local.append(probability_current)
        # for every iteration, the lists will get one value added, therefore the probabilities match through the indexes

    return possible_wins_local, probability_distribution_local


def find_most_likely_wins(possible_wins_local, probability_distribution_local):
    highest_probability_local = max(probability_distribution_local) #finds the highest probability in the distribution

    most_likely_wins_local = possible_wins_local[0] 

    for i in range(len(probability_distribution_local)): #to iterate over every value 
        if probability_distribution_local[i] == highest_probability_local:
            most_likely_wins_local = possible_wins_local[i] #gets the number of wins to match with its probability through same index
            # when the loop finds the probability equal to the highest one, it takes the wins value at that same index

    return most_likely_wins_local, highest_probability_local # returns both the specific number of wins and its probability 


def build_distribution_dataframe(n, p, label): #here the probability function from above is made into a pandas table 
    #so that we can export it into the CSV later 
    wins_list, probability_list = build_probability_distribution(n, p)

    distribution_df = pd.DataFrame({ # DataFrame is basically a table with rows and columns where we'll store the info we want
        #this is a dictionary
        "scenario": label, #title of column 1 is scenario (key), and then the label will say home/away or anything (value)  
        "wins": wins_list, #title of column 2 is wins(key), shows the number of wins (increases by 1 per row) - gathered from wins:list we created (value)
        "probability": probability_list # title of column 3 is prob(key), where we use the prob list to add the probabilites for all the win values (value)
    })
    #will create the probability function in a table (DataFrame)

    distribution_df["probability"] = distribution_df["probability"].round(6)
    # go to the "probability" column in the DataFrame table we made, and round its values to 6 decimal places 
    # then restore the value in same column 

    return distribution_df #full table updated 


def clamp_probability(p): #basically to make sure that the probability stays within 0 and 1. (0 <= p <= 1)
    #we use this just in case when we include uncertainties, probabilities remain within the real interval (+/- 0.05)
    if p < 0:
        return 0
    elif p > 1:
        return 1
    else:
        return p


# --------------------------- Step 1: read the CSV file into a DataFrame ------------------------------------------------------------------------------

# A (df = DataFrame) is basically like an Excel sheet within Python.
df = pd.read_csv('data/lakers_2025_26_games_clean.csv')
# this basically tells python to go into the data folder
# it opens the CSV file that weve created with all the information from the games
# store it in the variable "df"

"""# Show the first 5 rows
print(df.head())
                            (this part isnt needed, it was just a trial)
# Show the column names
print("\nCOLUMN NAMES:")
print(df.columns)"""

# --------------------------- Step 2: basic season totals -----------------------------------------------------------------------------------------------

number_of_games = len(df) # counts all of the rows in the sheet from df which = all the number of games 
#returns an integer 

number_of_wins = df['lakers_win'].sum() #in the lakers win column we basically have as follows: 
# win = 1 (True)
# lose = 0 (False)
#therefore this will be like a counter using .sum() - adds all 1s together to collect wins 
#returns an integer 

number_of_losses = number_of_games - number_of_wins #self-explanatory 

# ------------------------------ Step 3: home and away splits ---------------------------------------------------------------------

home_games = df[df['game_location'] == 'Home'] #This filters the table and keeps only home games.
#it basially created a smaller table from the bigger table

away_games = df[df['game_location'] == 'Away'] #same thing for away games 

# Home and away wins
home_wins = home_games['lakers_win'].sum() 
#sum() creates a counter for all the wins WITHIN the home games 
#games still marked win = 1 and lose = 0 

away_wins = away_games['lakers_win'].sum() 
#same thing for away games 

# Home and away losses
home_losses = len(home_games) - home_wins #self explanatory 
away_losses = len(away_games) - away_wins #self explanatory 

# Averages - uses the mean() function to gather the average from all the games collected in "df"
average_points_scored = df["lakers_score"].mean() #average amount of points that the lakers scored 

average_points_allowed = df["opponent_score"].mean() #average amount of points they got scored 

average_point_margin = df["point_margin"].mean() #The difference between scores, if they win (+) if they lose(-).
#this caluclates the average of all of them. 

# Win probabilities

#P(Lakers Win) = total wins/total number of games played
overall_win_probability = number_of_wins / number_of_games 

#P(Lakers Win at home) = total number of wins at home/number of home games played
home_win_probability = home_wins / len(home_games) 
#use len to get the number of how many home games there are (rows, one for each game) 

#P(Lakers Win away) = total number of away wins/number of away games played
away_win_probability = away_wins / len(away_games)


# ------------------------------ Step 4: User-defined scenario modelling ------------------------------------------------

print("-" * 60)
print("USER-DEFINED SCENARIO MODELLING")
print("-" * 60)

future_games_input = input("Enter the number of future games you want to model: ")
while future_games_input.isdigit() == False or int(future_games_input) <= 0:
    future_games_input = input("Please enter a positive whole number for future games: ")

target_wins_input = input("Enter the number of wins you want to test: ")
while target_wins_input.isdigit() == False or int(target_wins_input) < 0 or int(target_wins_input) > int(future_games_input):
    target_wins_input = input("Please enter a whole number of wins between 0 and the number of future games: ")

user_n_games = int(future_games_input)
user_k_wins = int(target_wins_input)

# Using the user's values, we now calculate the main binomial insights for the selected scenario.
p_win = overall_win_probability

user_expected_wins = user_n_games * p_win
user_variance_wins = user_n_games * p_win * (1 - p_win)
user_standard_deviation_wins = math.sqrt(user_variance_wins)

user_probability_exactly_k_wins = binomial_probability_exact(user_n_games, p_win, user_k_wins)
user_probability_at_least_k_wins = binomial_probability_at_least(user_n_games, p_win, user_k_wins)
user_probability_at_most_k_wins = binomial_probability_at_most(user_n_games, p_win, user_k_wins)

user_possible_wins, user_probability_distribution = build_probability_distribution(user_n_games, p_win)
user_most_likely_wins, user_highest_probability = find_most_likely_wins(user_possible_wins, user_probability_distribution)


# ------------------------------ Step 5: Uncertainty in the estimated win probability --------------------------------------

# The season win probability is only an estimate based on a sample of games.
# We now measure uncertainty around that estimate using a standard error and a simple 95% confidence interval.

standard_error_p = math.sqrt((p_win * (1 - p_win)) / number_of_games)

# 1.96 is the usual z-value for an approximate 95% confidence interval.
confidence_interval_lower = p_win - (1.96 * standard_error_p)
confidence_interval_upper = p_win + (1.96 * standard_error_p)

confidence_interval_lower = clamp_probability(confidence_interval_lower)
confidence_interval_upper = clamp_probability(confidence_interval_upper)


# ------------------------------ Step 6: Sensitivity analysis ------------------------------------------------

# Instead of relying only on one point estimate for p, we now test multiple scenarios.
# This makes the model more serious because it shows how sensitive the future probabilities are to the assumed win rate.

p_pessimistic = clamp_probability(p_win - 0.05)
p_base = p_win
p_optimistic = clamp_probability(p_win + 0.05)

probability_exactly_k_pessimistic = binomial_probability_exact(user_n_games, p_pessimistic, user_k_wins)
probability_exactly_k_base = binomial_probability_exact(user_n_games, p_base, user_k_wins)
probability_exactly_k_optimistic = binomial_probability_exact(user_n_games, p_optimistic, user_k_wins)

probability_at_least_k_pessimistic = binomial_probability_at_least(user_n_games, p_pessimistic, user_k_wins)
probability_at_least_k_base = binomial_probability_at_least(user_n_games, p_base, user_k_wins)
probability_at_least_k_optimistic = binomial_probability_at_least(user_n_games, p_optimistic, user_k_wins)


# ------------------------------ Step 7: Home and away future scenario models --------------------------------------

# now we model future results separately for home/away games

p_home = home_win_probability #prob of winning at home (from before) - unnecessary, its just to make the variable shorter and renamed
p_away = away_win_probability #prob of winning away (from before)

user_probability_exactly_k_home = binomial_probability_exact(user_n_games, p_home, user_k_wins)
user_probability_exactly_k_away = binomial_probability_exact(user_n_games, p_away, user_k_wins)

user_probability_at_least_k_home = binomial_probability_at_least(user_n_games, p_home, user_k_wins)
user_probability_at_least_k_away = binomial_probability_at_least(user_n_games, p_away, user_k_wins)


# ------------------------------ Step 8: Full probability distribution table f(x) ---------------------------------------

# calculate the probability of getting:
# 0 wins, 1 win, 2 wins, ..., n wins, in the selected future games scenario

possible_wins = user_possible_wins #empty list for the values of wins (xi)
probability_distribution = user_probability_distribution #empty list for probability (Pi)

# ------------------------------ Step 9: Most likely number of wins ------------------------------------------------

# We now find which number of wins has the highest probability.

highest_probability = user_highest_probability # find the greatest probability within the list 

most_likely_wins = user_most_likely_wins
# basically in the probability func (f(x)) you look for whats the greatest probability, and check what number of wins is it. 
# ex: most likely outcome in the next n games is some number of wins


# ------------------------------ Step 10: Build exportable tables ------------------------------------------------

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


# ------------------------------ Step 11: Save outputs to files ------------------------------------------------

os.makedirs("results", exist_ok=True)

overall_distribution_df.to_csv("results/overall_distribution.csv", index=False)
home_distribution_df.to_csv("results/home_distribution.csv", index=False)
away_distribution_df.to_csv("results/away_distribution.csv", index=False)
pessimistic_distribution_df.to_csv("results/pessimistic_distribution.csv", index=False)
optimistic_distribution_df.to_csv("results/optimistic_distribution.csv", index=False)
all_distributions_df.to_csv("results/all_distributions.csv", index=False)
scenario_summary_df.to_csv("results/scenario_summary.csv", index=False)


# Print the results
print()
print("-" * 43)
print("****** LAKERS 2025-26 SEASON SUMMARY ******")
print("-" * 43)

print(f"Total number of games: {number_of_games}")
print(f"Wins: {number_of_wins}")
print(f"Losses: {number_of_losses}")
print()

print(f"Home record: {home_wins}-{home_losses}")
print(f"Away record: {away_wins}-{away_losses}")
print()

print(f"Average points scored: {average_points_scored:.2f}") #keeps the result constrained to 2 decimal places 
print(f"Average points allowed: {average_points_allowed:.2f}")
print(f"Average point margin: {average_point_margin:.2f}")
print()

print(f"Overall win probability: {overall_win_probability:.3f}") #3 decimal places 
print(f"Home win probability: {home_win_probability:.3f}")
print(f"Away win probability: {away_win_probability:.3f}")
print("-" * 43)
print()

print("-" * 60)
print("USER-DEFINED SCENARIO RESULTS")
print("-" * 60)
print(f"Future games selected by user: {user_n_games}")
print(f"Target wins selected by user: {user_k_wins}")
print(f"Expected wins in this scenario: {user_expected_wins:.3f}")
print(f"Variance in this scenario: {user_variance_wins:.3f}")
print(f"Standard deviation in this scenario: {user_standard_deviation_wins:.3f}")
print(f"Probability of exactly {user_k_wins} wins: {user_probability_exactly_k_wins:.3f}")
print(f"Probability of at least {user_k_wins} wins: {user_probability_at_least_k_wins:.3f}")
print(f"Probability of at most {user_k_wins} wins: {user_probability_at_most_k_wins:.3f}")
print(f"Most likely number of wins in this scenario: {user_most_likely_wins}")
print(f"Highest probability in this scenario distribution: {user_highest_probability:.3f}")
print("-" * 60)
print()

print("-" * 60)
print("UNCERTAINTY AROUND THE ESTIMATED WIN PROBABILITY")
print("-" * 60)
print(f"Estimated season win probability: {p_win:.3f}")
print(f"Standard error of estimated win probability: {standard_error_p:.4f}")
print(f"Approximate 95% confidence interval for true win probability: [{confidence_interval_lower:.3f}, {confidence_interval_upper:.3f}]")
print("-" * 60)
print()

print("-" * 60)
print("SENSITIVITY ANALYSIS")
print("-" * 60)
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
print("-" * 60)
print()

print("-" * 60)
print("HOME / AWAY / OVERALL SCENARIO COMPARISON")
print("-" * 60)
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
print("-" * 60)
print()

print("-" * 43)
print("****** FULL PROBABILITY DISTRIBUTION ******")
print("-" * 43)

for i in range(len(possible_wins)):
    print(f"Probability of exactly {possible_wins[i]} wins: {probability_distribution[i]:.3f}")

print("-" * 43)
print()

print("-" * 60)
print("FILES EXPORTED TO RESULTS FOLDER")
print("-" * 60)
print("overall_distribution.csv")
print("home_distribution.csv")
print("away_distribution.csv")
print("pessimistic_distribution.csv")
print("optimistic_distribution.csv")
print("all_distributions.csv")
print("scenario_summary.csv")
print("-" * 60)
print()