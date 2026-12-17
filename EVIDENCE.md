# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: [fb3961ea5f8e632bbf6801f4c362fca18443c3d8]
- Reused lab files, tests and examples: [/data, batch_calculator.py, batch_runner, calculator.py, the lab Github actions workflow example]
- Feature branch and PR: [coursework - branch name,]
- Self-review: [I checked that the values in batch_calculator.py matched the brief and were in the correct order, as well as ensuring that the tests themselves were checking the correct conditions. Also, I made sure no cache files were produced.]

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: [R 1, successful calculations, testing test_add_integers in test_batch_calculator.py]
- Expected result and actual failure: [Failure was expected and the result. The error was a NotImplementedError as the function is not completed in the supplied code.Also when later testing the code I found that I must change all assert=Funtional lines to OK instead aswell as invalid operation to UNKNOWN_OPERATION.Furthermore, trying to run it again revealed my test_divide maths was wrong and was supposed to be 1.5 instead of 2.5]
- Before/fix commits: [Before d0253e7fa24dc8b8a336449eb1dd51dc1e080504, After https://github.com/khann50ak-sudo/calculator/actions/runs/49919217471/job/153853037150, fa3ac908829dbbbecccbd9ce48e4bec01b2d5f9f]
- Failing/passing local runs: [-m pytest -v, which was saved in evidence/local-before.txt]
- Failing/passing CI runs: [https://github.com/khann50ak-sudo/calculator/actions/runs/49884297134,same commit hash, saved in evidence/ci-before.png and evidence/ci-before.txt with passing to be added]
- CI diagnosis: [The push event to the coursework bransh started the run. It ran the tests on Github where the job wasnt able to be carried out as it failed due to the NotImplementedError, therefore the process_calculation needs to be completed.]
- Cause and implementation fix: [The cause was proess_calculation had not been written. I implemented it in order to trim operations and check it is one of the four names, converts both operands to floats and checks for a zero divider last. The checks are in this order as that is hwo the values are passed in. ]

## 3. Repeatable checks and local hook

- Common check script: [scripts/check.sh in tandem with ./scripts/check.sh from the repository root. It runs python3 -m pytest -v and returns if its a pass or not.The pre hook calls it and the run the tests step in the .github also call the same script]
- Prerequisites and hook installation: [It needs python 3 , pytest and hooks/pre-commit]
- Blocked commit attempt: [ca82b3034b88026b1fe792ffebe9a371c8317588C. A deliberate fsiling test called test_deliberate_failure was added to test_batch_calculator.py and was staged. When the hook was ran, 1 failed whereas 18 passed printing commit blocked and successfully exiting as 1. The working tree state is test_batch_calculator.py staged with a failing test as git status --short shows M.]
- Permitted commit after the fix: [I removed the test so all 18 tests could pass  and so git commit could run the hook with the new hash.]
- Hook limitations and independent CI checks: [The limit is that the pre-commit has to be installed locally as git does not copy hooks on clone. Hence, the CI runs the check independently meaning local an CI results stay consistant as they use the same scripts]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [python3 batch_runner.py data./normal.csv results.csv and python3 batch_runner.py data/mixed.csv mixed-results.csv, ran on the lab computer via virtual machine. Saved in evidence/mixed-results.csv, evidence/mixed-summary.txt and evidence/mixed-errors.txt]
- Container build/run commands and image tag: [Image tag calculator:local, built from commit cd4bc2c7b942cbf53b669f452705c39d94d30646 with docker build -t calculator:local. This is run with: docker run --rm -v "$PWD/data:/data:ro" -v "$PWD/out:/out" calculator:local /data/mixed.csv /out/mixed-results.csv and is the same for normal csv as well. Saved im evidence/docker-normal-results.csv, evidence/docker-mixed-results.csv, evidence/docker-mixed-summary.txt and evidence/docker-mixed-errors.txt.]
- Input/output transfer: [The runner reads the input CSV from /data. The results the runner writes appear in /out]
- Mixed-run interpretation: [ The summary counts the OK and ERROR rows "Processed 8: 4 succeeded, 4 failed." Record 2 was decribed as a DIVISION_BY_ZERO error and was written to the CSV as an ERROR. However, the prevailing lines were still carried out  as the failure is returned as data allowing the runner to exit with a status of 0. ]
- Python version and Docker environment: [I used the VM lab with python 3.10.12. The docker steps were ran in the Github Codespace as the lab accound did not have permission to do so.]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [The commit is 25498f0d39500ffce585b58f356bc2df835c4d41, CI run in https://github.com/khann50ak-sudo/calculator/actions/runs/50146055899. It is saved in evidence/ci-smoke-pass.png and evidence/ci-smoke-pass.txt. ]
- Test gate, image build and smoke-test outcomes: [ Scripts/check.sh passed with 18 tests, the image and the smoke check printed "SMOKE OK: 5 rows match."All three are green.]
- Smoke fixture and expected-output check: [Smoke/smoke.csv: 5 calculations: 3 succeed, 1 divide by zero, 1 unknown operation and smoke/smoke.expected.csv: the expected rows. scripts/compare_csv.py compares every rows status, the result and error code  with the expected file ]
- Failure handling: [The tests run first, then Github actions a failing step stops the job resulting in the image never being built.The smoke check  ignores the runner's exit status as it is always 0, therefore compare_csv.py exits as 1 if anything that fails the CI step happens.]
- Deliberte failure:[I changed a value in smoke.expected.csv from 42 to 43. https://github.com/khann50ak-sudo/calculator/actions/runs/50155796642/job/154665225245, commit: cfd076a51fcb08702d184b40144c8089a170f634. The check step failed with "SMOKE FAIL" showing that it expected 42.0. I then restored the value and the CI passed again.]
## 6. Reproduction notes

- Checkout tested during development: [d9beac6d6223934e3706e0bc7c1f0ec69d74bb65]
- Documented setup and commands tried: [The repository has been cloned from Github into a folder which was switched from the main branch to coursework and followed the commands in README.md in order.]
- Outcome and any limitations: [All the tests were passed, aside from the native and container which was later corrected. The smoke check also works printing "SMOKE OK." There were some silly mistakes done such as mismatched error texts in the first few steps which tripped me up for a while yet they were rectified. The main limitation was the docker file and finding the alternative which was the Github codebase meaning that it wasnt tested in the lab vm.]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
