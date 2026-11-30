# Hennge

## Try it interactively

Open PowerShell in this folder and run `python .\try_solution.py`.

```text
HENNGE fourth-power calculator
The sum includes zero and negative numbers.
How many test cases? 1

Case 1 of 1
How many integers should this case contain? 4
Enter 4 space-separated integers: -2 5 -3 0
Result: 97
```

If the number of values differs from the declared count, the runner prints `-1` and shows both counts.

## Run with challenge input

Run `python .\main.py` to enter the challenge input directly, or pipe in a file containing your test cases.

```powershell
Get-Content .\input.txt | python .\main.py
```
