# Lakers Probability Lab

## Project Overview

Lakers Probability Lab is a beginner-friendly Python analytics project that uses real Los Angeles Lakers game data and statistics to model future win scenarios using probability, uncertainty, and sensitivity analysis.

The project begins with a simple question:

> Given the Lakers' past performance, what can probability tell us about possible future outcomes?

Instead of only summarizing wins and losses, this project turns performative results into a small probability modelling tool. The user can choose a future number of games and a target number of wins, and the program estimates the probability of reaching that outcome under different assumptions.

This project was created as part of my development in Python, statistics, probability, and analytical modelling. My goal was not only to build something that works, but also to create a project that other beginners can understand, run, and learn from. This is why, throughout the code I decided to implement simple comments to help the audience comprehend every step taken along the way. 

---

## Why I Built This Project

Many beginner finance or analytics projects focus on common topics such as stock price prediction or basic portfolio analysis. I wanted to build something different, while still developing skills that are relevant to data-driven decision-making. I wanted something that stood out, and allowed me to combine my passion and admiration for the sport into a potential decision-making mechanism. 

Basketball provides a clear and intuitive environment for probability modelling:

- Each game can be treated as a win/loss event, so we used binomial distribution
- Historical results can be used to estimate probabilities 
- Future scenarios can be modelled using discrete random variables 
- Different assumptions can be tested through sensitivity analysis

Although the project uses Lakers game data, the logic is transferable to other fields where uncertainty matters, including sports analytics, investing, risk analysis, and decision-making under uncertainty. 

The broader motivation behind the project is to strengthen my quantitative thinking and build a foundation for more advanced analytical work in the future. 

---

## Project Story

The idea behind this project came from wanting to make probability feel less abstract, and more of a personal guide for me to truly analize and understand the quantitative meaning behind the performance of my favorite NBA team.

In class, concepts such as expected value, variance, standard deviation, and binomial distributions are often taught through textbook examples. I wanted to apply those same ideas to something more real and engaging where I could truly gather a glimpse into modelling.

The Lakers were a natural choice because I follow basketball and wanted the project to feel more personal and unique. From there, the project evolved from a simple season summary into a scenario analysis tool.

The final version asks:

> If we estimate the Lakers' win probability from historical performative data, how likely are different future outcomes?

I then wanted to go further by asking:

- What if the Lakers perform slightly worse than expected?
- What if they perform slightly better?
- How does the model change at home versus away?
- How uncertain is the estimated win probability itself?

This makes the project more than a statistics exercise. It becomes a small model for thinking under uncertainty.

---

## What the Program Does

The program:

1. Loads Lakers game data from a CSV file.
2. Calculates basic season statistics.
3. Separates home and away performance.
4. Estimates empirical win probabilities.
5. Allows the user to choose:
   - number of future games to model
   - target number of wins
6. Applies the binomial distribution to estimate:
   - probability of exactly "k" wins
   - probability of at least "k" wins
   - probability of at most "k" wins
7. Calculates:
   - expected wins
   - variance
   - standard deviation
8. Estimates uncertainty around the win probability using a standard error and approximate 95% confidence interval.
9. Runs sensitivity analysis using:
   - pessimistic case
   - base case
   - optimistic case
10. Compares:
   - overall win probability
   - home win probability
   - away win probability
11. Exports result tables into CSV files.

---

## Key Statistical Concepts Used

### Empirical Probability

The model begins by estimating the Lakers' win probability from observed results:

P(Lakers win) = number of Lakers wins / total number of games

### Binomial Distribution

The project models future games as a binomial random variable:
X = number of Lakers wins in n future games
A binomial model is appropriate because each game is simplified into two outcomes:
- win
- loss

The model calculates:
P(X = k)
P(X >= k)
P(X <= k)

This allows the user to test different future scenarios.

### Expected Value
The expected number of wins is calculated as:

E(X) = n * p

This gives the average number of wins expected over the selected number of future games.

### Variance and Standard Deviation
The variance is calculated as:

Var(X) = n * p * (1 - p)

The standard deviation is:

SD(X) = sqrt(Var(X))

These values help measure how spread out the possible outcomes are.

### Uncertainty Around the Estimate
The observed win probability is only an estimate based on available data.
To account for this, the project calculates the standard error of the estimated probability:

SE = sqrt(p * (1 - p) / n)

It then builds an approximate 95% confidence interval:

p ± 1.96 * SE

This gives a range of plausible values for the true win probability.

### Sensitivity Analysis
The project also tests how results change when the win probability is adjusted.
It uses:

pessimistic case = p - 0.05
base case = p
optimistic case = p + 0.05

This helps avoid relying too heavily on one single estimate.

## Limitations
This project is intentionally simple and educational for myself, and for anyone who decides to read the code.
Important limitations:
- The model assumes each game is independent.
- The model assumes a constant win probability within each scenario.
- It does not adjust for opponent strength.
- It does not include injuries, rest days, travel, player availability, or schedule difficulty.
- It uses historical win rate as the main probability estimate.
- It is not a betting model and should not be treated as betting advice.

These limitations are important because real-world forecasting is more complex. However, the purpose of this project is to build a strong foundation in probability modelling and uncertainty analysis.

## Future Improvements
Possible future improvements include:
- Adding opponent strength adjustment
- Incorporating betting odds to identify underdog situations
- Comparing model probability with market-implied probability
- Adding expected value analysis
- Visualizing probability distributions with charts
- Testing different seasons
- Creating a Streamlit dashboard
- Applying the same framework to another sport or dataset

The most important future extension would be to compare the model's estimated probabilities with market odds. That would make the project more directly connected to pricing, value detection, and decision-making under uncertainty.

## Skills Demonstrated
This project demonstrates:

- Python fundamentals
- CSV data handling
- pandas DataFrames
- descriptive statistics
- empirical probability
- binomial probability modelling
- uncertainty estimation
- confidence intervals
- sensitivity analysis
- scenario analysis
- exporting analytical outputs
- beginner-friendly code documentation