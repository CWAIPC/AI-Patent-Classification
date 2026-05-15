"""
build_dataset.py
Builds the CW2026 AI Patent Classification dataset (2007–2026).

Output: data/ai_patents_2007_2026.csv  (and .dta)

Sources
-------
Old-year AI inference (2007–2023)
  INFERENCE_10_1_2024/apps_subcat_directly/apps_subcat_directly_{year}.csv
    → resp_num_directly, lang1, lear1, enga1, crea4
  INFERENCE_10_1_2024/apps_subcat_directly_addl/apps_subcat_directly_addl_{year}.csv
    → perc2, deci1
  New_inferences_moto_1_14_2025/apps_subcat_directly_addl_moto12_1_14_25_{year}.csv
    → moto12
  [Special: 2022 uses apps_subcat_directly_2022_newver_0725.csv for main]

New-year AI inference (2024–2026)
  INFERENCE_5_2026/apps_subcat_directly/apps_subcat_directly_{year}.csv
    → resp_num_directly + all 7 categories already combined

Application metadata
  Old (2007–2023): USPTO parsed data 2023/application/yearly output/abstract/{year}_full.dta
    → pub_number, pub_date, filing_number, filing_date, filing_year
  New (2024–2026): INFERENCE_5_2026/apps_subcat_directly/apps_2024_2026_master.csv
    → pub_number, pub_date, app_number, app_date, granted, patent_id, grant_date, number

Grant data for old-year applications
  USPTO parsed data 2023/grant/yearly output/abstract/{year}_full.dta (2007–2024)
    → pub_number (grant id), pub_date (grant date), filing_number (link key)

Merge keys
  Old: inference number (int) == int(metadata pub_number)
  New: inference number (int) == master number (int)
  Grants to apps: grant filing_number == app filing_number (string match)

Output columns
  app_number    - USPTO application serial number (filing_number for 2007-2023;
                  app_number field for 2024-2026)
  filing_date   - Application filing date (YYYY-MM-DD)
  pub_number    - Pre-grant publication number
  pub_date      - Pre-grant publication date (YYYY-MM-DD)
  patent_id     - Grant publication number (empty if not granted as of March 2026)
  grant_date    - Grant date (YYYY-MM-DD; empty if not granted)
  is_ai         - 1 if directly AI-related, 0 otherwise
  perc2         - Perception AI (1/0; -1 if not AI-identified)
  moto12        - Motor control AI (1/0; -1 if not AI-identified)
  lang1         - Language AI (1/0; -1 if not AI-identified)
  deci1         - Decision-making AI (1/0; -1 if not AI-identified)
  lear1         - Learning AI (1/0; -1 if not AI-identified)
  enga1         - Engagement AI (1/0; -1 if not AI-identified)
  crea4         - Creativity AI (1/0; -1 if not AI-identified)
"""

import os
import pandas as pd
import numpy as np

# ── Paths ────────────────────────────────────────────────────────────────────
GDRIVE = "F:/Google Drive/.shortcut-targets-by-id/1jf0f8FqFf75Jh0Z63bumNhlmDkc7htmO/Labor_Saving_Innovation"
INFER_OLD    = f"{GDRIVE}/INFERENCE_10_1_2024"
INFER_NEW    = f"{GDRIVE}/INFERENCE_5_2026"
MOTO12_DIR   = f"{GDRIVE}/New_inferences_moto_1_14_2025"
APP_META_DIR = f"{GDRIVE}/USPTO parsed data 2023/application/yearly output/abstract"
GRT_META_DIR = f"{GDRIVE}/USPTO parsed data 2023/grant/yearly output/abstract"
MASTER_NEW   = f"{INFER_NEW}/apps_subcat_directly/apps_2024_2026_master.csv"
OUTPUT_DIR   = "C:/Users/phbs/CW2026-AI-Patent-Classification/data"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ── Helpers ──────────────────────────────────────────────────────────────────
def fmt_date(s):
    """Convert YYYYMMDD (string or float) to YYYY-MM-DD string. Returns '' if missing."""
    if pd.isna(s) or str(s).strip() in ('', 'nan', '.'):
        return ''
    s = str(s).split('.')[0].strip()   # drop decimal part if stored as float
    if len(s) == 8 and s.isdigit():
        return f"{s[:4]}-{s[4:6]}-{s[6:8]}"
    return s   # already formatted or unrecognised — pass through

def safe_int(x):
    """Convert to nullable int, return NaN on failure."""
    try:
        return int(float(str(x).split('.')[0]))
    except Exception:
        return np.nan


# ═══════════════════════════════════════════════════════════════════════════
# PART 1 — Old years (2007–2023)
# ═══════════════════════════════════════════════════════════════════════════

CATS_7 = ['perc2', 'moto12', 'lang1', 'deci1', 'lear1', 'enga1', 'crea4']

def load_old_inference(year):
    """
    Merge three inference files for one old year into a single DataFrame
    with columns: number, resp_num_directly, perc2, moto12, lang1,
                  deci1, lear1, enga1, crea4
    """
    # ── 1. Main subcat file ──────────────────────────────────────────────
    if year == 2022:
        main_path = f"{INFER_OLD}/apps_subcat_directly/apps_subcat_directly_2022_newver_0725.csv"
    else:
        main_path = f"{INFER_OLD}/apps_subcat_directly/apps_subcat_directly_{year}.csv"

    df = pd.read_csv(main_path, low_memory=False)

    # Normalise: keep only relevant columns present
    keep = {'number', 'resp_num_directly'}
    for cat in ['lang1', 'lear1', 'enga1', 'crea4']:
        col = f'{cat}_num_directly'
        if col in df.columns:
            keep.add(col)
    df = df[[c for c in df.columns if c in keep]].copy()

    # Rename to short names
    df.rename(columns={f'{c}_num_directly': c
                       for c in ['lang1', 'lear1', 'enga1', 'crea4']}, inplace=True)

    # ── 2. Addl file: perc2 and deci1 ────────────────────────────────────
    addl_path = f"{INFER_OLD}/apps_subcat_directly_addl/apps_subcat_directly_addl_{year}.csv"
    df_addl = pd.read_csv(addl_path, usecols=['number',
                                               'perc2_num_directly',
                                               'deci1_num_directly'],
                          low_memory=False)
    df_addl.rename(columns={'perc2_num_directly': 'perc2',
                             'deci1_num_directly': 'deci1'}, inplace=True)
    df = df.merge(df_addl, on='number', how='left')

    # ── 3. Moto12 file ────────────────────────────────────────────────────
    moto_path = f"{MOTO12_DIR}/apps_subcat_directly_addl_moto12_1_14_25_{year}.csv"
    df_moto = pd.read_csv(moto_path, usecols=['number', 'moto12_num_directly'],
                          low_memory=False)
    df_moto.rename(columns={'moto12_num_directly': 'moto12'}, inplace=True)
    df = df.merge(df_moto, on='number', how='left')

    # Ensure all 7 type columns exist (fill missing with NaN for now)
    for cat in CATS_7:
        if cat not in df.columns:
            df[cat] = np.nan

    df['year'] = year
    # Ensure number is always int64 (some CSVs read it as string)
    df['number'] = pd.to_numeric(df['number'], errors='coerce').astype('Int64')
    df = df.dropna(subset=['number'])
    df['number'] = df['number'].astype(np.int64)
    return df


def load_old_metadata(year):
    """
    Load application metadata for one old year.
    Returns: number (int), pub_number (str), pub_date (str YYYYMMDD),
             filing_number (str), filing_date (str YYYYMMDD)
    """
    path = f"{APP_META_DIR}/{year}_full.dta"
    df = pd.read_stata(path, columns=['pub_number', 'pub_date',
                                      'filing_number', 'filing_date'],
                       convert_categoricals=False)
    df['pub_number'] = df['pub_number'].astype(str).str.strip()
    df['number'] = df['pub_number'].apply(safe_int)
    df = df.dropna(subset=['number'])
    df['number'] = df['number'].astype(np.int64)
    return df


def build_old_grants_lookup():
    """
    Scan all grant yearly files (2007–2024) and build a lookup:
      filing_number (str) → (patent_id, grant_date YYYYMMDD str)
    Keep earliest grant per application.
    """
    dfs = []
    for yr in range(2007, 2025):
        path = f"{GRT_META_DIR}/{yr}_full.dta"
        if not os.path.exists(path):
            continue
        try:
            g = pd.read_stata(path, columns=['pub_number', 'pub_date', 'filing_number'],
                              convert_categoricals=False)
            g.rename(columns={'pub_number': 'patent_id',
                               'pub_date':   'grant_date_raw'}, inplace=True)
            dfs.append(g)
        except Exception as e:
            print(f"  Warning: could not load grant {yr}: {e}")
    if not dfs:
        return pd.DataFrame(columns=['filing_number', 'patent_id', 'grant_date_raw'])
    grants = pd.concat(dfs, ignore_index=True)
    grants['filing_number'] = grants['filing_number'].astype(str).str.strip()
    grants['patent_id']     = grants['patent_id'].astype(str).str.strip()
    grants['grant_date_raw'] = grants['grant_date_raw'].astype(str).str.split('.').str[0]
    # Keep earliest grant per application
    grants = (grants
              .sort_values('grant_date_raw')
              .drop_duplicates(subset='filing_number', keep='first'))
    return grants.set_index('filing_number')[['patent_id', 'grant_date_raw']]


print("Building old-year grants lookup (2007–2024 grant files)…")
grants_lookup = build_old_grants_lookup()
print(f"  Grant records loaded: {len(grants_lookup):,}")


def process_old_year(year, grants_lookup):
    print(f"  Processing {year}…", end=' ', flush=True)

    # AI inference
    df = load_old_inference(year)

    # Metadata
    meta = load_old_metadata(year)
    df = df.merge(meta, on='number', how='left')

    # Grant info via filing_number
    df['filing_number'] = df['filing_number'].astype(str).str.strip()
    df = df.join(grants_lookup, on='filing_number', how='left')

    # Build output columns
    df['is_ai']      = df['resp_num_directly'].fillna(0).astype(int)
    df['app_number'] = df['filing_number']
    df['filing_date_fmt'] = df['filing_date'].apply(fmt_date)
    df['pub_date_fmt']    = df['pub_date'].apply(fmt_date)
    df['grant_date_fmt']  = df['grant_date_raw'].apply(fmt_date)
    df['patent_id']       = df['patent_id'].fillna('')

    # Type columns: fill NaN with -1 for applications that weren't queried for types
    # (non-directly-AI; they have -1 in source data but may appear as NaN after merge)
    for cat in CATS_7:
        df[cat] = pd.to_numeric(df[cat], errors='coerce').fillna(-1).astype(int)

    print(f"rows={len(df):,}, AI={df['is_ai'].sum():,}")
    return df


print("\n── Old years (2007–2023) ──────────────────────────────────────────")
old_dfs = []
for yr in range(2007, 2024):
    old_dfs.append(process_old_year(yr, grants_lookup))
df_old = pd.concat(old_dfs, ignore_index=True)


# ═══════════════════════════════════════════════════════════════════════════
# PART 2 — New years (2024–2026)
# ═══════════════════════════════════════════════════════════════════════════

print("\n── New years (2024–2026) ──────────────────────────────────────────")

def load_new_inference(year):
    path = f"{INFER_NEW}/apps_subcat_directly/apps_subcat_directly_{year}.csv"
    df = pd.read_csv(path, low_memory=False)
    # Expected cols: number, resp_num_any, resp_text_any,
    #   perc2_num_directly, moto12_num_directly, lang1_num_directly,
    #   deci1_num_directly, lear1_num_directly, enga1_num_directly, crea4_num_directly
    rename = {f'{c}_num_directly': c for c in CATS_7}
    df.rename(columns=rename, inplace=True)
    # resp_num_directly lives as resp_num_any in new files? Check both names
    if 'resp_num_directly' not in df.columns and 'resp_num_any' in df.columns:
        df.rename(columns={'resp_num_any': 'resp_num_directly'}, inplace=True)
    df['year'] = year
    return df


meta_new = pd.read_csv(MASTER_NEW, low_memory=False)
# Normalise grant_date from float YYYYMMDD.0 → string
meta_new['grant_date_raw'] = meta_new['grant_date'].apply(
    lambda x: str(int(float(x))) if pd.notna(x) and str(x).strip() not in ('', 'nan') else '')
meta_new['patent_id'] = meta_new['patent_id'].fillna('').astype(str).str.strip()

# Keep cols needed
meta_new = meta_new[['number', 'pub_number', 'pub_date', 'app_number',
                      'app_date', 'patent_id', 'grant_date_raw']].copy()

new_dfs = []
for yr in [2024, 2025, 2026]:
    print(f"  Processing {yr}…", end=' ', flush=True)
    df = load_new_inference(yr)
    df = df.merge(meta_new, on='number', how='left')

    df['is_ai']           = df['resp_num_directly'].fillna(0).astype(int)
    df['filing_date_fmt'] = df['app_date'].apply(fmt_date)
    df['pub_date_fmt']    = df['pub_date'].apply(fmt_date)
    df['grant_date_fmt']  = df['grant_date_raw'].apply(fmt_date)
    # app_number already present from master

    for cat in CATS_7:
        df[cat] = pd.to_numeric(df[cat], errors='coerce').fillna(-1).astype(int)

    print(f"rows={len(df):,}, AI={df['is_ai'].sum():,}")
    new_dfs.append(df)

df_new = pd.concat(new_dfs, ignore_index=True)


# ═══════════════════════════════════════════════════════════════════════════
# PART 3 — Combine and output
# ═══════════════════════════════════════════════════════════════════════════

print("\n── Combining and writing output ──────────────────────────────────")

OUTPUT_COLS = [
    'app_number',     # USPTO application serial number
    'filing_date',    # Filing date YYYY-MM-DD
    'pub_number',     # Pre-grant publication number
    'pub_date',       # Pre-grant publication date YYYY-MM-DD
    'patent_id',      # Grant number (empty if not granted)
    'grant_date',     # Grant date YYYY-MM-DD (empty if not granted)
    'is_ai',          # 1 = directly AI-related
    'perc2',          # Perception
    'moto12',         # Motor control
    'lang1',          # Language
    'deci1',          # Decision-making
    'lear1',          # Learning
    'enga1',          # Engagement
    'crea4',          # Creativity
]

def finalise(df):
    df = df.copy()
    # Use formatted date columns
    df['filing_date'] = df['filing_date_fmt']
    df['pub_date']    = df['pub_date_fmt']
    df['grant_date']  = df['grant_date_fmt']
    df['pub_number']  = df['pub_number'].fillna('').astype(str).str.strip()
    df['app_number']  = df['app_number'].fillna('').astype(str).str.strip()
    df['patent_id']   = df['patent_id'].fillna('').astype(str).str.strip()
    df['grant_date']  = df['grant_date'].fillna('')
    return df[OUTPUT_COLS]

out_old = finalise(df_old)
out_new = finalise(df_new)
out = pd.concat([out_old, out_new], ignore_index=True)

# Remove rows with no app_number (metadata join failure)
out = out[out['app_number'].str.strip() != '']

print(f"\nFinal dataset: {len(out):,} rows")
print(f"  is_ai=1: {(out['is_ai']==1).sum():,}")
print(f"  granted: {(out['grant_date']!='').sum():,}")
print(f"\nType counts (among AI patents):")
ai = out[out['is_ai'] == 1]
for cat in CATS_7:
    print(f"  {cat}=1: {(ai[cat]==1).sum():,}")

# CSV output
csv_path = f"{OUTPUT_DIR}/ai_patents_2007_2026.csv"
out.to_csv(csv_path, index=False)
print(f"\nSaved CSV → {csv_path}")

# Stata output (convert empty strings to NaN for grant cols)
dta = out.copy()
for col in ['patent_id', 'grant_date']:
    dta[col] = dta[col].replace('', np.nan)
dta_path = f"{OUTPUT_DIR}/ai_patents_2007_2026.dta"
dta.to_stata(dta_path, write_index=False, version=118)
print(f"Saved DTA  → {dta_path}")
