import numpy as np
from fastembed import TextEmbedding

# Same all-MiniLM-L6-v2 model as before, run through ONNX instead of PyTorch
# so it fits in a small (512 MB) server.
model = TextEmbedding(
    "sentence-transformers/all-MiniLM-L6-v2",
    threads=1,  # lower memory; each match still takes well under a second
)


def cosine_match(resume_text, jd_text):

    resume_embedding, jd_embedding = list(
        model.embed([resume_text, jd_text])
    )

    similarity = float(
        np.dot(resume_embedding, jd_embedding)
        / (np.linalg.norm(resume_embedding) * np.linalg.norm(jd_embedding))
    )

    match_percentage = similarity * 100

    if match_percentage < 0:
        match_percentage = 0

    return round(float(match_percentage), 1)
