from fastapi import APIRouter

from app.database import get_connection
from app.models.ontology import OntologyItem


router = APIRouter(
    prefix="/api/parent-concepts",
    tags=["Ontology"]
)


@router.get("", response_model=list[OntologyItem])
def get_parent_concepts():

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, name, layer
                FROM parent_concepts
                ORDER BY id
                """
            )

            rows = cursor.fetchall()

    return rows