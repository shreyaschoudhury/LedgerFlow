# LedgerFlow

A local payment simulator built with Python, Flask and JavaScript. The terminal menu and web dashboard use the same JSON ledger. Transactions use fictional whole-dollar balances.

## Try it locally

From this folder on macOS or Linux, run

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 main.py
```

Choose 1 twice to create two demo accounts, such as Alice with 100 and Bobby with 0. Choose 6 to exit, then start the web server.

```bash
python3 app.py
```

Open [LedgerFlow](http://127.0.0.1:5057), select Alice and transfer 25 to Bobby. Switch accounts to verify balances of 75 and 25. Refresh the page to check persistence.

## How it works

- The browser loads saved balances from `GET /accounts` and submits deposits, withdrawals and transfers to `POST /transaction`.
- Python checks account names and amounts, rejects self-transfers and overdrafts, and records timestamps and transaction IDs.
- The terminal menu supports account creation and transfer history. The local file `ledgerflow.json` is excluded from Git.

Use fictional data only. This single-user demo has no authentication or real payment integration. Run the terminal menu and web server one at a time.
