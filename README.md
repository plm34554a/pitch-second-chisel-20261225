# Second Chisel — pitch to an AI Investor

Entry for the make.fun bounty **Pitch Your Company to an AI Investor**
(`u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9`).

The company: **Second Chisel** proofreads gravestone engravings before they
are cut, checking every name, date and verse against the order form.
Customers are independent monument shops cutting 20–60 stones a month, for
whom one wrong date is a $900 recut a family sees first. Price: $18 per
proof within 4 hours, or $149/month unlimited.

`main.py` (pure standard library, no network) writes the whole exchange with
The Investor — pitch, first score and hard question, answer, final score and
last word — to `/output/entry.txt` (at most 1000 characters).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
