"""Rwanda: figures typed from the National Bank of Rwanda's reports (Frw billion / million) and insurers' published accounts (Frw '000).
Run: python tools/build_figures.py

Segments: life and non_life are private insurers; `all` is BNR's statement for all private insurers together (its line is all_classes);
`medical_aid` is the two public medical insurers, RSSB Medical and MMI.
"""
import os

import kitlib as K

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
B = K.Book()
TL = {"life": "total", "non_life": "nl_total", "all": "all_classes", "medical_aid": "medical_aid"}
R = "data/raw/"
num = lambda s: None if s == "." else float(s)

# ---- BNR financial highlights, Frw billion: GWP, net premium, net earned, claims, underwriting expenses, management expenses, underwriting result, investment income, profit after tax
C9 = ["gross_premium", "net_premium", "net_earned_premium", "claims", "commission", "management_expenses", "underwriting_result", "investment_income", "profit_after_tax"]
HI = """
all 2021 bnr_mpfss_2024_03.pdf 64 119.5 90.8 82.2 55.4 4.1 26.3 -3.7 15.1 11.9
all 2022 bnr_mpfss_2025_03.pdf 60 148.2 106.5 97.0 60.4 2.9 33.7 -0.004 17.9 14.8
all 2023 bnr_mpfss_2026_03.pdf 68 177.1 126.1 116.2 67.8 5.1 39.9 3.4 19.8 26.0
all 2024 bnr_mpfss_2026_03.pdf 68 216.1 160.1 147.2 84.1 5.1 50.2 7.8 26.8 30.2
all 2025 bnr_mpfss_2026_03.pdf 68 252.6 191.2 172.3 97.6 7.0 60.4 7.2 30.2 35.6
medical_aid 2021 bnr_mpfss_2024_03.pdf 64 86.4 86.4 86.4 45.8 0 12.3 28.3 21.8 51.6
medical_aid 2022 bnr_mpfss_2025_03.pdf 60 114.1 114.1 114.1 58.1 0 13.4 42.6 30.0 73.1
medical_aid 2023 bnr_mpfss_2026_03.pdf 68 121.5 121.5 121.5 71.2 0 17.8 32.5 43.6 81.5
medical_aid 2024 bnr_mpfss_2026_03.pdf 68 135.2 135.2 135.2 80.4 0 25.3 29.56 61.45 88.49
medical_aid 2025 bnr_mpfss_2026_03.pdf 68 146.5 146.5 146.5 100.9 0 28.0 17.6 64.0 85.8
"""
SECTOR = {2021: (205.9, 101.1), 2022: (262.3, 118.6), 2023: (298.6, 139.0), 2024: (351.3, 164.5), 2025: (399.1, 198.6)}
acc = {}
for l in HI.strip().split("\n"):
    seg, y, f, p, *v = l.split()
    for m, x in zip(C9, v):
        B.add(int(y), int(y), seg, "_market", "", m, TL[seg], m, float(x) * 1e9, R + f, p, "Financial performance highlights of the insurance sector")
        acc[seg, int(y), m] = float(x)
for y, (g, c) in SECTOR.items():
    B.check(f"{y} private + public GWP (Frw bn)", acc["all", y, "gross_premium"] + acc["medical_aid", y, "gross_premium"], g, 0.0006, 0.11)
    B.check(f"{y} private + public claims (Frw bn)", acc["all", y, "claims"] + acc["medical_aid", y, "claims"], c, 0.0011, 0.11)
# half-years to June
JUN = {"all": {"gross_premium": (22.0, 25.4, 27.9, 30.6, 33.8), "net_premium": (18.4, 18.7, 21.5, 23.7, 26.5), "claims": (9.4, 12.0, 13.6, 18.5, 18.4), "management_expenses": (9.0, 10.4, 11.0, 13.2, 12.3), "underwriting_result": (0, -3.7, -3.1, -8.0, -4.2), "investment_income": (5.2, 4.3, 4.0, 4.1, 5.2), "profit_after_tax": (4.3, .1, .3, -4.1, .6), "total_assets": (93.3, 102.9, 116.7, 124.7, 136.4)},
       "medical_aid": {"gross_premium": (17.4, 19.5, 19.6, 22.4, 25.8), "net_premium": (17.4, 19.5, 19.6, 22.4, 25.8), "claims": (6.4, 6.7, 8.4, 11.8, 12.5), "management_expenses": (2.7, 2.8, 2.6, 4.0, 2.9), "underwriting_result": (8.4, 10.0, 8.6, 6.6, 10.5), "investment_income": (3.8, 4.6, 5.8, 7.5, 7.5), "profit_after_tax": (12.2, 14.5, 14.4, 14.1, 17.9), "total_assets": (126.1, 144.4, 178.6, 207.9, 230.1)}}
for i, tot in enumerate((39.4, 44.9, 47.5, 52.9, 59.7)):
    B.check(f"June {2013 + i} private + public GWP (Frw bn)", JUN["all"]["gross_premium"][i] + JUN["medical_aid"]["gross_premium"][i], tot, 0.002, 0.11)
for seg, d in JUN.items():
    for m, v in d.items():
        for i, x in enumerate(v):
            B.add(2017, 2013 + i, seg, "_market", "", m, TL[seg], m, x * 1e9, R + "bnr_mpfss_2017_04.pdf", 77, "Table 38 (half-year to June)", 2)
for y, x in ((2018, 37.7), (2019, 41.0)):
    B.add(2019, y, "all", "_market", "", "gross_premium", "all_classes", "gross_premium", x * 1e9, R + "bnr_ar_2019.md", "insurance", "Chart: private insurance (half-year to June)", 2)
for y, x in ((2018, 18), (2019, 21), (2020, 21), (2021, 25), (2022, 30)):
    B.add(2022, y, "all", "_market", "", "claims", "all_classes", "claims", x * 1e9, R + "bnr_ar_2022.md", "chart 23", "Chart 23: claims, rounded to a billion (half-year to June)", 2)
for seg, d in {"all": {"gross_premium": (122.0, 146.6), "net_premium": (102.01, 111.16), "gross_claims": (55.3, 55.2), "insurance_service_result": (12.6, 17.3), "underwriting_result": (6.1, 8.3), "investment_income": (11.6, 17.2), "profit_after_tax": (17.7, 21.5)},
               "medical_aid": {"gross_premium": (72.3, 76.8), "net_premium": (72.3, 76.8), "gross_claims": (46.8, 54.6), "insurance_service_result": (11.1, 14.4), "underwriting_result": (12.6, 5.1), "investment_income": (30.7, 33.5), "profit_after_tax": (44.4, 38.6)}}.items():
    for m, v in d.items():
        for y, x in zip((2025, 2026), v):
            B.add(2026, y, seg, "_market", "", m, TL[seg], m, x * 1e9, R + "bnr_mpfss_2026_10.pdf", 71, "Table 20 (half-year to June, IFRS 17)", 2)

# ---- products, private insurers, Frw million: GWP, net earned premium, claims
P = """
2022 bnr_mpfss_2024_03.pdf 60|Motor nl_motor 42036 37471 24977|Property nl_property 15099 4816 822|Liability nl_liability 3401 1104 913|Transportation nl_marine_aviation 1381 657 326|Accident_and_health nl_accident 2732 1652 388|Engineering nl_engineering 9034 1530 359|Guarantee nl_bonds 4631 1535 110|Medical nl_health 29701 21939 14923|Miscellaneous nl_other 6323 1998 526
2023 bnr_mpfss_2025_03.pdf 59|Motor nl_motor 53608 44687 28062|Property nl_property 19899 6036 1055|Liability nl_liability 4425 1649 540|Transportation nl_marine_aviation 1549 659 73|Accident_and_health nl_accident 3627 1836 404|Engineering nl_engineering 11611 2294 508|Guarantee nl_bonds 5698 1903 347|Medical nl_health 32847 26363 16593|Miscellaneous nl_other 6366 2418 624
2024 bnr_mpfss_2026_03.pdf 69|Motor nl_motor 67638 60495 32226|Property nl_property 21261 7432 1084|Liability nl_liability 4795 1881 159|Transportation nl_marine_aviation 1582 690 162|Accident_and_health nl_accident 3097 2067 330|Engineering nl_engineering 16369 1971 872|Guarantee nl_bonds 3524 2251 3140|Medical nl_health 36395 29455 21339|Miscellaneous nl_other 11213 2865 1070
2025 bnr_mpfss_2026_03.pdf 69|Motor nl_motor 79845 71026 37161|Property nl_property 25859 9025 1434|Liability nl_liability 5783 2367 536|Transportation nl_marine_aviation 2008 919 296|Accident_and_health nl_accident 3088 2200 438|Engineering nl_engineering 11478 2829 496|Guarantee nl_bonds 4549 2269 904|Medical nl_health 43078 34146 26160|Miscellaneous nl_other 12393 3708 1504
2022 bnr_mpfss_2024_03.pdf 61|Ordinary_life individual_life 12019 10903 7810|Traditional_life individual_life 2623 2169 2899|Term_life group_life 6368 3642 1521|Credit_life credit_life 7036 3532 3171|Funeral_and_others funeral 1669 1540 1047
2023 bnr_mpfss_2025_03.pdf 59|Ordinary_life individual_life 12050 10855 7216|Traditional_life individual_life 2834 2040 2326|Term_life group_life 4018 2499 2709|Credit_life credit_life 9086 6236 3944|Funeral_and_others funeral 868 790 518
2024 bnr_mpfss_2026_03.pdf 70|Ordinary_life individual_life 14142 13121 8738|Traditional_life individual_life 3420 3194 444|Term_life group_life 6145 3900 5124|Credit_life credit_life 12218 7715 4864|Funeral_and_others funeral 4451 4271 2672
2025 bnr_mpfss_2026_03.pdf 70|Ordinary_life individual_life 15495 14146 14194|Traditional_life individual_life 3937 3591 2789|Term_life group_life 5729 3409 2040|Credit_life credit_life 15185 9713 3774|Funeral_and_others funeral 5157 4222 2654
"""
RATIO = {("2025", "nl_motor"): 52, ("2025", "nl_health"): 77, ("2025", "credit_life"): 39, ("2025", "group_life"): 60, ("2024", "credit_life"): 63.1, ("2024", "group_life"): 131.4, ("2024", "nl_motor"): 53.3, ("2024", "nl_bonds"): 139.5, ("2024", "nl_engineering"): 44.2,
         ("2023", "group_life"): 108, ("2023", "credit_life"): 63, ("2023", "nl_motor"): 63, ("2022", "group_life"): 42, ("2022", "credit_life"): 90, ("2022", "nl_motor"): 67, ("2022", "nl_health"): 68, ("2022", "nl_liability"): 83, ("2025", "nl_bonds"): 40, ("2025", "funeral"): 63}
M3 = ["gross_premium", "net_earned_premium", "claims"]
prod = {}
for l in P.strip().split("\n"):
    head, *items = l.split("|")
    y, f, p = head.split()
    seg = "life" if len(items) == 5 else "non_life"
    tot = [0, 0, 0]
    for it in items:
        n, line, *v = it.split()
        v = [float(x) for x in v]
        if (y, line) in RATIO:
            B.check(f"{y} {n} claims ratio, %", v[2] / v[1] * 100, RATIO[y, line], 0.012, 0.6)
        for i, m in enumerate(M3):
            B.add(int(y), int(y), seg, "_market", "", n.replace("_", " "), line, m, v[i] * 1e6, R + f, p, "Product performance table")
            tot[i] += v[i]
    for i, m in enumerate(M3):
        B.add(int(y), int(y), seg, "_market", "", "sum of products", TL[seg], m, tot[i] * 1e6, R + f, p, "Product performance table (derived: sum of products)")
        prod[seg, int(y), m] = tot[i]
for y in (2022, 2023, 2024, 2025):
    for m in M3:
        a, b = prod["life", y, m] + prod["non_life", y, m], acc["all", y, m] * 1000
        B.check(f"{y} products against all private insurers, {m} (Frw m)", a, b, 0.08)
PJ = "Motor nl_motor 40.9 23.5 5.0|Medical nl_health 28.2 19.7 -0.3|Fire nl_property 14.5 2.6 4.0|Engineering nl_engineering 6.7 1.2 1.9|Microinsurance nl_other 6.2 2.2 1.4|Liability nl_liability 2.7 0.4 0.8|Agriculture nl_agriculture 1.6 0.7 0.0|Bond nl_bonds 1.5 -1.6 -0.6|Personal_accident nl_accident 1.2 0.1 0.6|Marine nl_marine_aviation 1.1 0.2 0.3|Theft nl_other 0.9 0.1 0.1|Aviation nl_marine_aviation 0.1 0.0 0.0"
t = [0, 0, 0]
for it in PJ.split("|"):
    n, line, *v = it.split()
    for i, m in enumerate(("insurance_revenue", "gross_claims", "insurance_service_result")):
        B.add(2026, 2026, "non_life", "_market", "", n.replace("_", " "), line, m, float(v[i]) * 1e9, R + "bnr_mpfss_2026_10.pdf", 72, "Table 21 (half-year to June, IFRS 17)", 2)
        t[i] += float(v[i])
B.check("June 2026 claims, products against all private insurers (Frw bn)", t[1] + 4.8, 55.2, 0.03)
for seg, v in (("non_life", t), ("life", (16.0, 4.8, 3.3))):
    for m, x in zip(("insurance_revenue", "gross_claims", "insurance_service_result"), v):
        B.add(2026, 2026, seg, "_market", "", "life insurance" if seg == "life" else "sum of products", TL[seg], m, x * 1e9, R + "bnr_mpfss_2026_10.pdf", 72, "Table 21 (half-year to June, IFRS 17)" + ("" if seg == "life" else ", derived"), 2)

# ---- insurers' accounts, Frw '000
I7 = ["insurance_revenue", "insurance_service_expenses", "insurance_service_result", "investment_income", "profit_before_tax", "profit_after_tax", "total_assets"]
IN = """
life sanlamallianz 2022 insurer_sanlam_life_2023.md 8533144 6672830 1577222 4609818 2817633 2534705 56855846
life sanlamallianz 2023 insurer_sanlam_life_2023.md 12910136 6562085 5754215 7026252 10323080 8596538 62238707
life sanlamallianz 2024 insurer_sanlam_life_2025.md 11402586 8774015 2915009 5993843 7450380 5549952 64087240
life sanlamallianz 2025 insurer_sanlam_life_2025.md 14884111 13950557 559024 6984589 4083578 3298789 67103833
life sonarwa 2024 insurer_sonarwa_life_2025.md 5965402 2443835 2559600 2006475 1638593 1468440 29553337
life sonarwa 2025 insurer_sonarwa_life_2025.md 7330169 6380451 826472 2284513 805537 545676 32890692
life prime 2024 insurer_short_statements.md 4817433 2560329 1615748 1016138 1241919 1045560 14993276
life prime 2025 insurer_short_statements.md 4937484 3822649 920198 1346283 474272 443499 19499632
non_life sanlamallianz 2022 insurer_sanlam_gi_2023.md 18920525 13638675 2835409 -1775765 -3571193 -2582430 38553225
non_life sanlamallianz 2023 insurer_sanlam_gi_2023.md 24199807 14714216 5783401 1698588 2526770 797549 41421167
non_life sanlamallianz 2024 insurer_sanlam_gi_2025.md 27553670 18570857 4433435 1827888 851641 373258 41911225
non_life sanlamallianz 2025 insurer_sanlam_gi_2025.md 27064120 19853406 6871344 844581 1209851 814355 46432459
non_life prime 2024 insurer_prime_general_2025.md 22326670 15332175 3638547 2757727 6246786 4423866 38187429
non_life prime 2025 insurer_prime_general_2025.md 24231630 17958009 3713938 3112013 7028218 4919435 43942506
non_life radiant 2024 insurer_short_statements.md 21983105 . 2925052 2669841 2450378 1708006 35089699
non_life radiant 2025 insurer_short_statements.md 25384096 19506840 4333118 4843116 3573737 2152504 41756597
non_life oldmutual 2023 insurer_omir_2024.md 19873782 16140962 584352 2216187 1997514 1329179 30658101
non_life oldmutual 2024 insurer_omir_2025.pdf 22691857 18483675 1060489 2127013 2204440 1512495 31926900
non_life oldmutual 2025 insurer_omir_2025.pdf 24382792 23129483 -1888345 2622616 787942 490673 38001393
non_life bk 2022 insurer_bk_2023.md 11554568 8213198 2568382 1575473 4103775 2897794 23508364
non_life bk 2023 insurer_bk_2023.md 12770247 9163399 2662844 1942329 4568853 3161064 29705720
non_life bk 2024 insurer_bk_2025.md 15351291 7489980 6442648 2075954 6012513 4344348 27197792
non_life bk 2025 insurer_bk_2025.md 17928694 9931212 7177794 2420743 6574069 4703052 31997692
non_life mayfair 2024 insurer_mayfair_2025.pdf 7121383 3585119 2375859 757174 879902 642150 15887138
non_life mayfair 2025 insurer_mayfair_2025.pdf 9438931 2250983 2501560 746280 770832 586360 14937581
"""
REINS = {("life", "sanlamallianz", 2022): -283092, ("life", "sanlamallianz", 2023): -593835, ("life", "sanlamallianz", 2024): 286438, ("life", "sanlamallianz", 2025): -374530, ("life", "sonarwa", 2024): -961967, ("life", "sonarwa", 2025): -123246, ("life", "prime", 2024): -641356, ("life", "prime", 2025): -194637,
         ("non_life", "sanlamallianz", 2022): -2446441, ("non_life", "sanlamallianz", 2023): -3702190, ("non_life", "sanlamallianz", 2024): -4549378, ("non_life", "sanlamallianz", 2025): -339370, ("non_life", "prime", 2024): -3355948, ("non_life", "prime", 2025): -2559683, ("non_life", "radiant", 2024): -6158, ("non_life", "radiant", 2025): -1544138,
         ("non_life", "oldmutual", 2023): -3148468, ("non_life", "oldmutual", 2024): -3147693, ("non_life", "oldmutual", 2025): -3141654, ("non_life", "bk", 2022): -772988, ("non_life", "bk", 2023): -944004, ("non_life", "bk", 2024): -1418663, ("non_life", "bk", 2025): -819688, ("non_life", "mayfair", 2024): -1160405, ("non_life", "mayfair", 2025): -4686388}
cid = lambda seg, c: f"{c}_{'life' if seg == 'life' else 'general'}_rw"
for l in IN.strip().split("\n"):
    seg, c, y, f, *v = l.split()
    v = [num(x) for x in v]  # Radiant 2024: the copied service expenses do not fit the printed result, so they are left out
    if v[1] is not None:
        B.check(f"{c} {seg} {y} insurance service result (Frw '000)", v[0] - v[1] + REINS[seg, c, int(y)], v[2], 0.0005, 2)
    for m, x in zip(I7, v):
        if x is not None:
            B.add(int(y), int(y), seg, cid(seg, c), c, m.replace("_", " "), TL[seg], m, x * 1e3, R + f, "statements", "Statement of profit or loss / financial position")
B.add(2025, 2025, "non_life", "mayfair_general_rw", "mayfair", "gross written premium", "nl_total", "gross_premium", 9.016e9, R + "insurer_mayfair_2025.pdf", "directors' report", "Text")

# SanlamAllianz Life: classes
S = "sanlamallianz_life_rw"
for y, f, rev, cl in ((2022, "insurer_sanlam_life_2023.md", (4776769, 2949366, 807009), (1263331, 454366, 1147245)), (2023, "insurer_sanlam_life_2023.md", (7319699, 4512475, 1077962), (670645, 321198, 1225307)),
                      (2024, "insurer_sanlam_life_2025.md", (6619758, 3495602, 1287226), (2124930, -166884, 1484354)), (2025, "insurer_sanlam_life_2025.md", (6985709, 6016380, 1882021), (4021623, 2204759, 1916628))):
    tr, tc = {2022: (8533144, 2864942), 2023: (12910136, 2217151), 2024: (11402586, 3442400), 2025: (14884111, 8143010)}[y]
    B.check(f"SanlamAllianz Life {y} classes, revenue (Frw '000)", sum(rev), tr, 0.0001, 2)
    B.check(f"SanlamAllianz Life {y} classes, claims (Frw '000)", sum(cl), tc, 0.0001, 2)
    for n, line, a, b in zip(("Ordinary life", "Credit life", "Group life"), ("individual_life", "credit_life", "group_life"), rev, cl):
        B.add(y, y, "life", S, "sanlamallianz", n, line, "insurance_revenue", a * 1e3, R + f, "note 3", "Insurance revenue by class")
        B.add(y, y, "life", S, "sanlamallianz", n, line, "gross_claims", b * 1e3, R + f, "note 3", "Insurance service expenses by class: claims")
    B.add(y, y, "life", S, "sanlamallianz", "claims", "total", "gross_claims", tc * 1e3, R + f, "note 3", "Insurance service expenses by class: claims")
OLD = {2021: dict(gross_premium=15210596, ceded_premium=898995, net_premium=14311601, net_earned_premium=13008194, investment_income=3851924, benefits=11790778, claims=2609786, commission=1222533, management_expenses=1195667 + 1346062 + 80894, profit_before_tax=1945647, profit_after_tax=1285943, total_assets=48626533),
       2020: dict(gross_premium=13667786, ceded_premium=579426, net_premium=13088360, net_earned_premium=11918334, investment_income=3500346, benefits=10154509, claims=1900624, commission=1347736, management_expenses=1137792 + 1622345 + 84122, profit_before_tax=1081275, profit_after_tax=393935, total_assets=41640334)}
CL = {2021: (595933, 3795002, 5197710, 3038001, 773, 895418, 911721, 775178), 2020: (671303, 3540482, 4927336, 2281603, 566, 854315, 697680, 694501)}
for y, d in OLD.items():
    B.check(f"SanlamAllianz Life {y} net premium (Frw '000)", d["gross_premium"] - d["ceded_premium"], d["net_premium"], 0.0001, 2)
    B.check(f"SanlamAllianz Life {y} premium by product (Frw '000)", sum(CL[y]), d["gross_premium"], 0.0001, 2)
    for m, x in d.items():
        B.add(2021, y, "life", S, "sanlamallianz", m.replace("_", " "), "total", m, x * 1e3, R + "insurer_sanlam_life_2021.md", "statements", "Statement of profit or loss / financial position")
    for n, line, x in zip(("Retirement", "Pension", "Education plan", "Credit protection", "Sponsored account", "Safe family", "Group life", "Funeral plan"), ("individual_life", "pensions", "individual_life", "credit_life", "individual_life", "individual_life", "group_life", "funeral"), CL[y]):
        B.add(2021, y, "life", S, "sanlamallianz", n, line, "gross_premium", x * 1e3, R + "insurer_sanlam_life_2021.md", "note 5", "Gross written premium by product")

# SanlamAllianz General: revenue accounts by class. GWP, fees, change in UPR, ceded, commission earned, claims incurred, commission paid, management expenses, result
A = ["nl_motor", "nl_property", "nl_liability", "nl_marine_aviation", "nl_accident", "nl_health", "nl_engineering", "nl_bonds", "nl_total"]
GI = {2025: """11015269 0 619038 1071070 9014 5481368 1164581 2650523 37702
2423998 0 148765 1057855 296432 104689 176331 510550 722241
1361834 0 17622 859360 116626 42211 90802 285073 183393
42070 0 -4166 20853 2065 92407 3622 4636 -73217
306826 0 15550 2049 512 -236 33971 60845 195161
11750831 0 467991 1170340 184415 7654264 670072 2747908 -775328
739401 0 -8321 412946 120212 49337 64181 152810 188661
320664 0 3243 128497 50715 802978 24173 63706 -651218
27960894 0 1259721 4722970 779992 14227017 2227732 6476051 -172606""", 2024: """9237652 148058 374932 1052813 3216 4651501 1008920 2314855 -14095
2539737 45365 186425 1528442 419414 173779 147042 545751 423077
1450499 3070 51307 1103399 133021 92417 81751 306955 -49239
42463 425 -13099 14412 0 20440 10877 9056 1202
286209 11546 -7685 6107 1527 37941 31332 62836 168751
11525311 55963 -11950 1151849 403476 7673180 659021 2209038 303612
2351372 1915 12022 2051976 284465 -11975 54204 496962 34563
-281705 25340 -21734 -442478 -32278 2786125 28997 -54233 -2585320
27151538 291682 570218 6466520 1212841 15423408 2022144 5891220 -1717449""", 2023: """7497522 134097 841361 1594830 4531 4206620 692757 2507301 -2206719
2169222 44050 119566 1356553 381730 81068 120988 611885 304942
1187875 2115 -1439 875462 99183 21291 69486 328987 -4614
25738 100 -7406 16019 160 0 7438 7143 2804
324832 11779 11179 15742 56442 40493 31725 93060 200854
9582452 59033 -1625744 956220 189013 6729485 631716 1527962 1610859
2236956 1765 25719 1972727 170627 56525 57186 618920 -321729
963438 27975 18264 769012 122729 74082 24141 274091 -45448
23988035 280914 -618500 7556565 1024415 11209564 1635437 5969349 -459051""", 2022: """5509738 124595 237398 1340588 2256 4496708 542653 2956321 -3937080
1777179 35640 73911 1143071 374985 84780 122313 846842 -83113
899445 2230 -12866 691395 79355 35956 74664 421209 -229329
109042 150 23963 55737 11351 14 4246 51008 -14425
282753 10111 -30762 18015 4504 33589 30726 136809 108991
9078423 83860 615623 906858 240960 5181240 522065 1559771 617687
2276552 1695 2029 2075625 212912 -1241 40972 1064262 -690489
299402 23850 15246 150031 39162 -436247 18250 151004 464130
20232534 282131 924542 6381320 965485 9394799 1355889 7187227 -3763627"""}
for y, t in GI.items():
    f = R + ("insurer_sanlam_gi_2025.md" if y > 2023 else "insurer_sanlam_gi_2023.md")
    rows = [[float(x) for x in l.split()] for l in t.split("\n")]
    for line, (g, fee, upr, ced, ce, cl, cp, me, res) in zip(A, rows):
        B.check(f"SanlamAllianz General {y} {line} underwriting result (Frw '000)", g + fee - upr - ced + ce - cl - cp - me, res, 0.0005, 5)
        for m, x in dict(gross_premium=g, ceded_premium=ced, net_premium=g - ced, net_earned_premium=g + fee - upr - ced, claims=cl, commission=cp, management_expenses=me, underwriting_result=res).items():
            B.add(y, y, "non_life", "sanlamallianz_general_rw", "sanlamallianz", line, line, m, x * 1e3, f, "appendix IV", "Detailed revenue account" + (" (derived)" if m in ("net_premium", "net_earned_premium") else ""))
    for i, m in enumerate(("gross premium", "fees", "UPR", "ceded premium", "commission earned", "claims incurred", "commission", "management expenses")):
        B.check(f"SanlamAllianz General {y} classes, {m} (Frw '000)", sum(r[i] for r in rows[:-1]), rows[-1][i], 0.0005, 5)

# BK General: revenue accounts by class. GWP, ceded, net earned, commission paid, net claims, management expenses, result
BL = {2021: (["nl_motor", "nl_property", "nl_bonds", "nl_engineering", "nl_liability", "nl_other", "nl_accident", "nl_marine_aviation", "nl_total"], """9068527 906122 7541337 603056 2969394 1883807 2085080
1158417 495810 538638 125949 255985 152111 168363
350816 290890 83409 5384 16589 98886 109451
796100 503965 223160 58415 60361 121051 133984
132384 60979 57087 11492 41540 10574 11704
517385 346613 159209 43869 14427 69829 77290
60670 44161 12947 2941 -1962 17503 19373
50116 46444 5809 2127 3109 8150 9021
12134415 2694984 8621596 853233 3359442 2361911 2614267"""), 2022: (["nl_motor", "nl_property", "nl_bonds", "nl_engineering", "nl_liability", "nl_other", "nl_accident", "nl_marine_aviation", "nl_agriculture", "nl_aviation", "nl_total"], """6412084 822858 6709256 378774 3086733 1800368 1443381
1448198 621160 715082 197478 70374 384597 308337
480152 373273 49938 9984 -16393 130035 104251
815298 523534 276968 32485 33144 255391 204750
271013 137986 92875 15896 -1648 79448 63695
16806 16350 444 0 -364 3908 3133
58222 4078 39373 2365 15065 12903 10345
169757 132544 34175 18187 10572 24861 19931
1241731 969387 234348 152470 50110 164736 132071
143862 143701 161 0 52 4267 3421
11057122 3744871 8152620 807638 3247645 2860513 2293315""")}
CE = {2021: (0, 163769, 146901, 150651, 18223, 46206, 24907, 16598, 567256), 2022: (0, 245704, 177938, 248802, 64515, 6234, 1305, 39376, 265039, 7578, 1056491)}
for y, (lines, t) in BL.items():
    rows = [[float(x) for x in l.split()] for l in t.split("\n")]
    for line, r, ce in zip(lines, rows, CE[y]):
        B.check(f"BK General {y} {line} underwriting result (Frw '000)", r[2] + ce - r[3] - r[4] - r[5], r[6], 0.0005, 5)
        for m, x in zip(("gross_premium", "ceded_premium", "net_earned_premium", "commission", "claims", "management_expenses", "underwriting_result"), r):
            B.add(y, y, "non_life", "bk_general_rw", "bk", line, line, m, x * 1e3, R + "insurer_short_statements.md", y, "Revenue account by class")
        B.add(y, y, "non_life", "bk_general_rw", "bk", line, line, "net_premium", (r[0] - r[1]) * 1e3, R + "insurer_short_statements.md", y, "Revenue account by class (derived)")
    for i in range(7):
        B.check(f"BK General {y} classes, column {i + 1} (Frw '000)", sum(r[i] for r in rows[:-1]), rows[-1][i], 0.0005, 5)
for m, x in dict(gross_premium=9153316, ceded_premium=1647235, net_premium=9153316 - 1647235, net_earned_premium=6783752, commission=512051, claims=2982621, management_expenses=1850173, underwriting_result=1544614, investment_income=912163, profit_before_tax=2532793, profit_after_tax=1735380, total_assets=15429120).items():
    B.add(2021, 2020, "non_life", "bk_general_rw", "bk", m, "nl_total", m, x * 1e3, R + "insurer_short_statements.md", 2021, "Statement of comprehensive income")
for m, x in dict(investment_income=1244482, profit_before_tax=3940692, profit_after_tax=2740456, total_assets=21673262).items():
    B.add(2021, 2021, "non_life", "bk_general_rw", "bk", m, "nl_total", m, x * 1e3, R + "insurer_short_statements.md", 2021, "Statement of comprehensive income")
B.save(os.path.join(ROOT, "reference", "figures.csv"))
