import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2") # 384 vector size
text = "Machine Learning Is Fun"

embedding = model.encode(text)
print(embedding.shape)
print(embedding[:10])