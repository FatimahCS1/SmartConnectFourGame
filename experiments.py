"""
Copyright (CC) 2026 Fatimah Abdullah Alhabshi, Sedra Amro Alyaseen, Majd Idris 
This software was developed as part of a project for CS1360 course at Imam 
Mohammad ibn Saud Islamic University. 
Permission is granted to use, copy, and modify this software for educational and non
commercial research purposes only, provided that proper attribution is given to the 
authors and the university. 
Commercial use, sublicensing, or redistribution for profit is prohibited without prior 
written approval from Imam Mohammad ibn Saud Islamic University. 
This program is distributed in the hope that it will be useful, but WITHOUT ANY 
WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS 
FOR A PARTICULAR PURPOSE.   
The above copyright notice and this permission notice shall be included in all copies or 
substantial portions of the Software. 

"""

import argparse
import itertools

from match_runner import play_game



DEPTHS = [2, 6, 10]
SIMULATIONS = [100, 1000, 2000]


def run_pairing(experiment, config1, config2, games, pairing_number):

    for game_number in range(games):

        if game_number % 2 == 0:
            yellow_ai = config1
            red_ai = config2
        else:
            yellow_ai = config2
            red_ai = config1

        result = play_game(yellow_ai, red_ai)

        print(
            f"{experiment}: {config1} vs {config2} | "
            f"Game {game_number + 1}/{games} | "
            f"Winner: {result['result']} | "
            f"Moves: {result['moves']} | "
            f"Time: {result['total_time']:.2f} seconds"
        )


def run_experiment(experiment, ai_type, settings, games):

   
    pairs = list(itertools.combinations_with_replacement(settings, 2))

    number = 1

    for setting1, setting2 in pairs:

        config1 = (ai_type, setting1)
        config2 = (ai_type, setting2)

        run_pairing(
            experiment,
            config1,
            config2,
            games,
            number,
        )

        number += 1


def run_experiment_c(games):

    
    ab_setting = 10
    mcts_setting = 1000

    print("\nExperiment C: Best Alpha-Beta vs Best MCTS")

    print(f"Alpha-Beta depth: {ab_setting}")
    print(f"MCTS simulations: {mcts_setting}\n")

    config1 = ("AB", ab_setting)
    config2 = ("MCTS", mcts_setting)

    run_pairing(
        "C",
        config1,
        config2,
        games,
        1,
    )


def main():

    parser = argparse.ArgumentParser(
        description="Connect Four AI experiments"
    )

    parser.add_argument(
        "experiment",
        choices=["a", "b", "c", "all"],
        help="Choose experiment A, B, C, or all",
    )

    parser.add_argument(
        "--games",
        type=int,
        default=2,
        help="Number of games for each pairing",
    )

    args = parser.parse_args()

   
    if args.games < 2 or args.games % 2 != 0:
        parser.error("--games must be an even number and at least 2")

    if args.experiment == "a" or args.experiment == "all":

        print("\n Experiment A: Alpha-Beta vs Alpha-Beta ")

        run_experiment(
            "A",
            "AB",
            DEPTHS,
            args.games,
        )

    if args.experiment == "b" or args.experiment == "all":

        print("\n Experiment B: MCTS vs MCTS ")

        run_experiment(
            "B",
            "MCTS",
            SIMULATIONS,
            args.games,
        )

    if args.experiment == "c" or args.experiment == "all":

        print("\n Experiment C: Best Alpha-Beta vs Best MCTS ")

        run_experiment_c(args.games)


if __name__ == "__main__":
    main()