from sqlalchemy.orm import Session
from db.models import SectionChunk
import math


def cosine_similarity(a, b):
    return sum(x * y for x, y in zip(a, b))


from sqlalchemy import text
from db.models import SectionChunk, DealSection

from db.models import SectionChunk

def semantic_search(db, query_embedding, deal_id, limit=5):
    return (
        db.query(SectionChunk)
        .join(SectionChunk.section)
        .filter(SectionChunk.section.has(deal_id=deal_id))
        .order_by(SectionChunk.embedding.cosine_distance(query_embedding))
        .limit(limit)
        .all()
    )
