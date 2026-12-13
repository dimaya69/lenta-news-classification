import re
import pandas as pd

def clean_text(s):
    return re.sub(r"\s+", " ", s.replace("\xa0", " ")).strip()

def prepare_sample(path, min_words=15):
    df = pd.read_csv(path)
    df["title"] = df["title"].map(clean_text)
    df["text"] = df["text"].map(clean_text)
    conflict = df.groupby("text")["topic"].transform("nunique") > 1
    df = df[~conflict]
    df = df.drop_duplicates(subset=["text"])
    df = df[df["text"].str.count(" ") + 1 >= min_words]
    return df.reset_index(drop=True)