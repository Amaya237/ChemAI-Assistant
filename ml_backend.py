
import numpy as np

from predict_solubility import (
    fingerprint,
    load,
    nearest_similarity,
    SIMILARITY_WARN
)

model, X = load()


def predict(smiles):

    fp = fingerprint(smiles)

    if fp is None:
        return {"error": "Invalid SMILES string"}

    x = fp.astype(np.float32)

    logS = float(model.predict(x.reshape(1, -1))[0])

    similarity = float(nearest_similarity(x, X))

    classification = (
        "soluble" if logS >= -3.0 else "poorly soluble"
    )

    return {
        "smiles": smiles,
        "logS": round(logS, 2),
        "classification": classification,
        "similarity": round(similarity, 3),
        "warning": similarity < SIMILARITY_WARN
    }


if __name__ == "__main__":
    print(predict("CCO"))
