# GROUNDED LENS — Evidence Coverage Evaluator

A transparent lexical baseline that checks whether answer sentences share meaningful terms with supplied evidence and identifies weakly supported sentences.

## Features
- Split answers into sentences and compare each with evidence snippets.
- Report best evidence match and overlap score per sentence.
- Set a configurable overlap threshold.
- Clearly label the score as a heuristic, not proof of factual correctness.

## Run
```bash
python -m unittest discover -s tests -v
python main.py check samples/answer.json --threshold 0.18
```
Python 3.10+, standard library only. Author: Anike-Moses Melie Jesse. MIT License.
