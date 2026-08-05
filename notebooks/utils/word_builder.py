import pandas as pd


def build_words(corpus: pd.DataFrame) -> pd.DataFrame:
    """
    Build lexical words from Quranic Arabic Corpus morphology.

    Parameters
    ----------
    corpus : pd.DataFrame
        Morphological segments from the Quranic Arabic Corpus.

    Required columns
    ----------------
    surah, verse, word, morph,
    FORM, FEATURES,
    root_bw, lemma_bw, pos

    Returns
    -------
    pd.DataFrame
        One row per Quranic word.
    """

    corpus = corpus.sort_values(
        ["surah", "verse", "word", "morph"]
    )

    words = []

    grouped = corpus.groupby(
        ["surah", "verse", "word"],
        sort=False
    )

    for (surah, verse, word), group in grouped:

        prefixes = []
        suffixes = []

        stem = None
        root = None
        lemma = None
        pos = None

        for row in group.itertuples(index=False):

            feature = str(row.FEATURES).strip()

            if feature.startswith("PREFIX"):
                prefixes.append(row.FORM)

            elif feature.startswith("STEM"):
                stem = row.FORM
                root = row.root_bw
                lemma = row.lemma_bw
                pos = row.pos

            elif feature.startswith("SUFFIX"):
                suffixes.append(row.FORM)

        prefix_str = "".join(prefixes)
        suffix_str = "".join(suffixes)

        surface_bw = (
            f"{prefix_str}{stem or ''}{suffix_str}"
        )

        words.append(
            {
                "surah": surah,
                "verse": verse,
                "word": word,

                # Complete surface word
                "surface_bw": surface_bw,

                # Morphological parts
                "prefixes_bw": prefixes,
                "prefixes_str": prefix_str,

                "stem_bw": stem,

                "suffixes_bw": suffixes,
                "suffixes_str": suffix_str,

                # Linguistic information
                "root_bw": root,
                "lemma_bw": lemma,
                "pos": pos,
            }
        )

    return pd.DataFrame(words)