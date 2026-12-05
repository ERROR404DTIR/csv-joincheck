# csv-joincheck

![Banner](assets/banner.svg)

Profile two CSV join keys before merging. Detect empty values, duplicates, unmatched keys and many-to-many join risks.

## Run
```bash
python3 main.py left.csv right.csv --left-key customer_id --right-key customer_id
```
Python 3.9+, no dependencies. Input files are read-only; no merged output is created.

## Tests
```bash
python3 -m unittest discover -s tests -v
```

MIT License.