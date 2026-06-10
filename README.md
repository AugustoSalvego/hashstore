# HashStore

HashStore is a lightweight NoSQL-style database implemented from scratch in Python using a custom Hash Table with Separate Chaining collision handling.

The project was built for the final assignment in Algorithm Analysis and Design. It includes a Python core, a Flask web interface, a command-line interface, JSON persistence, automated tests, empirical benchmarking, chart generation, and a rigorous asymptotic analysis.

## Features

- Custom Hash Table implementation
- Separate Chaining for collision handling
- Dynamic resizing based on load factor
- CRUD operations: insert, search, delete, list
- JSON persistence on disk
- Flask web interface
- Multilingual interface: English, Portuguese, and Italian
- English as the default interface language
- Automated stress tests
- Benchmark with ordered, reversed, and random inputs
- Comparison against Python's built-in `dict`
- Benchmark charts for the final report
- Worst-case collision demonstration

## Technologies

- Python
- Flask
- HTML
- CSS
- JavaScript
- Matplotlib
- Pytest

## Project Structure

```text
hashstore/
├── app.py
├── main.py
├── benchmark.py
├── generate_charts.py
├── requirements.txt
├── README.md
├── hashstore/
│   ├── __init__.py
│   ├── hash_table.py
│   └── storage.py
├── static/
│   ├── script.js
│   └── style.css
├── templates/
│   └── index.html
├── tests/
│   └── test_hashstore.py
├── scripts/
│   └── worst_case_demo.py
├── docs/
│   ├── final_report_pt_br.docx
│   ├── ANALYSIS.md
│   └── SUBMISSION_CHECKLIST.md
└── results/
    └── generated benchmark files
```

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Running the Web Interface

```bash
python app.py
```

Open the browser at:

```text
http://127.0.0.1:5000
```

The interface starts in English and includes a language selector in the top-right corner.

## Running the Command-Line Interface

```bash
python main.py
```

Example commands:

```text
SET student:1 {"name":"Ana","course":"Computer Science"}
GET student:1
DELETE student:1
LIST
METRICS
SAVE
LOAD
EXIT
```

## Running Tests

```bash
pytest
```

Or:

```bash
python tests/test_hashstore.py
```

## Running the Benchmark

Default benchmark:

```bash
python benchmark.py
python generate_charts.py
```

Custom input sizes:

```bash
python benchmark.py --sizes 100,1000,10000,50000,100000
python generate_charts.py
```

The generated files are saved in the `results/` folder:

- `benchmark_results.csv`
- `environment.json`
- `insert_time_comparison.png`
- `search_time_comparison.png`
- `hashstore_collisions.png`
- `hashstore_avg_search_comparisons.png`
- `hashstore_max_bucket_size.png`
- `theoretical_growth.png`

## Worst-Case Demonstration

```bash
python scripts/worst_case_demo.py
```

This script forces all keys into the same bucket to demonstrate why hash table operations degrade to `O(n)` in the worst case.

## Asymptotic Analysis Summary

Let:

- `n` be the number of stored records
- `m` be the number of buckets
- `α = n / m` be the load factor

With a good hash distribution and a bounded load factor, the expected chain length is constant. Therefore:

| Operation | Best Case | Average Case | Worst Case |
|---|---:|---:|---:|
| Insert / Update | Ω(1) | Θ(1) amortized | O(n) |
| Search | Ω(1) | Θ(1) | O(n) |
| Delete | Ω(1) | Θ(1) | O(n) |
| List all records | Θ(n) | Θ(n) | Θ(n) |
| Resize / Rehash | Θ(n) | Θ(n) | Θ(n) |

Space complexity is `Θ(n + m)`. Since the implementation keeps the load factor bounded by resizing, `m = Θ(n)`, so the effective space complexity is `Θ(n)`.

## Academic Deliverables

The project includes:

- Source code
- Execution instructions
- Automated tests
- Benchmark scripts
- Charts
- Environment data
- Final report
- Analytical complexity documentation
- Submission checklist

## Author

Danilo Augusto Salvego dos Santos  
GitHub: [AugustoSalvego](https://github.com/AugustoSalvego)
