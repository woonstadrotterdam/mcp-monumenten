"""Pydantic models for Monumenten MCP tool results."""

from pydantic import BaseModel, ConfigDict, Field


class VerblijfsobjectMatch(BaseModel):
    """A BAG verblijfsobject that matched an address search."""

    bag_verblijfsobject_id: str
    postcode: str | None = None
    huisnummer: str | None = None
    huisletter: str | None = None
    huisnummertoevoeging: str | None = None
    straatnaam: str | None = None
    plaatsnaam: str | None = None
    nevenadres: bool = Field(
        default=False,
        description=(
            "True if this address is a nevenadres: the verblijfsobject has a "
            "different hoofdadres. The monumental status is the same for both."
        ),
    )


class VerblijfsobjectLookup(BaseModel):
    """Address lookup result from the PDOK BAG WFS and Locatieserver."""

    matches: list[VerblijfsobjectMatch]


_NULL_IS_UNDETERMINED = (
    "null means the status could not be determined because a source did not "
    "answer; tell the user it was not determined, in the user's language. "
    "Do not report it as false."
)


class MonumentalStatus(BaseModel):
    """Monumental status for one verblijfsobject."""

    model_config = ConfigDict(extra="allow")

    bag_verblijfsobject_id: str
    provincie: str | None = Field(
        default=None,
        description=(
            "Current Dutch province of the verblijfsobject. "
            "Null if the provincie lookup failed."
        ),
    )
    rijksmonument: bool | None = Field(
        default=None,
        description=f"National monument (rijksmonument). {_NULL_IS_UNDETERMINED}",
    )
    rijksmonument_bron: list[str] | None = None
    rijksmonument_nummer: str | None = None
    rijksmonument_url: str | None = None
    rijksmonument_voorbescherming: bool | None = Field(
        default=None,
        description=(
            "Voorbescherming of a rijksmonument (Kadaster grondslagcode EWD): the "
            "draft designation has been sent, but the monument is not yet in the "
            "rijksmonumentenregister. This is not a rijksmonument and does not "
            f"count as one for woningwaardering. {_NULL_IS_UNDETERMINED}"
        ),
    )
    rijksbeschermd_gezicht: bool | None = Field(
        default=None,
        description=(
            "Nationally protected town or village scape "
            "(rijksbeschermd stads- of dorpsgezicht). "
            "false does not mean the address is outside a municipal or provincial "
            "beschermd stadsgezicht; those are not looked up. "
            f"{_NULL_IS_UNDETERMINED}"
        ),
    )
    rijksbeschermd_gezicht_naam: list[str] | None = Field(
        default=None,
        description=(
            "Names of the rijksbeschermde gezichten that contain the address. "
            "A name can contain a comma."
        ),
    )
    gemeentelijk_monument: bool | None = Field(
        default=None,
        description=(
            "Municipal monument (gemeentelijk monument). Includes municipal "
            "monuments under voorbescherming: the Kadaster does not distinguish "
            f"them. {_NULL_IS_UNDETERMINED}"
        ),
    )
    grondslag_gemeentelijk_monument: str | None = None
    akte_gemeentelijk_monument: list[str] | None = Field(
        default=None,
        description=(
            "Akten of the gemeentelijk monument, e.g. 'HYP4 79572/145'. An akte is "
            "the document in the public registers of the Kadaster that registered "
            "the restriction (grondslagcode GWA). It holds a copy of a municipal "
            "decision, for example the voorbescherming or the aanwijzing. Sorted "
            "alphabetically: the order says nothing about the order of the "
            "decisions. The Kadaster registered decisions that existed on 1 April "
            "2020 in 2020 or later, so the akte does not give the date of the "
            "decision. If the registers hold more than one decision for one "
            "restriction, only one akte is given. An akte does not prove that this "
            "verblijfsobject itself is the monument: if the protected area is a "
            "parcel, every verblijfsobject on it gets the akten of all monuments "
            "on that parcel. Request a copy from the Kadaster with the form "
            "'Specifiek stuk opvragen'."
        ),
    )
    provinciaal_monument: bool | None = Field(
        default=None,
        description=(
            "Provincial monument. Only Noord-Holland and Drenthe designate them; "
            "elsewhere this is false. Looked up in the provincial map services. "
            "null means the service of the province could not be reached; tell "
            "the user it was not determined, in the user's language. "
            "Do not report it as false."
        ),
    )
    provinciaal_monument_omschrijving: list[str] | None = Field(
        default=None,
        description=(
            "Descriptions of the provincial monuments that contain the address: "
            "number and name in Drenthe, only the category in Noord-Holland."
        ),
    )
