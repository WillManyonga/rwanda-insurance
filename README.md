# Rwanda insurance data

Rwanda's life and non-life insurance market, from the National Bank of Rwanda (BNR) and insurers' published accounts. Part of a set of country repositories that share one structure with the Kenya data.

**Explorer:** https://claude.ai/artifact/APu2brY3nfRyNGD6Es4EQQ

**Country profile:** [COUNTRY_PROFILE.md](COUNTRY_PROFILE.md) has the main indicators, premium by class and every insurer's premium for the latest two years, in local currency and US dollars. The explorer's Country profile page shows the same for every year, and `data/processed/country_profile.csv` holds the table. Rebuild with `python tools/country_profile.py`.

**Registered companies:** the explorer lists insurers and reinsurers by year on one page, and brokers and other licensed firms on another, one type at a time. `reference/register.csv` holds the names as printed, with the source; `reference/register_counts.csv` holds the numbers the regulator (or insurers' federation) published; `data/processed/register.csv` is the joined table. `reference/register_aliases.csv` holds the names joined by hand (renames and spellings); correct it there if a link is wrong. The `basis` column says where a name comes from: `register` is a printed list for that year, `filings` or `returns` means the insurer reported figures for the year (used when no list is available, so a licensed company that did not report is missing), and `licence_date` means the year was worked out from the licence date on a later list (so companies that have since closed are missing). Individual agents are counted, not named. Rebuild with `python tools/register.py`.

**Filled gaps (asterisk):** for a year with no published list of a type of company, a company is added when it is on both the last list before the gap and the first list after it. These rows have the basis `filled` and carry an asterisk in the explorer. Gaps longer than two years are left empty; the limit is in `reference/register_options.csv`. A firm that joined or left inside the gap is missing, so the filled number is a minimum. An insurer left off a published list is also added if it reported figures for that year and is in the data before and after. Filled rows are never used to work out who joined or left. No year qualifies so far.

## What is here

BNR's financial stability statements give market premium, claims, expenses and profit for private and public insurers, and premium, net earned premium and claims by product, including credit life and term life. Nine insurers' own accounts add company figures; SanlamAllianz Life's accounts split revenue and claims into ordinary, credit and group life.

1,122 values on standard lines, 9 insurers, 2013 to 2026.

| File | What it is |
|---|---|
| `reference/figures.csv` | Every figure taken from the reports, with file, page and table |
| `data/processed/life_consolidated.xlsx` | Everything for Excel |
| `data/processed/life_annual_by_company.csv` | Per insurer, year and line: premium, claims, ratios, share, rank |
| `data/processed/life_market_by_line.csv` | The market per year and line |
| `data/processed/life_standard.csv.gz` | Every value on standard lines, in local currency and US$ |
| `data/raw/` | The source reports, with links and checksums in `manifest.csv` |
| `validation/` | Checks and coverage |

File names keep the `life_` prefix used in the Kenya repository; the `line` column gives the segment (`nl_` = non-life).

## Read this before using the data

- Source for the market: BNR's Monetary Policy and Financial Stability Statements (August 2017, March 2024, March 2025, March 2026, October 2026). Source for insurers: the accounts they publish themselves. BNR does not publish figures by insurer.
- Full-year market figures run from 2021, and products from 2022. BNR prints only half-years to June for 2013 to 2019; those are kept as separate June figures. From 2018 to 2022 they are partial (premium for June 2018 and 2019, and claims rounded to a billion).
- Life and non-life here are private insurers. The two public medical insurers (RSSB Medical and MMI) are their own segment, and BNR's statement for all private insurers together is another.
- The life and non-life totals are the sum of BNR's products. They are 3% to 8% below BNR's total for all private insurers; the reports do not say why, though microinsurance, captive, HMO and mutual insurers may be outside the product tables.
- Risk loss ratio: BNR prints claims and net earned premium for credit life and for term life. Term life is shown as 'Term and group life', because BNR has no separate group life product; which product group schemes are reported under needs confirming.
- Life claims for ordinary and traditional life include all claims BNR counts for those products.
- Insurer market shares are approximate: from 2022 most accounts show IFRS 17 insurance revenue instead of premium, and they are set against BNR's gross written premium. Revenue leaves out savings deposits, so life shares are too low.
- Only 9 of the 16 private insurers are covered. Sonarwa General, MUA Rwanda and the micro, captive, HMO and mutual insurers have no figures here (MUA publishes accounts, but its site could not be reached).
- SanlamAllianz Life: from 2022 the accounts give revenue and claims for ordinary, credit and group life. Credit life claims for 2024 are printed as a release (minus Frw 167m), so its 2024 ratio is negative. For 2020 and 2021 claims are life and death claims after reinsurance; all benefits, with surrenders and reserve movements, are a separate measure.
- SanlamAllianz General (2022 to 2025) and BK General (2021 and 2022) publish premium, claims and expenses by class.
- Radiant's 2024 insurance service expenses are left out: the copy available does not agree with the printed result.
- Underwriting expenses in BNR's table are shown as commission.
- June 2025 and June 2026 are on the IFRS 17 basis; claims there are gross incurred claims.

## Checks

| Check | Pass |
|---|---|
| Classes add up to the insurer's or market's total | 21 of 25 |

Accounts that are scanned were read by text recognition, so each revenue account was recalculated line by line and agrees with its printed result.

## Rebuild

```bash
pip install -r requirements.txt
python tools/build_figures.py   # reads data/raw into reference/figures.csv (needs poppler-utils)
./run_all.sh                    # figures.csv to all outputs
python -m pytest -q tests
```

To add a report: put it in `data/raw/`, add its tables to `tools/build_figures.py`, and run the three commands. Figures are the regulator's; check them against the source page before relying on one.
