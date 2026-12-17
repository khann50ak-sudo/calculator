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
- Reused lab files, tests and examples: [/data, batch_calculator.py, batch_runner, calculator.py]
- Feature branch and PR: [coursework - branch name,]
- Self-review: [what you checked in the diff and the outcome]

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: [R 1, successful calculations]
-testing test_add_integers in test_batch_calculator.py
- Expected result and actual failure: [Failure was expected and the result. The error was a NotImplementedError as the function is not completed in the supplied code.Also when later testing the code I found that I must change all assert=Funtional lines to OK instead aswell as invalid operation to UNKNOWN_OPERATION.Furthermore, trying to run it again revealed my test_divide maths was wrong and was supposed to be 1.5 instead of 2.5]
- Before/fix commits: [d0253e7fa24dc8b8a336449eb1dd51dc1e080504 d0253e7fa24dc8b8a336449eb1dd51dc1e080504d0253e7fa24dc8b8a336449eb1dd51dc1e080504d0253e7fa24dc8b8a336449eb1dd51dc1e080504d0253e7fa24dc8b8a336449eb1dd51dc1e080504d0253e7fa24dc8b8a336449eb1dd51dc1e080504d0253e7fa24dc8b8a336449eb1dd51dc1e080504d0253e7fa24dc8b8a336449eb1dd51dc1e080504d0253e7fa24dc8b8a336449eb1dd51dc1e080504d0253e7fa24dc8b8a336449eb1dd51dc1e080504d0253e7fa24dc8b8a336449eb1dd51dc1e080504d0253e7fa24dc8b8a336449eb1dd51dc1e080504d0253e7fa24dc8b8a336449eb1dd51dc1e080504d0253e7fa24dc8b8a336449eb1dd51dc1e080504d0253e7fa24dc8b8a336449eb1dd51dc1e080504d0253e7fa24dc8b8a336449eb1dd51dc1e080504d0253e7fa24dc8b8a336449eb1dd51dc1e080504d0253e7fa24dc8b8a336449eb1dd51dc1e080504, After https://github.com/khann50ak-sudo/calculator/actions/runs/49919217471/job/153853037150, fa3ac908829dbbbecccbd9ce48e4bec01b2d5f9f]
- Failing/passing local runs: [-m pytest -v, which was saved in evidence/local-before.txt]
- Failing/passing CI runs: [https://github.com/khann50ak-sudo/calculator/actions/runs/49884297134,same commit hash, saved in evidence/ci-before.png and evidence/ci-before.txt with passing to be added]
- CI diagnosis: [The push event to the coursework bransh started the run. It ran the tests on Github where the job wasnt able to be carried out as it failed due to the NotImplementedError, therefore the process_calculation needs to be completed.]
- Cause and implementation fix: [The cause was proess_calculation had not been written. I implemented it in order to trim operations and check it is one of the four names, converts both operands to floats and checks for a zero divider last. The checks are in this order as that is hwo the values are passed in. ]

## 3. Repeatable checks and local hook

- Common check script: [scripts/check.sh in tandem with ./scripts/check.sh from the repository root. It runs python3 -m pytest -v and returns if its a pass or not.The pre hook calls it and the run the tests step in the .github also call the same script]
- Prerequisites and hook installation: [It needs python 3 , pytest and hooks/pre-commit]
- Blocked commit attempt: [ca82b3034b88026b1fe792ffebe9a371c8317588C. A deliberate fsiling test called test_deliberate_failure was added to test_batch_calculator.py and was staged. When the hook was ran, 1 failed whereas 18 passed printing commit blocked and successfully exiting as 1. The working tree state is test_batch_calculator.py staged with a failing test as git status --short shows M.]
- Permitted commit after the fix: [I removed the test so all 18 tests could pass  and so git commit could run the hook with the new hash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.]
- Hook limitations and independent CI checks: [The limit is that the pre-commit has to be installed locally as git does not copy hooks on clone. Hence, the CI runs the check independently meaning local an CI results stay consistant as they use the same scripts]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [commands and saved output/diagnostic paths]
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
- Python version and Docker environment: [what you used]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
