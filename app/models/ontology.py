from pydantic import BaseModel


class OntologyItem(BaseModel):
    id: str
    name: str
    layer: str | None = None