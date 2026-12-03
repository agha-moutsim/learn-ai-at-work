"""Build the local Copperleaf month-end receivables draft."""

import argparse
import csv
import re
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
BANDS = {0: "Not yet due", 30: "1–30", 60: "31–60", 90: "61–90", float("inf"): "Over 90"}


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def build_report(run_date, copperleaf, corrections_path=HERE / "corrections.csv"):
    invoices_path = copperleaf / "invoices.csv"
    payments_path = copperleaf / "payments-week-44.csv"
    customers_path = copperleaf / "customers.csv"
    policy_path = copperleaf / "policies" / "credit-and-collections-policy.md"
    policy = policy_path.read_text(encoding="utf-8-sig")
    version = re.search(r"(?m)^\| Version \| ([^|]+?) \|", policy)
    # Recheck the fixed thresholds before using a different policy version.
    if version is None or version[1] != "4.0":
        raise ValueError("Expected policy version 4.0; review the rules before running.")

    customers = {row["customer_id"]: row for row in read_csv(customers_path)}
    invoices = [
        row for row in read_csv(invoices_path)
        if date.fromisoformat(row["invoice_date"]) <= run_date
    ]
    remaining = [Decimal(row["amount"]) - Decimal(row["amount_paid"]) for row in invoices]
    corrections = defaultdict(set)
    for row in read_csv(corrections_path):
        if row["confirmed_by"].strip() and row["date"] and date.fromisoformat(row["date"]) <= run_date:
            corrections[row["payment_id"]].add(row["invoice_no"])

    payments = read_csv(payments_path)
    payment_counts = Counter(row["payment_id"] for row in payments)
    unallocated = []
    for payment in payments:
        if date.fromisoformat(payment["date_received"]) > run_date:
            continue
        amount = Decimal(payment["amount"])
        confirmed = corrections[payment["payment_id"]]
        matches = []
        for index, invoice in enumerate(invoices):
            if not 0 < amount <= remaining[index]:
                continue
            if confirmed:
                matches_payment = invoice["invoice_no"] in confirmed
            else:
                customer = customers[invoice["customer_id"]]
                matches_payment = (
                    invoice["invoice_no"] == payment["reference"]
                    and customer["name"] == payment["payer_name"]
                    and remaining[index] == amount
                )
            if matches_payment:
                matches.append(index)

        # An ambiguous confirmation or duplicate receipt needs a person.
        if len(matches) == 1 and len(confirmed) <= 1 and payment_counts[payment["payment_id"]] == 1:
            remaining[matches[0]] -= amount
        else:
            unallocated.append(payment)

    bands = dict.fromkeys(BANDS, Decimal("0"))
    balances = defaultdict(Decimal)
    overdue_holds = defaultdict(list)
    notices = []
    disputed = []
    for invoice, balance in zip(invoices, remaining):
        if balance <= 0:
            continue
        customer_id = invoice["customer_id"]
        days = (run_date - date.fromisoformat(invoice["due_date"])).days
        number = invoice["invoice_no"]
        balances[customer_id] += balance
        if days > 60:
            overdue_holds[customer_id].append(f"{number} ({days} days overdue)")
        if invoice["status"].casefold() == "disputed":
            disputed.append((number, balance))
            continue
        bands[next(ceiling for ceiling in BANDS if days <= ceiling)] += balance
        # Day 60 starts the next stage in the reminder schedule.
        if 45 <= days < 60:
            notices.append(f'{number} | {customers[customer_id]["name"]} | {days} | {balance:,.2f}')

    top = []
    holds = []
    for customer_id in sorted(balances, key=lambda key: (-balances[key], key)):
        customer = customers[customer_id]
        limit = Decimal(customer["credit_limit"])
        balance = balances[customer_id]
        name = customer["name"]
        if len(top) < 5:
            top.append(f"{name} | {balance:,.2f} | {limit:,.2f}")
        reasons = overdue_holds[customer_id]
        if balance > limit * Decimal("1.10"):
            reasons.append("balance more than 10% over limit")
        if reasons:
            holds.append(f"- {name} ({balance:,.2f} open, {limit:,.2f} limit). " + "; ".join(reasons))

    inputs = [HERE / "instructions.md", invoices_path, payments_path, customers_path,
              policy_path, corrections_path]
    lines = [
        "# Copperleaf month-end receivables — draft",
        "",
        f"Run date: {run_date.isoformat()}  ",
        f"Policy version: {version[1]}",
        "",
        "Inputs",
        *(f"- `{path.resolve()}`" for path in inputs),
        "",
        f"**Total open: {sum(balances.values()):,.2f}**",
        "",
        "## Aging",
        "",
        *(f"- {BANDS[ceiling]}: {amount:,.2f}" for ceiling, amount in bands.items()),
        f"- Disputed total: {sum(amount for _, amount in disputed):,.2f}",
        *(f"  - {number}: {amount:,.2f}" for number, amount in disputed),
        "",
        "## Unallocated payments",
        "",
        f"Total: {sum(Decimal(row['amount']) for row in unallocated):,.2f}",
        "",
        *(
            f"- {row['payment_id']} | {row['date_received']} | {row['payer_name']} | "
            f"{Decimal(row['amount']):,.2f} | {row['reference'] or '(blank reference)'}"
            for row in unallocated
        ),
        "",
        "## Five largest balances",
        "",
        "| Customer | Open balance | Credit limit |",
        "| --- | ---: | ---: |",
        *(f"| {row} |" for row in top),
        "",
        "## Credit hold candidates under policy 4.1",
        "",
        *(holds or ["None."]),
        "",
        "## Final-notice stage (45–59 days overdue)",
        "",
        "| Invoice | Customer | Days overdue | Open balance |",
        "| --- | --- | ---: | ---: |",
        *(f"| {row} |" for row in notices),
    ]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_date", type=date.fromisoformat, metavar="YYYY-MM-DD")
    parser.add_argument("--copperleaf", type=Path, default=HERE.parents[2] / "copperleaf",
                        help="path to the bootcamp's copperleaf input folder")
    args = parser.parse_args()
    report = build_report(args.run_date, args.copperleaf)
    (HERE / "october-report.md").write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()
