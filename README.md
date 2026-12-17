# Calculator
Project overview:

This project aims to extend the work done in the labs in order to perform multiple calculations including CSV calculations. These calculations will be provided by the data file, which is then read and passed by the batch runner to the batch calculator where the CSV will be 
interpreted using the original calculator as the engine.

Success criteria:

1. It must be able to handle CSV calculations.
2. It must be able to handle addition, subtraction, multiplication and division.
3. It must be able to handle postive, negative and decimal numbers.
4. It must be able to handle errors whether its invalid numbers, operations or division by zero.
5. It must be able to handle carrying out the rest of operations if a prior one fails.
6. It must import the original calculators functions without starting a prompt.

Reused material:

1. The calculator cultivated through the various DevOps labs.
2. The batch_runner,py file that has been provided for the coursework.
3. The batch_calculator.py file that has been provided for the coursework.
4. The data file that provides the calculations to be carried out.
5. The EVIDENCE.md file provided by the coursework.
6. The SUBMISSION template provided by the coursework.

Software Requirements:

1. A linux environment was used in creation throughout.
2. Visual Studio Code was used to edit/create the python code, but nano was used to manage to edit majority of files.
3. Python 3.10.12 was the language used for the calculator.py as well as the  batch_calculattor.py.
4. Pytest 6.2.5 was used to run automated tests on the calculator functions.
5. Git 2.34.1 was used to track changes and manage the source code history.
6. Github was used to host the repository and manage checks through the Github actions.
7. Docker 29.9.2-2 but in the GitHub Codespace as the lab account could not install it.

Setup and native commands used:

1. To install the testing tools- python3 -m pip install -r requirements-dev.txt
2. To run the checks which is a script used locally- ./scripts/check.sh
3. To run the normal batch natively- python3 batch_runner.py data/normal.csv results.csv
4. To run the mixed batch natively- python3 batch_runner.py data/mixed.csv mixed-results.csv 
5. the runner prints the errors to standard errors as well as a summary to the standard output. This completed batch exits with a status of 0, despite any errors meaning the CSv naturally must be checked also.

Git hook setup:

1. Since hooks can not be copied when the repository is cloned, the hook then has to be installed itself - cp hooks/pre-commit .git/hooks/pre-commit   new line- chmod +x .git/hooks/pre-commit    new line- chmod+x scripts/check.sh
2. This allows the git commit be blocked if scipts/check.sh test fails.
3. The CI also runs the same script on every push/pull due to the fact the hook can be bypassed.

Docker build and run:

1. To build the image-   docker build -t calculator:local .
2. To create the output folder used-   mkdir -p out
3. To ensure the normal batch runs in the container-  docker run --rm -v "$PWD/data:/data:ro" -v "$PWD/out:/out" calculator:local /data/mixed.csv /out/normal-results.csv
4. To ensure the mixed batch runs in the container-    docker run --rm -v "$PWD/data:/data:ro" -v "$PWD/out:/out" calculator:local /data/mixed.csv /out/mixed-results.csv
5. Since the data is read only the container allows the input to be read, and the out folder allows the result of the CSV to be read outside of the container.
6. The image uses the python:3.13-slim base image.

Smoke check:

1. To build the image used in the CI-  docker build -t calculator:ci .  new line- ./scripts/smoke_check.sh calculator:ci
2. In the container smoke/smoke.csv is ran with every row compared to smoke/smoke.expected.csv via scripts/compare_csv.py
3. The smoke check fails if the CSV is different.
4. When the workflow in CI runs the tests, the image is vuilt as calculator:ci and then the smoke check is ran.

Release notes(cw-v1.0):

1. The process_calculation was implemented in batch_calculator .py, which trims the whitespace then checks for errors in the required order.
2. Tests for pytests and the new function were added as well as the original calculator functions.
3. scripts/check.sh was added , a pre-commit hook and a GitHub Actions workflow that uses the same script in case the hook is ignored.
4. The Dockerfile and .dockerignore was added as well as the CI steps that help with the smoke check and image.
5. All the evidence is in EVIDENCE.md as required with screenshots and some results in the evidence folder.

AI declaration:

For this project Claude was used to explain the concepts of the docker file and pointed me in the direction of using the  GitHub codebase in order to get around the permissions problem on the labs. Claude also explained the concept of how hooks are not copied with the clone, resulting in the CI adopting the same script. AI was also used to give me structure when writing this README.md by providing the titals past software requirements. Furthermore, there was an instance when instead of a hash being pasted into a file my GitHub token was instead. This lead to a misunderstanding of the error, and worried I may have ruined the project I asked Claude what the problem was, allowing it to be swiftly rectified.














A Python 3 calculator used from the Terminal, built step by step in SCCM4910.
## What it will do
Add, subtract, multiply and divide two numbers; display the result.
## How to run it
From Week 3: python3 calculator.py
Enter the first number, operator (+ - * /), then second number.
The program prints Result: followed by the answer.
Run: python3 calculator.py
#WEEK 4
THe run.sh has been made which should run the program
#WEEK 5
A test gate has been made that checks to see the operation is having the correct output..
5-3=2
2+3=5
6/2=3
4*3=12
5/2=2.5
