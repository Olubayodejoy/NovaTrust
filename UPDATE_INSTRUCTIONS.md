# NovaTrust research update

Copy the files in this update into the root of your existing NovaTrust repository. Replace `app.py` and `static/index.html` only. Add the notebook, research requirements, regression test, and this guide. Preserve `.git`, the remaining `static` files, `data`, `legacy`, `model.py`, your existing `README.md` and `requirements.txt`. The two replacements align the allowed sample ranges and term options with the observed CSV and expose a release identifier via `/api/metrics`. There is no evidence of constant predictions in the supplied local backend; the deployed instance has not been inspected.

1. In Git Bash, install research dependencies: `.venv/Scripts/python.exe -m pip install -r requirements-research.txt`.
2. Open `NovaTrust_Research.ipynb` in VS Code, select the `.venv` Python kernel and Run All. The notebook recreates the existing production model and compares it with simpler diagnostic baselines, audits the original dataset, and tests sensitivity. The notebook exports a reproducible research artifact into `research_outputs/` locally, not a replacement decision system.
3. Run `.venv/Scripts/python.exe check_predictions.py`. It verifies two distinct classifications and separate scores using fictional examples, as well as rejected invalid inputs.
4. Run `.venv/Scripts/python.exe -m uvicorn app:app --port 8000`, then open http://127.0.0.1:8000. Check the sample scenario, then switch the credit history and repeat. If this works locally but differs online, confirm the deployed commit in Render and hard refresh.
5. Review `git status` and stage only the six update files. Do not accidentally commit research output containing artifacts or any private data. Commit and push to the existing branch.

```bash
git add app.py static/index.html NovaTrust_Research.ipynb requirements-research.txt check_predictions.py UPDATE_INSTRUCTIONS.md
git commit -m "Add reproducible loan model research and prediction regression tests"
git push origin main
```

This research is for fictional scenario exploration only. Historical loan labels are not a reliable basis for real lending decisions, and removing demographic features does not establish fairness. Do not tune the model merely to force more diverse classifications.
