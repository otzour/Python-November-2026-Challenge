# Python-November-2026-Challenge
*30 days, 32 projects. A month's project to learn Python.*

## About the challenge
- The challenge started on the second of November 2026.
- The objective was to create a Python project a day.
- I originally aimed to complete each project in about 20 minutes. I later scrapped it since I decided to focus on learning Python more.
- In the end, I had made 32 projects: one for each day and two bonus projects for days 5 and 18.

## The original rules and description
A Python coding challenge where I try to create one simple python project on each day of November.

I will try to complete each project in about 20 minutes. 20 minutes is not a hard limit for each challenge though.

- One project a day
- Try to finish each project in 20 minutes
- Use Python's standard library
- Have fun and learn some Python!

## About the challenge & original rules
I initially decided to only use Python's standard library. Later, I also decided to use external libraries, for example openai, since I wanted to learn how to use them.

## Requirements
- Python 3.10 or newer for match-case
- External libraries listed in requirements.txt
- An OpenAI API key and an internet connection for projects using the OpenAI API (days 10, 13, 24 and 28)
- Projects should be executed in a terminal
- Notes:
  - Using the OpenAI API may cost money
  - Python 3.10 is the theoretical minimum requirement. Compatibility on that version hasn't been individually tested.
 
## Installation
1. Clone the repository to your computer

       git clone https://github.com/otzour/Python-November-2026-Challenge.git

2. Move to the directory of the repository

       cd Python-November-2026-Challenge

3. Optional (recommended): Create a virtual environment

       python -m venv .venv
   
  - On Windows (PowerShell)
       
        .\.venv\Scripts\Activate.ps1

  - On macOS and Linux

        source .venv/bin/activate

4. Install the dependencies

       python -m pip install -r requirements.txt

## OpenAI API setup
This step is only required for projects that use the OpenAI API.

1. Get an OpenAI API key from [here](https://platform.openai.com/api-keys).
2. Make a copy of the `.env.example` file and rename it to `.env`.
3. In `.env`, replace `your_openai_api_key_here` with your OpenAI API key.

* Important: Do not share your OpenAI API key with anyone or post it on GitHub.
* API usage is billed separately from ChatGPT. You may need to add funds to your API account.
* You can buy API credits from [here](https://platform.openai.com/settings/organization/billing/overview).

## How to run
- Each day has its own folder.
- Every project can be launched separately from the repository's root folder.
- Example of how to launch day 1:

      python day01/day01.py

- The bonus projects are located in the folders `day05` and `day18`.
- Do not change the file structure since some projects need other files to function.

## Project list

| Day | Project | Description | External dependencies |
| --- | --- | --- | --- |
| 1 | Number Guessing Game | Guess a randomly generated number. | None |
| 2 | Password Generator | Generate a password with a lenght of 4 - 80 characters. | None |
| 3 | Rock Paper Scissors | Play rock, paper or scissors against a computer. | None |
| 4 | Four-Function Calculator | Calculate simple addition, subtraction, multiplication and division. | None |
| 5 | Reaction Time Test | Test your reaction time. | None |
| 5 Bonus | Cylinder Volume Calculator | Calculate the volume of a cylinder from the height and diameter (Useful for e.g. engines). | None |
| 6 | Dice Roller | Roll a die. | None |
| 7 | Stopwatch | Use a simple stopwatch. | None |
| 8 | Unit Converter | Convert between imperial and metric length, weight and temperature. | None |
| 9 | Word Counter | Type a sentence and check the word count. | None |
| 10 | AI Lottery Game | Play the lottery with free responses to yes / no questions. | openai, python-dotenv |
| 11 | To-Do List Manager | A To-Do list where you can add, view and remove tasks. | None |
| 12 | Expense Tracker | Track your expenses. Add, view and remove expenses and calculate your total expenses. | None |
| 13 | The Haunted House of Unexpected | Explore a haunted house and its nearby areas by answering freely to yes / no questions. The timelines are moderately long. There are also multiple choice questions. | openai, python-dotenv |
| 14 | Fruit Slot Machine | Spin the fruit slot machine. | None |
| 15 | Date Calculator | Calculate how many days are left until a date or how many days have passed since it. | None |
| 16 | Memory Game | Test your memory with numbers that get longer each round. | None |
| 17 | Temperature Converter | Convert temperatures between Fahrenheit and Celcius by entering the target unit and number. | None |
| 18 | Password Strength Checker | Check the strength of your password. | None |
| 18 Bonus | Password Generator & Strength Checker | Get a password from day 2 password generator and give it to day 18 to analyze. | None |
| 19 | Palindrome Detector | Write a word, sentence or a phrase and check if it is a palindrome. | None |
| 20 | The Abandoned Cabin | Try to escape the forest. The timelines are much shorter compared to day 13. | None |
| 21 | Random Draw | Let the computer choose the winner from many options for you. | None |
| 22 | Grade Average Calculator | Calculate your grade average using the Finnish grading scale of 4–10. | None |
| 23 | Rule-Based Chatbot | Chat with Sam Ctrlman, a rule-based chatbot from Anti-Intelligence. | None |
| 24 | Typing Speed Test | Test your typing speed with AI-generated text of approximately 5, 10 or 15 words. | openai, python-dotenv, Levenshtein |
| 25 | Prime Number Checker | Check if a number is prime. | None |
| 26 | File Extension Counter | Count files by their extensions in a folder. | None |
| 27 | PIN-Code Simulator | Set a PIN code and try to guess it within three attempts. | None |
| 28 | AI Random Story Generator | Let AI generate a random story for you. | openai, python-dotenv |
| 29 | Note Taking App | Add, view and remove notes in an app. | None |
| 30 | Mini Project Launcher | Quickly launch Day 5 Bonus, Day 8 or Day 28. | Indirectly through Day 28 |

## Project Highlight - Day 13 / The Haunted House of Unexpected
- The Day 13 challenge stands out from the rest of the challenges
- It's by far the biggest project out of all 32 projects
- It has 6 timelines, 49 scenes and a JSON-based game engine
- Features of the game:
  - It interprets the player's answers with AI, so answers like 'Absolutely' or 'Definitely not' can be accepted
  - It has an inventory system
  - The game can progress manually by pressing Enter after reading the text, or automatically after calculated or preset delays
- The structure of the timelines and the references between them were validated with `validate.py`, which was created with the help of AI. The final version passed validation with 0 errors and warnings 
- Developing the project got out of hand when adding new scenes. At one point, I had made so many timelines and scenes that I decided to move them into their own JSON files. Then I added many more features, like the ability to switch between timelines and jump to a specific scene in a timeline, which required me to make the game engine bigger

## Project-Specific Notes
| Day / Days | Notes | Requirements 
| --- | --- | --- |
| 07 | EOF may cause the program to freeze | ANSI-compatible terminal |
| 08 | Select the source note | - |
| 10, 13, 24, 28 | - | OpenAI API-key, an internet connection and access to the used model |
| 11, 12, 29 | The user's information is saved to a local JSON file | - | 
| 13 | The `timelines` folder is mandatory for playing the game. `validate.py` is an optional developer tool, and isn't required to run the game. | - | 
| 16 | The game uses OS specific commands to clear the terminal | - |
| 18 | It is only a simple password strength evaluator, not a professional cyber security tool | - |
| 18 Bonus | It uses Day 02 and Day 18 projects, so they are required | Day 02 and 08 files with original folder structure |
| 24 | - | The accuracy calculator leaves out letter size, spaces and punctuation marks. The sentence generated by AI may not always be the exact length |
| 26 | - | It only checks the selected folder, not any subfolders |
| 30 | Day 05 Bonus, 08, 28 projects and original folder structure | It launches other projects' files |
