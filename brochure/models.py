from pydantic import BaseModel


class WebsiteLink(BaseModel):
    type: str
    url: str


class RelevantLinks(BaseModel):
    links: list[WebsiteLink]
