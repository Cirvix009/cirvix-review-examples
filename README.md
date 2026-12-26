# Cirvix code review examples

From [Cirvix](https://join.cirvix.com/), an AI code reviewer that runs your pull request before you merge it. It is not open yet: [join the waitlist](https://join.cirvix.com/). For something you can use today, see [cirvix-rules](https://github.com/Cirvix009/cirvix-rules), our open source security checks for pull requests.

Two small changes pass ordinary tests and break a specific promise to the user. Both examples contain an intentional bug. Download this repository using **Code → Download ZIP**, extract it and open a terminal in the folder containing this README. No packages, credentials or network calls are needed after download.

## The search box goes backwards

With Node.js 20 or newer, run `node --test search.test.mjs`.

A shopper types **cam**, then **camera**. The latest query should stay on screen. The test controls when each promise resolves.

| Completion order | Previous | Proposed | Fixed |
| --- | --- | --- | --- |
| cam then camera | camera | camera | camera |
| camera then cam | camera | **cam** | camera |

Expect five passes and one failure. In [search.mjs](search.mjs), replace the line that writes the result with `if (id === latest) visible = value` and rerun the command. All six checks should pass.

## Asking for zero returns twenty

With Python 3.9 or newer, run `python3 limit_test.py`. On Windows, use `py -3 limit_test.py`. An omitted limit means 20. An explicit zero requests no rows. The proposed implementation replaces both with 20.

In [limit_test.py](limit_test.py), replace the body of `proposed` with `return 20 if limit is None else limit` and rerun the command. All three cases should pass across all three implementations.

To find such a change in your own code, see our guide [How to compare the old and new version of an AI code change](https://join.cirvix.com/guides/compare-old-and-new-code). It has a short Node.js script for it.

## What the examples show

These hand-written fixtures demonstrate how to reproduce a finding. They do not measure an AI model’s accuracy. The Cirvix reviewer is in development.

What would make this review more useful? Open an issue with the example name and your suggestion. Please leave out private code, credentials and customer data.
