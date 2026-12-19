# Quickstart: Jupyter Notebook Editor

1. `npm ci`, `npm run generate`, `npm run build` in `etalii.adp.ide.plicea`; `npm run online` (or open `dist/pages` as the online version, `?backend=browser`).
2. Open Atlas Platform, area Science, "Charging load analysis": cells show with their saved outputs; nothing runs; Problems is empty.
3. Open `data-analysis/notebooks/Forecast error analysis`: it opens in the new editor (formerly analysis-notebook).
4. Press B, type `1 + 1`, Shift+Enter: Python in the page starts (status starting, then idle) and `2` shows as `[1]`'s result; Undo takes the run back, Undo again the cell.
5. Run All: the chart and the table show; the error cell shows its traceback in colour and Run All stops there.
6. In the text view, delete an output's `"output_type"`: Problems lists the finding at its line; back in the editor, the cell is marked.
7. Program only: with `pip install jupyter_server ipykernel` done, the kernel picker lists "Jupyter on this computer" and its kernels; run the notebook there.
8. Ask the agent "add a Markdown cell above the chart that explains it": it shows at once and is one Undo step.
