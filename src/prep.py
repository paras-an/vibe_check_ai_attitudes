"""Shared data preparation for Part II (carried forward from Part I).

Use it in any notebook with:
    import sys; sys.path.append("../src")
    from prep import load_clean
    df = load_clean("../data/raw/Pew_Research_Center_Global_Attitudes_Spring_2025_Dataset_CSV.csv")
"""
import numpy as np
import pandas as pd

# Pew stores country as a number, so we give each number its name
COUNTRIES = {2: "Canada", 3: "France", 4: "Germany", 5: "Greece", 6: "Hungary", 7: "Italy",
             8: "Netherlands", 9: "Poland", 10: "Spain", 11: "Sweden", 12: "UK", 13: "Australia",
             14: "India", 15: "Indonesia", 16: "Japan", 17: "South Korea", 18: "Israel",
             19: "Turkey", 20: "Kenya", 21: "Nigeria", 22: "South Africa", 23: "Argentina",
             24: "Brazil", 25: "Mexico"}

# Each country has its own education column, named d_educ_<suffix>
EDU_SUFFIX = {"Argentina": "argentina", "Australia": "australia", "Brazil": "brazil",
              "Canada": "canada", "France": "france", "Germany": "germany", "Greece": "greece",
              "Hungary": "hungary", "India": "india", "Indonesia": "indonesia", "Israel": "israel",
              "Italy": "italy", "Japan": "japan", "Kenya": "kenya", "Mexico": "mexico",
              "Netherlands": "netherlands", "Nigeria": "nigeria", "Poland": "poland",
              "South Africa": "safrica", "South Korea": "skorea", "Spain": "spain",
              "Sweden": "sweden", "Turkey": "turkey", "UK": "uk"}

_DK = [98, 99]
# For each country: (codes for post secondary below degree, codes for degree or above,
# codes meaning don't know or refused). Everything else counts as secondary or less.
EDU_RULES = {
    "argentina": ([8], [9, 10, 11], _DK), "australia": ([2], [3], _DK),
    "brazil": ([], [9, 10, 11, 12], _DK), "canada": ([7, 8, 9], [10, 11], _DK),
    "france": ([6, 7, 9], [10, 11, 12, 13], _DK), "germany": ([], [5, 6, 7], [8, 9]),
    "greece": ([7, 8], [9, 10, 11, 12], _DK), "hungary": ([7, 8], [9, 10, 11], _DK),
    "india": ([7, 8], [9, 10, 11], _DK), "indonesia": ([8], [9, 10, 11, 12], _DK),
    "israel": ([9, 11, 12], [13, 14, 15], _DK), "italy": ([5], [6, 7, 8], _DK),
    "japan": ([5, 6], [7, 8, 9], _DK), "kenya": ([9, 10], [11, 12, 13], _DK),
    "mexico": ([], [10, 11, 12], _DK), "netherlands": ([7], [8, 9, 10], _DK),
    "nigeria": ([7, 8], [9, 10, 11], _DK), "poland": ([7], [8, 9, 10], _DK),
    "safrica": ([9, 10, 11, 12, 13, 14], [15, 16, 17, 18, 19, 20], _DK),
    "skorea": ([7], [8, 9, 10], _DK), "spain": ([8], [9, 10, 11, 12], _DK),
    "sweden": ([6, 7], [8, 9, 10], _DK), "turkey": ([], [9, 10, 11], _DK),
    "uk": ([5, 6], [7, 8, 9], _DK)}

# Variable groups used in Part II
Q32 = ["aireg_us", "aireg_china", "aireg_eu", "aireg_country"]       # trust to regulate AI
AI_ATTITUDES = ["ai_heard", "ai_cncexc"] + Q32                        # Q30 to Q32
WIDER_ATTITUDES = ["intthreat_climatechange", "intthreat_econcondition",
                   "intthreat_misinfo", "trust_people", "econ_sit"]   # climate, economy, false info, trust


def load_clean(path):
    """Read the Pew CSV and add the cleaned columns we use in Part II."""
    df = pd.read_csv(path, low_memory=False)
    df["country_name"] = df["country"].map(COUNTRIES)

    # Age: Pew codes 98 and 99 mean don't know or refused, so they become missing.
    # Australia only has four age bands, so we use three groups that fit every country.
    df["age_num"] = pd.to_numeric(df["age"], errors="coerce")
    df.loc[df["age_num"].isin([98, 99]), "age_num"] = np.nan
    df["age_group"] = pd.cut(df["age_num"], [17, 29, 49, 200],
                             labels=["18 to 29", "30 to 49", "50 plus"]).astype(object)
    aus = df["country"] == 13
    band = pd.to_numeric(df.loc[aus, "age_australia"], errors="coerce")
    df.loc[aus, "age_group"] = band.map({1: "18 to 29", 2: "30 to 49", 3: "50 plus", 4: "50 plus"})

    # Gender: Australia stores it in a separate column. Code 3 (other) is too small, so missing.
    g = pd.to_numeric(df["gender"], errors="coerce")
    ga = pd.to_numeric(df["gender_australia"], errors="coerce")
    df["gender_clean"] = np.where(aus, ga, g)
    df.loc[~df["gender_clean"].isin([1, 2]), "gender_clean"] = np.nan

    # Education in three levels (see Part I)
    df["edu3"] = pd.Series([None] * len(df), index=df.index, dtype=object)
    for name, suf in EDU_SUFFIX.items():
        l2, l3, dk = EDU_RULES[suf]
        m = df["country_name"] == name
        code = pd.to_numeric(df.loc[m, "d_educ_" + suf], errors="coerce")
        lvl = pd.Series("Secondary or less", index=code.index, dtype=object)
        lvl[code.isin(l2)] = "Post secondary below degree"
        lvl[code.isin(l3)] = "Degree or above"
        lvl[code.isna() | code.isin(dk)] = np.nan
        df.loc[m, "edu3"] = lvl

    # Make the attitude columns numeric (blank cells are stored as a space in the CSV)
    for c in AI_ATTITUDES + WIDER_ATTITUDES:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    return df