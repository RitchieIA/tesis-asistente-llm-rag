"""Paso 2 (RAG): recuperación de propuestas pasadas similares al requerimiento.

Se usa TF-IDF con similitud coseno, implementado sin dependencias externas, para
que el prototipo funcione sin conexión. La clase expone la misma interfaz que
tendría un recuperador por embeddings, de modo que se pueda comparar ambos en
la evaluación del componente RAG.
"""
from __future__ import annotations

import math
import re
import unicodedata
from collections import Counter

from .modelos import PropuestaPasada

PALABRAS_VACIAS = set(
    """a al algo como con de del el en es esta este la las lo los mas o para
    por que se sin su sus un una uno unos y ya tambien todo toda cada hay
    necesito necesitamos queremos quiero requiere requerimos favor""".split()
)


def normalizar(texto: str) -> list[str]:
    texto = unicodedata.normalize("NFKD", texto.lower())
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    fichas = re.findall(r"[a-z0-9]+", texto)
    return [_raiz(f) for f in fichas if f not in PALABRAS_VACIAS and len(f) > 1]


def _raiz(palabra: str) -> str:
    """Reducción mínima de plurales en español (camaras -> camara)."""
    if palabra.isdigit():
        return palabra
    for sufijo in ("es", "s"):
        if palabra.endswith(sufijo) and len(palabra) > 4:
            return palabra[: -len(sufijo)]
    return palabra


class RecuperadorTfidf:
    def __init__(self, propuestas: list[PropuestaPasada]):
        self.propuestas = propuestas
        docs = [normalizar(f"{p.tipo_cliente} {p.requerimiento}") for p in propuestas]
        n = len(docs)
        df = Counter(t for d in docs for t in set(d))
        self.idf = {t: math.log((1 + n) / (1 + c)) + 1 for t, c in df.items()}
        self.vectores = [self._vector(d) for d in docs]

    def _vector(self, fichas: list[str]) -> dict[str, float]:
        tf = Counter(fichas)
        v = {t: c * self.idf.get(t, 0.0) for t, c in tf.items()}
        norma = math.sqrt(sum(x * x for x in v.values())) or 1.0
        return {t: x / norma for t, x in v.items()}

    def buscar(
        self, consulta: str, k: int = 3, excluir: set[str] | None = None
    ) -> list[tuple[PropuestaPasada, float]]:
        q = self._vector(normalizar(consulta))
        puntajes = []
        for prop, vec in zip(self.propuestas, self.vectores):
            if excluir and prop.id in excluir:
                continue
            sim = sum(peso * vec.get(t, 0.0) for t, peso in q.items())
            puntajes.append((prop, sim))
        puntajes.sort(key=lambda x: x[1], reverse=True)
        return puntajes[:k]
