# Submission Checklist

Use this checklist before posting the final work on Google Classroom.

## Required by the Assignment

- [ ] Source code included
- [ ] Execution instructions included
- [ ] Report included
- [ ] Asymptotic analysis included
- [ ] Best case included
- [ ] Average case included
- [ ] Worst case included
- [ ] Θ notation included
- [ ] O notation included
- [ ] Ω notation included
- [ ] Space complexity included
- [ ] Benchmark charts included
- [ ] Ordered input benchmark included
- [ ] Reversed input benchmark included
- [ ] Random input benchmark included
- [ ] Critical operations collected
- [ ] Environment information discussed
- [ ] Deadline respected

## Commands to Run Before Submission

```bash
pip install -r requirements.txt
pytest
python benchmark.py --sizes 100,1000,10000,50000,100000
python generate_charts.py
python scripts/worst_case_demo.py
```

## Files to Submit

- Complete project folder or ZIP file
- `docs/final_report_pt_br.docx`
- `README.md`
- `results/benchmark_results.csv`
- `results/*.png`
- `results/environment.json`
