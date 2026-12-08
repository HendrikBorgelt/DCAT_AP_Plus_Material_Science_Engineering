from __future__ import annotations

import re
import sys
from datetime import (
    date,
    datetime,
    time
)
from decimal import Decimal
from enum import Enum
from typing import (
    Any,
    ClassVar,
    Literal,
    Optional,
    Union
)

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    RootModel,
    SerializationInfo,
    SerializerFunctionWrapHandler,
    field_validator,
    model_serializer
)


metamodel_version = "1.12.0"
version = "None"


class ConfiguredBaseModel(BaseModel):
    model_config = ConfigDict(
        serialize_by_alias = True,
        validate_by_name = True,
        validate_assignment = True,
        validate_default = True,
        extra = "forbid",
        arbitrary_types_allowed = True,
        use_enum_values = True,
        strict = False,
    )





class LinkMLMeta(RootModel):
    root: dict[str, Any] = {}
    model_config = ConfigDict(frozen=True)

    def __getattr__(self, key:str):
        return getattr(self.root, key)

    def __getitem__(self, key:str):
        return self.root[key]

    def __setitem__(self, key:str, value):
        self.root[key] = value

    def __contains__(self, key:str) -> bool:
        return key in self.root


linkml_meta = LinkMLMeta({'default_prefix': 'dc_mse',
     'default_range': 'string',
     'description': 'A dcat-ap-plus profile for Material Science Engineering',
     'id': 'https://w3id.org/HendrikBorgelt/dc_MSE',
     'imports': ['linkml:types', 'imports/dcat_ap_plus'],
     'license': 'MIT',
     'name': 'dc_MSE',
     'prefixes': {'dc_mse': {'prefix_prefix': 'dc_mse',
                             'prefix_reference': 'https://w3id.org/HendrikBorgelt/dc_MSE/'},
                  'dcat': {'prefix_prefix': 'dcat',
                           'prefix_reference': 'http://www.w3.org/ns/dcat#'},
                  'dcatap_plus': {'prefix_prefix': 'dcatap_plus',
                                  'prefix_reference': 'https://w3id.org/nfdi-de/dcat-ap-plus/'},
                  'dcterms': {'prefix_prefix': 'dcterms',
                              'prefix_reference': 'http://purl.org/dc/terms/'},
                  'ex': {'prefix_prefix': 'ex',
                         'prefix_reference': 'http://example.org/'},
                  'foaf': {'prefix_prefix': 'foaf',
                           'prefix_reference': 'http://xmlns.com/foaf/0.1/'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'm4i': {'prefix_prefix': 'm4i',
                          'prefix_reference': 'http://w3id.org/nfdi4ing/metadata4ing#'},
                  'prov': {'prefix_prefix': 'prov',
                           'prefix_reference': 'http://www.w3.org/ns/prov#'},
                  'quantitykind': {'prefix_prefix': 'quantitykind',
                                   'prefix_reference': 'http://qudt.org/vocab/quantitykind/'},
                  'qudt': {'prefix_prefix': 'qudt',
                           'prefix_reference': 'http://qudt.org/schema/qudt/'},
                  'schema': {'prefix_prefix': 'schema',
                             'prefix_reference': 'http://schema.org/'},
                  'unit': {'prefix_prefix': 'unit',
                           'prefix_reference': 'http://qudt.org/vocab/unit/'}},
     'see_also': ['https://HendrikBorgelt.github.io/dc_MSE'],
     'source_file': 'src/dp_mse/schema/dp_mse.yaml',
     'title': 'dc_MSE'} )

class DatasetThemes(str, Enum):
    AGRI = "AGRI"
    """
    Agriculture, fisheries, forestry and food
    """
    ECON = "ECON"
    """
    Economy and finance
    """
    EDUC = "EDUC"
    """
    Education, culture and sport
    """
    ENER = "ENER"
    """
    Energy
    """
    ENVI = "ENVI"
    """
    Environment
    """
    GOVE = "GOVE"
    """
    Government and public sector
    """
    HEAL = "HEAL"
    """
    Health
    """
    INTR = "INTR"
    """
    International issues
    """
    JUST = "JUST"
    """
    Justice, legal system and public safety
    """
    OP_DATPRO = "OP_DATPRO"
    """
    Provisional data
    """
    REGI = "REGI"
    """
    Regions and cities
    """
    SOCI = "SOCI"
    """
    Population and society
    """
    TECH = "TECH"
    """
    Science and technology
    """
    TRAN = "TRAN"
    """
    Transport
    """


class TopLevelMediaTypes(str, Enum):
    application = "application"
    audio = "audio"
    example = "example"
    font = "font"
    haptics = "haptics"
    image = "image"
    message = "message"
    model = "model"
    multipart = "multipart"
    text = "text"
    video = "video"


class QUDTQuantityKindEnum(str):
    """
    Possible kinds of quantifiable attribute types provided as QUDT QualityKind instances.
    """
    pass


class QUDTUnitEnum(str):
    """
    Possible kinds of QUDT unit instances.
    """
    pass


class ValueRoleEnum(str, Enum):
    SPECIFIED = "SPECIFIED"
    """
    Setpoint or prescribed value.
    """
    NOMINAL = "NOMINAL"
    """
    Datasheet, certificate or design value.
    """
    MEASURED = "MEASURED"
    """
    Measured value copied into the metadata (e.g. mean current from the machine log).
    """
    DERIVED = "DERIVED"
    """
    Calculated from other values.
    """


class TemplateStatusEnum(str, Enum):
    DRAFT = "DRAFT"
    ACTIVE = "ACTIVE"
    RETIRED = "RETIRED"


class SpecimenOrientationEnum(str, Enum):
    """
    Specimen axis relative to the workpiece frame.
    """
    ALONG_BUILD_DIRECTION = "ALONG_BUILD_DIRECTION"
    """
    Often called "vertical".
    """
    ALONG_TRAVEL_DIRECTION = "ALONG_TRAVEL_DIRECTION"
    """
    Often called "horizontal" or "longitudinal".
    """
    TRANSVERSE = "TRANSVERSE"
    """
    Perpendicular to both.
    """
    OTHER = "OTHER"


class SurfaceConditionEnum(str, Enum):
    AS_BUILT = "AS_BUILT"
    MACHINED = "MACHINED"
    GROUND = "GROUND"
    POLISHED = "POLISHED"


class DwellLogicEnum(str, Enum):
    FIXED_TIME = "FIXED_TIME"
    """
    Wait a fixed time between layers.
    """
    TEMPERATURE_TRIGGERED = "TEMPERATURE_TRIGGERED"
    """
    Wait until the interpass temperature is reached.
    """
    SCHEDULED_PER_LAYER = "SCHEDULED_PER_LAYER"
    """
    A per-layer schedule, e.g. computed by a model; held in the toolpath program.
    """
    CONTINUOUS = "CONTINUOUS"
    """
    No dwell (continuous path).
    """


class DepositionStrategyEnum(str, Enum):
    UNIDIRECTIONAL = "UNIDIRECTIONAL"
    BIDIRECTIONAL = "BIDIRECTIONAL"
    ZIGZAG_WITH_RETURN = "ZIGZAG_WITH_RETURN"
    CLOSED_LOOP = "CLOSED_LOOP"
    CONTINUOUS_SPIRAL = "CONTINUOUS_SPIRAL"
    OSCILLATION = "OSCILLATION"
    PARALLEL_OVERLAPPING_BEADS = "PARALLEL_OVERLAPPING_BEADS"


class TestRateControlEnum(str, Enum):
    CROSSHEAD_SPEED = "CROSSHEAD_SPEED"
    STRAIN_RATE = "STRAIN_RATE"
    STRESS_RATE = "STRESS_RATE"



class Agent(ConfiguredBaseModel):
    """
    See [DCAT-AP specs:Agent](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Agent)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'foaf:Agent',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'slot_usage': {'name': {'description': 'A name of the agent.',
                                 'inlined_as_list': True,
                                 'multivalued': True,
                                 'name': 'name',
                                 'range': 'string',
                                 'required': True,
                                 'slot_uri': 'foaf:name'},
                        'type': {'description': 'The nature of the agent.',
                                 'inlined_as_list': True,
                                 'multivalued': False,
                                 'name': 'type',
                                 'range': 'Concept',
                                 'recommended': True,
                                 'required': False,
                                 'slot_uri': 'dcterms:type'}}})

    name: list[str] = Field(default=..., description="""A name of the agent.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent'], 'slot_uri': 'foaf:name'} })
    type: Optional[Concept] = Field(default=None, description="""The nature of the agent.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'recommended': True,
         'slot_uri': 'dcterms:type'} })


class Catalogue(ConfiguredBaseModel):
    """
    See [DCAT-AP specs:Catalogue](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Catalogue)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcat:Catalog',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'slot_usage': {'applicable_legislation': {'description': 'The legislation '
                                                                  'that mandates the '
                                                                  'creation or '
                                                                  'management of the '
                                                                  'Catalog.',
                                                   'inlined_as_list': True,
                                                   'multivalued': True,
                                                   'name': 'applicable_legislation',
                                                   'range': 'LegalResource',
                                                   'required': False,
                                                   'slot_uri': 'dcatap:applicableLegislation'},
                        'catalogue': {'description': 'A catalogue whose contents are '
                                                     'of interest in the context of '
                                                     'this catalogue.',
                                      'inlined_as_list': True,
                                      'multivalued': True,
                                      'name': 'catalogue',
                                      'range': 'Catalogue',
                                      'required': False,
                                      'slot_uri': 'dcat:catalog'},
                        'creator': {'description': 'An entity responsible for the '
                                                   'creation of the catalogue.',
                                    'inlined_as_list': True,
                                    'multivalued': False,
                                    'name': 'creator',
                                    'range': 'Agent',
                                    'required': False,
                                    'slot_uri': 'dcterms:creator'},
                        'description': {'description': 'A free-text account of the '
                                                       'Catalogue.',
                                        'inlined_as_list': True,
                                        'multivalued': True,
                                        'name': 'description',
                                        'range': 'string',
                                        'required': True,
                                        'slot_uri': 'dcterms:description'},
                        'geographical_coverage': {'description': 'A geographical area '
                                                                 'covered by the '
                                                                 'Catalogue.',
                                                  'inlined_as_list': True,
                                                  'multivalued': True,
                                                  'name': 'geographical_coverage',
                                                  'range': 'Location',
                                                  'required': False,
                                                  'slot_uri': 'dcterms:spatial'},
                        'has_dataset': {'description': 'A Dataset that is part of the '
                                                       'Catalogue.',
                                        'inlined_as_list': True,
                                        'multivalued': True,
                                        'name': 'has_dataset',
                                        'range': 'Dataset',
                                        'required': False,
                                        'slot_uri': 'dcat:dataset'},
                        'has_part': {'description': 'A related Catalogue that is part '
                                                    'of the described Catalogue.',
                                     'inlined_as_list': True,
                                     'multivalued': True,
                                     'name': 'has_part',
                                     'range': 'Catalogue',
                                     'required': False,
                                     'slot_uri': 'dcterms:hasPart'},
                        'homepage': {'description': 'A web page that acts as the main '
                                                    'page for the Catalogue.',
                                     'inlined_as_list': True,
                                     'multivalued': False,
                                     'name': 'homepage',
                                     'range': 'Document',
                                     'recommended': True,
                                     'required': False,
                                     'slot_uri': 'foaf:homepage'},
                        'language': {'description': 'A language used in the textual '
                                                    'metadata describing titles, '
                                                    'descriptions, etc. of the '
                                                    'Datasets in the Catalogue.',
                                     'inlined_as_list': True,
                                     'multivalued': True,
                                     'name': 'language',
                                     'range': 'LinguisticSystem',
                                     'recommended': True,
                                     'required': False,
                                     'slot_uri': 'dcterms:language'},
                        'licence': {'description': 'A licence under which the '
                                                   'Catalogue can be used or reused.',
                                    'inlined_as_list': True,
                                    'multivalued': False,
                                    'name': 'licence',
                                    'range': 'LicenseDocument',
                                    'required': False,
                                    'slot_uri': 'dcterms:license'},
                        'modification_date': {'description': 'The most recent date on '
                                                             'which the Catalogue was '
                                                             'modified.',
                                              'inlined_as_list': False,
                                              'multivalued': False,
                                              'name': 'modification_date',
                                              'range': 'date',
                                              'recommended': True,
                                              'required': False,
                                              'slot_uri': 'dcterms:modified'},
                        'publisher': {'description': 'An entity (organisation) '
                                                     'responsible for making the '
                                                     'Catalogue available.',
                                      'inlined_as_list': True,
                                      'multivalued': False,
                                      'name': 'publisher',
                                      'range': 'Agent',
                                      'required': True,
                                      'slot_uri': 'dcterms:publisher'},
                        'record': {'description': 'A Catalogue Record that is part of '
                                                  'the Catalogue.',
                                   'inlined_as_list': True,
                                   'multivalued': True,
                                   'name': 'record',
                                   'range': 'CatalogueRecord',
                                   'required': False,
                                   'slot_uri': 'dcat:record'},
                        'release_date': {'description': 'The date of formal issuance '
                                                        '(e.g., publication) of the '
                                                        'Catalogue.',
                                         'inlined_as_list': False,
                                         'multivalued': False,
                                         'name': 'release_date',
                                         'range': 'date',
                                         'recommended': True,
                                         'required': False,
                                         'slot_uri': 'dcterms:issued'},
                        'rights': {'description': 'A statement that specifies rights '
                                                  'associated with the Catalogue.',
                                   'inlined_as_list': True,
                                   'multivalued': False,
                                   'name': 'rights',
                                   'range': 'RightsStatement',
                                   'required': False,
                                   'slot_uri': 'dcterms:rights'},
                        'service': {'description': 'A site or end-point (Data Service) '
                                                   'that is listed in the Catalogue.',
                                    'inlined_as_list': True,
                                    'multivalued': True,
                                    'name': 'service',
                                    'range': 'DataService',
                                    'required': False,
                                    'slot_uri': 'dcat:service'},
                        'temporal_coverage': {'description': 'A temporal period that '
                                                             'the Catalogue covers.',
                                              'inlined_as_list': True,
                                              'multivalued': True,
                                              'name': 'temporal_coverage',
                                              'range': 'PeriodOfTime',
                                              'required': False,
                                              'slot_uri': 'dcterms:temporal'},
                        'themes': {'description': 'A knowledge organization system '
                                                  'used to classify the Resources that '
                                                  'are in the Catalogue.',
                                   'inlined_as_list': True,
                                   'multivalued': True,
                                   'name': 'themes',
                                   'range': 'ConceptScheme',
                                   'recommended': True,
                                   'required': False,
                                   'slot_uri': 'dcat:themeTaxonomy'},
                        'title': {'description': 'A name given to the Catalogue.',
                                  'inlined_as_list': True,
                                  'multivalued': True,
                                  'name': 'title',
                                  'range': 'string',
                                  'required': True,
                                  'slot_uri': 'dcterms:title'}}})

    applicable_legislation: Optional[list[LegalResource]] = Field(default=None, description="""The legislation that mandates the creation or management of the Catalog.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution'],
         'slot_uri': 'dcatap:applicableLegislation'} })
    catalogue: Optional[list[Catalogue]] = Field(default=None, description="""A catalogue whose contents are of interest in the context of this catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue'], 'slot_uri': 'dcat:catalog'} })
    creator: Optional[Agent] = Field(default=None, description="""An entity responsible for the creation of the catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset'], 'slot_uri': 'dcterms:creator'} })
    description: list[str] = Field(default=..., description="""A free-text account of the Catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    geographical_coverage: Optional[list[Location]] = Field(default=None, description="""A geographical area covered by the Catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:spatial'} })
    has_dataset: Optional[list[Dataset]] = Field(default=None, description="""A Dataset that is part of the Catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue'], 'slot_uri': 'dcat:dataset'} })
    has_part: Optional[list[Catalogue]] = Field(default=None, description="""A related Catalogue that is part of the described Catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'slot_uri': 'dcterms:hasPart'} })
    homepage: Optional[Document] = Field(default=None, description="""A web page that acts as the main page for the Catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue'], 'recommended': True, 'slot_uri': 'foaf:homepage'} })
    language: Optional[list[LinguisticSystem]] = Field(default=None, description="""A language used in the textual metadata describing titles, descriptions, etc. of the Datasets in the Catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'CatalogueRecord', 'Dataset', 'Distribution'],
         'recommended': True,
         'slot_uri': 'dcterms:language'} })
    licence: Optional[LicenseDocument] = Field(default=None, description="""A licence under which the Catalogue can be used or reused.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'DataService', 'Distribution'],
         'slot_uri': 'dcterms:license'} })
    modification_date: Optional[date] = Field(default=None, description="""The most recent date on which the Catalogue was modified.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue',
                       'CatalogueRecord',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution'],
         'recommended': True,
         'slot_uri': 'dcterms:modified'} })
    publisher: Agent = Field(default=..., description="""An entity (organisation) responsible for making the Catalogue available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'DataService', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:publisher'} })
    record: Optional[list[CatalogueRecord]] = Field(default=None, description="""A Catalogue Record that is part of the Catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue'], 'slot_uri': 'dcat:record'} })
    release_date: Optional[date] = Field(default=None, description="""The date of formal issuance (e.g., publication) of the Catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries', 'Distribution'],
         'recommended': True,
         'slot_uri': 'dcterms:issued'} })
    rights: Optional[RightsStatement] = Field(default=None, description="""A statement that specifies rights associated with the Catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Distribution'], 'slot_uri': 'dcterms:rights'} })
    service: Optional[list[DataService]] = Field(default=None, description="""A site or end-point (Data Service) that is listed in the Catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue'], 'slot_uri': 'dcat:service'} })
    temporal_coverage: Optional[list[PeriodOfTime]] = Field(default=None, description="""A temporal period that the Catalogue covers.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:temporal'} })
    themes: Optional[list[ConceptScheme]] = Field(default=None, description="""A knowledge organization system used to classify the Resources that are in the Catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue'],
         'recommended': True,
         'slot_uri': 'dcat:themeTaxonomy'} })
    title: list[str] = Field(default=..., description="""A name given to the Catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })


class CatalogueRecord(ConfiguredBaseModel):
    """
    See [DCAT-AP specs:CatalogueRecord](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#CatalogueRecord)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcat:CatalogRecord',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'slot_usage': {'application_profile': {'description': 'An Application Profile '
                                                               'that the Catalogued '
                                                               'Resource&#39;s '
                                                               'metadata conforms to.',
                                                'inlined_as_list': True,
                                                'multivalued': True,
                                                'name': 'application_profile',
                                                'range': 'Standard',
                                                'recommended': True,
                                                'required': False,
                                                'slot_uri': 'dcterms:conformsTo'},
                        'change_type': {'description': 'The status of the catalogue '
                                                       'record in the context of '
                                                       'editorial flow of the dataset '
                                                       'and data service descriptions.',
                                        'inlined_as_list': True,
                                        'multivalued': False,
                                        'name': 'change_type',
                                        'range': 'Concept',
                                        'recommended': True,
                                        'required': False,
                                        'slot_uri': 'adms:status'},
                        'description': {'description': 'A free-text account of the '
                                                       'record. This property can be '
                                                       'repeated for parallel language '
                                                       'versions of the description.',
                                        'inlined_as_list': True,
                                        'multivalued': True,
                                        'name': 'description',
                                        'range': 'string',
                                        'required': False,
                                        'slot_uri': 'dcterms:description'},
                        'language': {'description': 'A language used in the textual '
                                                    'metadata describing titles, '
                                                    'descriptions, etc. of the '
                                                    'Catalogued Resource.',
                                     'inlined_as_list': True,
                                     'multivalued': True,
                                     'name': 'language',
                                     'range': 'LinguisticSystem',
                                     'required': False,
                                     'slot_uri': 'dcterms:language'},
                        'listing_date': {'description': 'The date on which the '
                                                        'description of the Resource '
                                                        'was included in the '
                                                        'Catalogue.',
                                         'inlined_as_list': True,
                                         'multivalued': False,
                                         'name': 'listing_date',
                                         'range': 'date',
                                         'recommended': True,
                                         'required': False,
                                         'slot_uri': 'dcterms:issued'},
                        'modification_date': {'description': 'The most recent date on '
                                                             'which the Catalogue '
                                                             'entry was changed or '
                                                             'modified.',
                                              'inlined_as_list': False,
                                              'multivalued': False,
                                              'name': 'modification_date',
                                              'range': 'date',
                                              'required': True,
                                              'slot_uri': 'dcterms:modified'},
                        'primary_topic': {'any_of': [{'range': 'Catalogue'},
                                                     {'range': 'Dataset'},
                                                     {'range': 'DatasetSeries'},
                                                     {'range': 'DataService'}],
                                          'description': 'A link to the Dataset, Data '
                                                         'service or Catalog described '
                                                         'in the record.',
                                          'inlined_as_list': False,
                                          'multivalued': False,
                                          'name': 'primary_topic',
                                          'range': 'Any',
                                          'required': True,
                                          'slot_uri': 'foaf:primaryTopic'},
                        'source_metadata': {'description': 'The original metadata that '
                                                           'was used in creating '
                                                           'metadata for the Dataset, '
                                                           'Data Service or Dataset '
                                                           'Series.',
                                            'inlined_as_list': True,
                                            'multivalued': False,
                                            'name': 'source_metadata',
                                            'range': 'CatalogueRecord',
                                            'required': False,
                                            'slot_uri': 'dcterms:source'},
                        'title': {'description': 'A name given to the Catalogue '
                                                 'Record.',
                                  'inlined_as_list': True,
                                  'multivalued': True,
                                  'name': 'title',
                                  'range': 'string',
                                  'required': False,
                                  'slot_uri': 'dcterms:title'}}})

    application_profile: Optional[list[Standard]] = Field(default=None, description="""An Application Profile that the Catalogued Resource&#39;s metadata conforms to.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CatalogueRecord'],
         'recommended': True,
         'slot_uri': 'dcterms:conformsTo'} })
    change_type: Optional[Concept] = Field(default=None, description="""The status of the catalogue record in the context of editorial flow of the dataset and data service descriptions.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CatalogueRecord'],
         'recommended': True,
         'slot_uri': 'adms:status'} })
    description: Optional[list[str]] = Field(default=None, description="""A free-text account of the record. This property can be repeated for parallel language versions of the description.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    language: Optional[list[LinguisticSystem]] = Field(default=None, description="""A language used in the textual metadata describing titles, descriptions, etc. of the Catalogued Resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'CatalogueRecord', 'Dataset', 'Distribution'],
         'slot_uri': 'dcterms:language'} })
    listing_date: Optional[date] = Field(default=None, description="""The date on which the description of the Resource was included in the Catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CatalogueRecord'],
         'recommended': True,
         'slot_uri': 'dcterms:issued'} })
    modification_date: date = Field(default=..., description="""The most recent date on which the Catalogue entry was changed or modified.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue',
                       'CatalogueRecord',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution'],
         'slot_uri': 'dcterms:modified'} })
    primary_topic: Union[Catalogue, DataService, DatasetSeries, str] = Field(default=..., description="""A link to the Dataset, Data service or Catalog described in the record.""", json_schema_extra = { "linkml_meta": {'any_of': [{'range': 'Catalogue'},
                    {'range': 'Dataset'},
                    {'range': 'DatasetSeries'},
                    {'range': 'DataService'}],
         'domain_of': ['CatalogueRecord'],
         'slot_uri': 'foaf:primaryTopic'} })
    source_metadata: Optional[CatalogueRecord] = Field(default=None, description="""The original metadata that was used in creating metadata for the Dataset, Data Service or Dataset Series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CatalogueRecord'], 'slot_uri': 'dcterms:source'} })
    title: Optional[list[str]] = Field(default=None, description="""A name given to the Catalogue Record.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })


class Checksum(ConfiguredBaseModel):
    """
    See [DCAT-AP specs:Checksum](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Checksum)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'spdx:Checksum',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'slot_usage': {'algorithm': {'description': 'The algorithm used to produce '
                                                     'the subject Checksum.',
                                      'inlined_as_list': True,
                                      'multivalued': False,
                                      'name': 'algorithm',
                                      'range': 'ChecksumAlgorithm',
                                      'required': True,
                                      'slot_uri': 'spdx:algorithm'},
                        'checksum_value': {'description': 'A lower case hexadecimal '
                                                          'encoded digest value '
                                                          'produced using a specific '
                                                          'algorithm.',
                                           'inlined_as_list': True,
                                           'multivalued': False,
                                           'name': 'checksum_value',
                                           'range': 'hexBinary',
                                           'required': True,
                                           'slot_uri': 'spdx:checksumValue'}}})

    algorithm: ChecksumAlgorithm = Field(default=..., description="""The algorithm used to produce the subject Checksum.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Checksum'], 'slot_uri': 'spdx:algorithm'} })
    checksum_value: str = Field(default=..., description="""A lower case hexadecimal encoded digest value produced using a specific algorithm.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Checksum'], 'slot_uri': 'spdx:checksumValue'} })


class ClassifierMixin(ConfiguredBaseModel):
    """
    A mixin with which an entity of this schema can be classified via an additional rdf:type or dcterms:type assertion.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'in_subset': ['domain_agnostic_core'],
         'mixin': True,
         'slot_usage': {'type': {'inlined': True,
                                 'name': 'type',
                                 'range': 'DefinedTerm'}}})

    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class Activity(ClassifierMixin):
    """
    See [DCAT-AP specs:Activity](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Activity)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Activity',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'in_subset': ['domain_agnostic_core'],
         'mixins': ['ClassifierMixin'],
         'notes': ['The specified properties (slots) of this class are part of our '
                   'extension of the DCAT-AP.'],
         'slot_usage': {'carried_out_by': {'name': 'carried_out_by',
                                           'notes': ['not in DCAT-AP']},
                        'description': {'description': 'The slot to provide a '
                                                       'description for the Activity.',
                                        'inlined_as_list': True,
                                        'multivalued': True,
                                        'name': 'description',
                                        'notes': ['not in DCAT-AP']},
                        'had_input_activity': {'name': 'had_input_activity',
                                               'notes': ['not in DCAT-AP']},
                        'had_input_entity': {'name': 'had_input_entity',
                                             'notes': ['not in DCAT-AP']},
                        'had_output_entity': {'name': 'had_output_entity',
                                              'notes': ['not in DCAT-AP']},
                        'has_part': {'description': 'The slot to provide an Activity '
                                                    'that is part of the Activity.',
                                     'inlined_as_list': True,
                                     'multivalued': True,
                                     'name': 'has_part',
                                     'notes': ['not in DCAT-AP'],
                                     'range': 'Activity'},
                        'has_qualitative_attribute': {'name': 'has_qualitative_attribute',
                                                      'notes': ['not in DCAT-AP']},
                        'has_quantitative_attribute': {'name': 'has_quantitative_attribute',
                                                       'notes': ['not in DCAT-AP']},
                        'other_identifier': {'description': 'The slot to provide a '
                                                            'secondary identifier of '
                                                            'the Activity.',
                                             'inlined_as_list': True,
                                             'multivalued': True,
                                             'name': 'other_identifier',
                                             'notes': ['not in DCAT-AP'],
                                             'range': 'Identifier'},
                        'part_of': {'description': 'The slot to provide an Activity of '
                                                   'which the Activity is a part.',
                                    'inlined_as_list': True,
                                    'multivalued': True,
                                    'name': 'part_of',
                                    'notes': ['not in DCAT-AP'],
                                    'range': 'Activity'},
                        'title': {'description': 'The slot to provide a title for the '
                                                 'Activity.',
                                  'inlined_as_list': True,
                                  'multivalued': True,
                                  'name': 'title',
                                  'notes': ['not in DCAT-AP']}}})

    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    title: Optional[list[str]] = Field(default=None, description="""The slot to provide a title for the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[list[str]] = Field(default=None, description="""The slot to provide a description for the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:description'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""The slot to provide a secondary identifier of the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'adms:identifier'} })
    has_part: Optional[list[Activity]] = Field(default=None, description="""The slot to provide an Activity that is part of the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:hasPart'} })
    had_input_entity: Optional[list[Entity]] = Field(default=None, description="""The slot to specify the Entity that was used as an input of an Activity that is to be changed, consumed or transformed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:used'} })
    had_output_entity: Optional[list[Entity]] = Field(default=None, description="""The slot to specify the Entity that was generated as an output of an Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:generated'} })
    had_input_activity: Optional[list[Activity]] = Field(default=None, description="""The slot to provide a previous Activity that informed the Activity by being causally via a shared participant.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:wasInformedBy'} })
    carried_out_by: Optional[list[AgenticEntity]] = Field(default=None, description="""The slot to specify the AgenticEntity that played a certain part in carrying out the Activity, either via having a specific role, function or disposition that was realized in the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[QuantitativeAttribute]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    part_of: Optional[list[Activity]] = Field(default=None, description="""The slot to provide an Activity of which the Activity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class AgenticEntity(ClassifierMixin):
    """
    An entity that is somehow responsible for an Activity to take place.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Agent',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'in_subset': ['domain_agnostic_core'],
         'mixins': ['ClassifierMixin'],
         'slot_usage': {'has_part': {'description': 'The slot to specify parts of an '
                                                    'AgenticEntity that are themselves '
                                                    'AgenticEntities.',
                                     'inlined': True,
                                     'inlined_as_list': True,
                                     'multivalued': True,
                                     'name': 'has_part',
                                     'range': 'AgenticEntity'},
                        'other_identifier': {'description': 'A slot to provide a '
                                                            'secondary identifier for '
                                                            'an Instrument.',
                                             'inlined_as_list': True,
                                             'multivalued': True,
                                             'name': 'other_identifier',
                                             'range': 'Identifier',
                                             'required': False},
                        'part_of': {'description': 'The slot to provide the '
                                                   'AgenticEntity of which '
                                                   'theAgenticEntity is a part.',
                                    'inlined_as_list': True,
                                    'multivalued': True,
                                    'name': 'part_of',
                                    'notes': ['not in DCAT-AP'],
                                    'range': 'AgenticEntity'}}})

    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""A slot to provide a secondary identifier for an Instrument.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'slot_uri': 'adms:identifier'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[QuantitativeAttribute]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_part: Optional[list[AgenticEntity]] = Field(default=None, description="""The slot to specify parts of an AgenticEntity that are themselves AgenticEntities.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'slot_uri': 'dcterms:hasPart'} })
    part_of: Optional[list[AgenticEntity]] = Field(default=None, description="""The slot to provide the AgenticEntity of which theAgenticEntity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class DataGeneratingActivity(Activity):
    """
    An Activity (process) that has the objective to produce information (in form of a dataset) about another Activity or Entity.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Activity',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'in_subset': ['domain_agnostic_core']})

    evaluated_entity: Optional[list[EvaluatedEntity]] = Field(default=None, description="""The slot to specify the Entity about which the DataGeneratingActivity produced information.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity'],
         'in_subset': ['domain_agnostic_core'],
         'is_a': 'had_input_entity',
         'recommended': True,
         'slot_uri': 'prov:used'} })
    evaluated_activity: Optional[list[EvaluatedActivity]] = Field(default=None, description="""The slot to specify the Activity about which the DataGeneratingActivity produced information.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity'],
         'in_subset': ['domain_agnostic_core'],
         'is_a': 'had_input_activity',
         'recommended': True,
         'slot_uri': 'prov:wasInformedBy'} })
    realized_plan: Optional[Plan] = Field(default=None, description="""The slot to specify the Plan (i.e. directive information or procedure) that was realized by an Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity', 'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core'],
         'slot_uri': 'prov:used'} })
    occurred_in: Optional[Surrounding] = Field(default=None, description="""The slot to specify the Surrounding in which an Activity took place.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity'],
         'in_subset': ['domain_agnostic_core'],
         'slot_uri': 'prov:atLocation'} })
    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    title: Optional[list[str]] = Field(default=None, description="""The slot to provide a title for the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[list[str]] = Field(default=None, description="""The slot to provide a description for the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:description'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""The slot to provide a secondary identifier of the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'adms:identifier'} })
    has_part: Optional[list[Activity]] = Field(default=None, description="""The slot to provide an Activity that is part of the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:hasPart'} })
    had_input_entity: Optional[list[Entity]] = Field(default=None, description="""The slot to specify the Entity that was used as an input of an Activity that is to be changed, consumed or transformed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:used'} })
    had_output_entity: Optional[list[Entity]] = Field(default=None, description="""The slot to specify the Entity that was generated as an output of an Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:generated'} })
    had_input_activity: Optional[list[Activity]] = Field(default=None, description="""The slot to provide a previous Activity that informed the Activity by being causally via a shared participant.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:wasInformedBy'} })
    carried_out_by: Optional[list[AgenticEntity]] = Field(default=None, description="""The slot to specify the AgenticEntity that played a certain part in carrying out the Activity, either via having a specific role, function or disposition that was realized in the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[QuantitativeAttribute]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    part_of: Optional[list[Activity]] = Field(default=None, description="""The slot to provide an Activity of which the Activity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class DataAnalysis(DataGeneratingActivity):
    """
    An Activity that evaluates the data produced by another Activity.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Activity',
         'close_mappings': ['NCIT:C25391'],
         'exact_mappings': ['OBI:0200000'],
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'in_subset': ['domain_agnostic_core'],
         'slot_usage': {'evaluated_entity': {'description': 'A slot to provide the '
                                                            'data that was analysed by '
                                                            'the DataAnalysis.',
                                             'inlined_as_list': True,
                                             'multivalued': True,
                                             'name': 'evaluated_entity',
                                             'range': 'AnalysisSourceData'}}})

    evaluated_entity: Optional[list[AnalysisSourceData]] = Field(default=None, description="""A slot to provide the data that was analysed by the DataAnalysis.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity'],
         'in_subset': ['domain_agnostic_core'],
         'is_a': 'had_input_entity',
         'recommended': True,
         'slot_uri': 'prov:used'} })
    evaluated_activity: Optional[list[EvaluatedActivity]] = Field(default=None, description="""The slot to specify the Activity about which the DataGeneratingActivity produced information.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity'],
         'in_subset': ['domain_agnostic_core'],
         'is_a': 'had_input_activity',
         'recommended': True,
         'slot_uri': 'prov:wasInformedBy'} })
    realized_plan: Optional[Plan] = Field(default=None, description="""The slot to specify the Plan (i.e. directive information or procedure) that was realized by an Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity', 'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core'],
         'slot_uri': 'prov:used'} })
    occurred_in: Optional[Surrounding] = Field(default=None, description="""The slot to specify the Surrounding in which an Activity took place.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity'],
         'in_subset': ['domain_agnostic_core'],
         'slot_uri': 'prov:atLocation'} })
    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    title: Optional[list[str]] = Field(default=None, description="""The slot to provide a title for the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[list[str]] = Field(default=None, description="""The slot to provide a description for the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:description'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""The slot to provide a secondary identifier of the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'adms:identifier'} })
    has_part: Optional[list[Activity]] = Field(default=None, description="""The slot to provide an Activity that is part of the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:hasPart'} })
    had_input_entity: Optional[list[Entity]] = Field(default=None, description="""The slot to specify the Entity that was used as an input of an Activity that is to be changed, consumed or transformed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:used'} })
    had_output_entity: Optional[list[Entity]] = Field(default=None, description="""The slot to specify the Entity that was generated as an output of an Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:generated'} })
    had_input_activity: Optional[list[Activity]] = Field(default=None, description="""The slot to provide a previous Activity that informed the Activity by being causally via a shared participant.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:wasInformedBy'} })
    carried_out_by: Optional[list[AgenticEntity]] = Field(default=None, description="""The slot to specify the AgenticEntity that played a certain part in carrying out the Activity, either via having a specific role, function or disposition that was realized in the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[QuantitativeAttribute]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    part_of: Optional[list[Activity]] = Field(default=None, description="""The slot to provide an Activity of which the Activity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class DataService(ConfiguredBaseModel):
    """
    See [DCAT-AP specs:DataService](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#DataService)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcat:DataService',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'slot_usage': {'access_rights': {'description': 'Information regarding access '
                                                         'or restrictions based on '
                                                         'privacy, security, or other '
                                                         'policies.',
                                          'inlined_as_list': True,
                                          'multivalued': False,
                                          'name': 'access_rights',
                                          'range': 'RightsStatement',
                                          'required': False,
                                          'slot_uri': 'dcterms:accessRights'},
                        'applicable_legislation': {'description': 'The legislation '
                                                                  'that mandates the '
                                                                  'creation or '
                                                                  'management of the '
                                                                  'Data Service.',
                                                   'inlined_as_list': True,
                                                   'multivalued': True,
                                                   'name': 'applicable_legislation',
                                                   'range': 'LegalResource',
                                                   'required': False,
                                                   'slot_uri': 'dcatap:applicableLegislation'},
                        'conforms_to': {'description': 'An established (technical) '
                                                       'standard to which the Data '
                                                       'Service conforms.',
                                        'inlined_as_list': True,
                                        'multivalued': True,
                                        'name': 'conforms_to',
                                        'range': 'Standard',
                                        'recommended': True,
                                        'required': False,
                                        'slot_uri': 'dcterms:conformsTo'},
                        'contact_point': {'description': 'Contact information that can '
                                                         'be used for sending comments '
                                                         'about the Data Service.',
                                          'inlined_as_list': True,
                                          'multivalued': True,
                                          'name': 'contact_point',
                                          'range': 'Kind',
                                          'recommended': True,
                                          'required': False,
                                          'slot_uri': 'dcat:contactPoint'},
                        'description': {'description': 'A free-text account of the '
                                                       'Data Service.',
                                        'inlined_as_list': True,
                                        'multivalued': True,
                                        'name': 'description',
                                        'range': 'string',
                                        'required': False,
                                        'slot_uri': 'dcterms:description'},
                        'documentation': {'description': 'A page or document about '
                                                         'this Data Service',
                                          'inlined_as_list': True,
                                          'multivalued': True,
                                          'name': 'documentation',
                                          'range': 'Document',
                                          'required': False,
                                          'slot_uri': 'foaf:page'},
                        'endpoint_URL': {'description': 'The root location or primary '
                                                        'endpoint of the service (an '
                                                        'IRI).',
                                         'inlined_as_list': True,
                                         'multivalued': True,
                                         'name': 'endpoint_URL',
                                         'range': 'Resource',
                                         'required': True,
                                         'slot_uri': 'dcat:endpointURL'},
                        'endpoint_description': {'description': 'A description of the '
                                                                'services available '
                                                                'via the end-points, '
                                                                'including their '
                                                                'operations, '
                                                                'parameters etc.',
                                                 'inlined_as_list': True,
                                                 'multivalued': True,
                                                 'name': 'endpoint_description',
                                                 'range': 'Resource',
                                                 'recommended': True,
                                                 'required': False,
                                                 'slot_uri': 'dcat:endpointDescription'},
                        'format': {'description': 'The structure that can be returned '
                                                  'by querying the endpointURL.',
                                   'inlined_as_list': True,
                                   'multivalued': True,
                                   'name': 'format',
                                   'range': 'MediaTypeOrExtent',
                                   'required': False,
                                   'slot_uri': 'dcterms:format'},
                        'keyword': {'description': 'A keyword or tag describing the '
                                                   'Data Service.',
                                    'inlined_as_list': True,
                                    'multivalued': True,
                                    'name': 'keyword',
                                    'range': 'string',
                                    'recommended': True,
                                    'required': False,
                                    'slot_uri': 'dcat:keyword'},
                        'landing_page': {'description': 'A web page that provides '
                                                        'access to the Data Service '
                                                        'and/or additional '
                                                        'information.',
                                         'inlined_as_list': True,
                                         'multivalued': True,
                                         'name': 'landing_page',
                                         'range': 'Document',
                                         'required': False,
                                         'slot_uri': 'dcat:landingPage'},
                        'licence': {'description': 'A licence under which the Data '
                                                   'service is made available.',
                                    'inlined_as_list': True,
                                    'multivalued': False,
                                    'name': 'licence',
                                    'range': 'LicenseDocument',
                                    'required': False,
                                    'slot_uri': 'dcterms:license'},
                        'publisher': {'description': 'An entity (organisation) '
                                                     'responsible for making the Data '
                                                     'Service available.',
                                      'inlined_as_list': True,
                                      'multivalued': False,
                                      'name': 'publisher',
                                      'range': 'Agent',
                                      'required': False,
                                      'slot_uri': 'dcterms:publisher'},
                        'serves_dataset': {'description': 'This property refers to a '
                                                          'collection of data that '
                                                          'this data service can '
                                                          'distribute.',
                                           'inlined_as_list': True,
                                           'multivalued': True,
                                           'name': 'serves_dataset',
                                           'range': 'Dataset',
                                           'required': False,
                                           'slot_uri': 'dcat:servesDataset'},
                        'theme': {'description': 'A category of the Data Service.',
                                  'inlined_as_list': True,
                                  'multivalued': True,
                                  'name': 'theme',
                                  'range': 'Concept',
                                  'recommended': True,
                                  'required': False,
                                  'slot_uri': 'dcat:theme'},
                        'title': {'description': 'A name given to the Data Service.',
                                  'inlined_as_list': True,
                                  'multivalued': True,
                                  'name': 'title',
                                  'range': 'string',
                                  'required': True,
                                  'slot_uri': 'dcterms:title'}}})

    access_rights: Optional[RightsStatement] = Field(default=None, description="""Information regarding access or restrictions based on privacy, security, or other policies.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'], 'slot_uri': 'dcterms:accessRights'} })
    applicable_legislation: Optional[list[LegalResource]] = Field(default=None, description="""The legislation that mandates the creation or management of the Data Service.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution'],
         'slot_uri': 'dcatap:applicableLegislation'} })
    conforms_to: Optional[list[Standard]] = Field(default=None, description="""An established (technical) standard to which the Data Service conforms.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'],
         'recommended': True,
         'slot_uri': 'dcterms:conformsTo'} })
    contact_point: Optional[list[Kind]] = Field(default=None, description="""Contact information that can be used for sending comments about the Data Service.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset', 'DatasetSeries'],
         'recommended': True,
         'slot_uri': 'dcat:contactPoint'} })
    description: Optional[list[str]] = Field(default=None, description="""A free-text account of the Data Service.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    documentation: Optional[list[Document]] = Field(default=None, description="""A page or document about this Data Service""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset', 'Distribution'],
         'slot_uri': 'foaf:page'} })
    endpoint_URL: list[Resource] = Field(default=..., description="""The root location or primary endpoint of the service (an IRI).""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService'], 'slot_uri': 'dcat:endpointURL'} })
    endpoint_description: Optional[list[Resource]] = Field(default=None, description="""A description of the services available via the end-points, including their operations, parameters etc.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService'],
         'recommended': True,
         'slot_uri': 'dcat:endpointDescription'} })
    format: Optional[list[MediaTypeOrExtent]] = Field(default=None, description="""The structure that can be returned by querying the endpointURL.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Distribution'], 'slot_uri': 'dcterms:format'} })
    keyword: Optional[list[str]] = Field(default=None, description="""A keyword or tag describing the Data Service.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'],
         'recommended': True,
         'slot_uri': 'dcat:keyword'} })
    landing_page: Optional[list[Document]] = Field(default=None, description="""A web page that provides access to the Data Service and/or additional information.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'], 'slot_uri': 'dcat:landingPage'} })
    licence: Optional[LicenseDocument] = Field(default=None, description="""A licence under which the Data service is made available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'DataService', 'Distribution'],
         'slot_uri': 'dcterms:license'} })
    publisher: Optional[Agent] = Field(default=None, description="""An entity (organisation) responsible for making the Data Service available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'DataService', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:publisher'} })
    serves_dataset: Optional[list[Dataset]] = Field(default=None, description="""This property refers to a collection of data that this data service can distribute.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService'], 'slot_uri': 'dcat:servesDataset'} })
    theme: Optional[list[Concept]] = Field(default=None, description="""A category of the Data Service.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'],
         'recommended': True,
         'slot_uri': 'dcat:theme'} })
    title: list[str] = Field(default=..., description="""A name given to the Data Service.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })


class Dataset(ConfiguredBaseModel):
    """
    A collection of data, published or curated by a single agent, and available for access or download in one or more representations.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcat:Dataset',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'in_subset': ['domain_agnostic_core'],
         'slot_usage': {'access_rights': {'description': 'Information that indicates '
                                                         'whether the Dataset is '
                                                         'publicly accessible, has '
                                                         'access restrictions or is '
                                                         'not public.',
                                          'inlined_as_list': True,
                                          'multivalued': False,
                                          'name': 'access_rights',
                                          'range': 'RightsStatement',
                                          'required': False,
                                          'slot_uri': 'dcterms:accessRights'},
                        'applicable_legislation': {'description': 'The legislation '
                                                                  'that mandates the '
                                                                  'creation or '
                                                                  'management of the '
                                                                  'Dataset.',
                                                   'inlined_as_list': True,
                                                   'multivalued': True,
                                                   'name': 'applicable_legislation',
                                                   'range': 'LegalResource',
                                                   'required': False,
                                                   'slot_uri': 'dcatap:applicableLegislation'},
                        'conforms_to': {'description': 'An implementing rule or other '
                                                       'specification.',
                                        'inlined_as_list': True,
                                        'multivalued': True,
                                        'name': 'conforms_to',
                                        'range': 'Standard',
                                        'required': False,
                                        'slot_uri': 'dcterms:conformsTo'},
                        'contact_point': {'description': 'Contact information that can '
                                                         'be used for sending comments '
                                                         'about the Dataset.',
                                          'inlined_as_list': True,
                                          'multivalued': True,
                                          'name': 'contact_point',
                                          'range': 'Kind',
                                          'recommended': True,
                                          'required': False,
                                          'slot_uri': 'dcat:contactPoint'},
                        'creator': {'description': 'An entity responsible for '
                                                   'producing the dataset.',
                                    'inlined_as_list': True,
                                    'multivalued': True,
                                    'name': 'creator',
                                    'range': 'Agent',
                                    'required': False,
                                    'slot_uri': 'dcterms:creator'},
                        'dataset_distribution': {'description': 'An available '
                                                                'Distribution for the '
                                                                'Dataset.',
                                                 'inlined_as_list': True,
                                                 'multivalued': True,
                                                 'name': 'dataset_distribution',
                                                 'range': 'Distribution',
                                                 'required': False,
                                                 'slot_uri': 'dcat:distribution'},
                        'description': {'description': 'A free-text account of the '
                                                       'Dataset.',
                                        'inlined_as_list': True,
                                        'multivalued': True,
                                        'name': 'description',
                                        'range': 'string',
                                        'required': True,
                                        'slot_uri': 'dcterms:description'},
                        'documentation': {'description': 'A page or document about '
                                                         'this Dataset.',
                                          'inlined_as_list': True,
                                          'multivalued': True,
                                          'name': 'documentation',
                                          'range': 'Document',
                                          'required': False,
                                          'slot_uri': 'foaf:page'},
                        'frequency': {'description': 'The frequency at which the '
                                                     'Dataset is updated.',
                                      'inlined_as_list': False,
                                      'multivalued': False,
                                      'name': 'frequency',
                                      'range': 'Frequency',
                                      'required': False,
                                      'slot_uri': 'dcterms:accrualPeriodicity'},
                        'geographical_coverage': {'description': 'A geographic region '
                                                                 'that is covered by '
                                                                 'the Dataset.',
                                                  'inlined_as_list': True,
                                                  'multivalued': True,
                                                  'name': 'geographical_coverage',
                                                  'range': 'Location',
                                                  'required': False,
                                                  'slot_uri': 'dcterms:spatial'},
                        'has_version': {'description': 'A related Dataset that is a '
                                                       'version, edition, or '
                                                       'adaptation of the described '
                                                       'Dataset.',
                                        'inlined_as_list': True,
                                        'multivalued': True,
                                        'name': 'has_version',
                                        'range': 'Dataset',
                                        'required': False,
                                        'slot_uri': 'dcat:hasVersion'},
                        'identifier': {'description': 'The main identifier for the '
                                                      'Dataset, e.g. the URI or other '
                                                      'unique identifier in the '
                                                      'context of the Catalogue.',
                                       'inlined_as_list': True,
                                       'multivalued': True,
                                       'name': 'identifier',
                                       'range': 'string',
                                       'required': False,
                                       'slot_uri': 'dcterms:identifier'},
                        'in_series': {'description': 'A dataset series of which the '
                                                     'dataset is part.',
                                      'inlined_as_list': True,
                                      'multivalued': True,
                                      'name': 'in_series',
                                      'range': 'DatasetSeries',
                                      'required': False,
                                      'slot_uri': 'dcat:inSeries'},
                        'is_referenced_by': {'description': 'A related resource, such '
                                                            'as a publication, that '
                                                            'references, cites, or '
                                                            'otherwise points to the '
                                                            'dataset.',
                                             'inlined_as_list': True,
                                             'multivalued': True,
                                             'name': 'is_referenced_by',
                                             'range': 'Resource',
                                             'required': False,
                                             'slot_uri': 'dcterms:isReferencedBy'},
                        'keyword': {'description': 'A keyword or tag describing the '
                                                   'Dataset.',
                                    'inlined_as_list': True,
                                    'multivalued': True,
                                    'name': 'keyword',
                                    'range': 'string',
                                    'recommended': True,
                                    'required': False,
                                    'slot_uri': 'dcat:keyword'},
                        'landing_page': {'description': 'A web page that provides '
                                                        'access to the Dataset, its '
                                                        'Distributions and/or '
                                                        'additional information.',
                                         'inlined_as_list': True,
                                         'multivalued': True,
                                         'name': 'landing_page',
                                         'range': 'Document',
                                         'required': False,
                                         'slot_uri': 'dcat:landingPage'},
                        'language': {'description': 'A language of the Dataset.',
                                     'inlined_as_list': True,
                                     'multivalued': True,
                                     'name': 'language',
                                     'range': 'LinguisticSystem',
                                     'required': False,
                                     'slot_uri': 'dcterms:language'},
                        'modification_date': {'description': 'The most recent date on '
                                                             'which the Dataset was '
                                                             'changed or modified.',
                                              'inlined_as_list': False,
                                              'multivalued': False,
                                              'name': 'modification_date',
                                              'range': 'date',
                                              'required': False,
                                              'slot_uri': 'dcterms:modified'},
                        'other_identifier': {'description': 'A secondary identifier of '
                                                            'the Dataset',
                                             'inlined_as_list': True,
                                             'multivalued': True,
                                             'name': 'other_identifier',
                                             'range': 'Identifier',
                                             'required': False,
                                             'slot_uri': 'adms:identifier'},
                        'provenance': {'description': 'A statement about the lineage '
                                                      'of a Dataset.',
                                       'inlined_as_list': True,
                                       'multivalued': True,
                                       'name': 'provenance',
                                       'range': 'ProvenanceStatement',
                                       'required': False,
                                       'slot_uri': 'dcterms:provenance'},
                        'publisher': {'description': 'An entity (organisation) '
                                                     'responsible for making the '
                                                     'Dataset available.',
                                      'inlined_as_list': True,
                                      'multivalued': False,
                                      'name': 'publisher',
                                      'range': 'Agent',
                                      'required': False,
                                      'slot_uri': 'dcterms:publisher'},
                        'qualified_attribution': {'description': 'An Agent having some '
                                                                 'form of '
                                                                 'responsibility for '
                                                                 'the resource.',
                                                  'inlined_as_list': True,
                                                  'multivalued': True,
                                                  'name': 'qualified_attribution',
                                                  'range': 'Attribution',
                                                  'required': False,
                                                  'slot_uri': 'prov:qualifiedAttribution'},
                        'qualified_relation': {'description': 'A description of a '
                                                              'relationship with '
                                                              'another resource.',
                                               'inlined_as_list': True,
                                               'multivalued': True,
                                               'name': 'qualified_relation',
                                               'range': 'Relationship',
                                               'required': False,
                                               'slot_uri': 'dcat:qualifiedRelation'},
                        'related_resource': {'description': 'A related resource.',
                                             'inlined_as_list': True,
                                             'multivalued': True,
                                             'name': 'related_resource',
                                             'range': 'Resource',
                                             'required': False,
                                             'slot_uri': 'dcterms:relation'},
                        'release_date': {'description': 'The date of formal issuance '
                                                        '(e.g., publication) of the '
                                                        'Dataset.',
                                         'inlined_as_list': False,
                                         'multivalued': False,
                                         'name': 'release_date',
                                         'range': 'date',
                                         'required': False,
                                         'slot_uri': 'dcterms:issued'},
                        'sample': {'description': 'A sample distribution of the '
                                                  'dataset.',
                                   'inlined_as_list': True,
                                   'multivalued': True,
                                   'name': 'sample',
                                   'range': 'Distribution',
                                   'required': False,
                                   'slot_uri': 'adms:sample'},
                        'source': {'description': 'A related Dataset from which the '
                                                  'described Dataset is derived.',
                                   'inlined_as_list': True,
                                   'multivalued': True,
                                   'name': 'source',
                                   'range': 'Dataset',
                                   'required': False,
                                   'slot_uri': 'dcterms:source'},
                        'spatial_resolution': {'description': 'The minimum spatial '
                                                              'separation resolvable '
                                                              'in a dataset, measured '
                                                              'in meters.',
                                               'inlined_as_list': False,
                                               'multivalued': False,
                                               'name': 'spatial_resolution',
                                               'range': 'decimal',
                                               'required': False,
                                               'slot_uri': 'dcat:spatialResolutionInMeters'},
                        'temporal_coverage': {'description': 'A temporal period that '
                                                             'the Dataset covers.',
                                              'inlined_as_list': True,
                                              'multivalued': True,
                                              'name': 'temporal_coverage',
                                              'range': 'PeriodOfTime',
                                              'required': False,
                                              'slot_uri': 'dcterms:temporal'},
                        'temporal_resolution': {'description': 'The minimum time '
                                                               'period resolvable in '
                                                               'the dataset.',
                                                'inlined_as_list': True,
                                                'multivalued': False,
                                                'name': 'temporal_resolution',
                                                'range': 'duration',
                                                'required': False,
                                                'slot_uri': 'dcat:temporalResolution'},
                        'theme': {'description': 'A category of the Dataset.',
                                  'inlined_as_list': True,
                                  'multivalued': True,
                                  'name': 'theme',
                                  'range': 'Concept',
                                  'recommended': True,
                                  'required': False,
                                  'slot_uri': 'dcat:theme'},
                        'title': {'description': 'A name given to the Dataset.',
                                  'inlined_as_list': True,
                                  'multivalued': True,
                                  'name': 'title',
                                  'range': 'string',
                                  'required': True,
                                  'slot_uri': 'dcterms:title'},
                        'type': {'description': 'A type of the Dataset.',
                                 'inlined_as_list': True,
                                 'multivalued': True,
                                 'name': 'type',
                                 'range': 'Concept',
                                 'required': False,
                                 'slot_uri': 'dcterms:type'},
                        'version': {'description': 'The version indicator (name or '
                                                   'identifier) of a resource.',
                                    'inlined_as_list': True,
                                    'multivalued': False,
                                    'name': 'version',
                                    'range': 'string',
                                    'required': False,
                                    'slot_uri': 'dcat:version'},
                        'version_notes': {'description': 'A description of the '
                                                         'differences between this '
                                                         'version and a previous '
                                                         'version of the Dataset.',
                                          'inlined_as_list': True,
                                          'multivalued': True,
                                          'name': 'version_notes',
                                          'range': 'string',
                                          'required': False,
                                          'slot_uri': 'adms:versionNotes'},
                        'was_generated_by': {'description': 'An activity that '
                                                            'generated, or provides '
                                                            'the business context for, '
                                                            'the creation of the '
                                                            'dataset.',
                                             'inlined_as_list': True,
                                             'multivalued': True,
                                             'name': 'was_generated_by',
                                             'notes': ['stricter than DCAT-AP'],
                                             'range': 'DataGeneratingActivity',
                                             'required': True,
                                             'slot_uri': 'prov:wasGeneratedBy'}}})

    access_rights: Optional[RightsStatement] = Field(default=None, description="""Information that indicates whether the Dataset is publicly accessible, has access restrictions or is not public.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'], 'slot_uri': 'dcterms:accessRights'} })
    applicable_legislation: Optional[list[LegalResource]] = Field(default=None, description="""The legislation that mandates the creation or management of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution'],
         'slot_uri': 'dcatap:applicableLegislation'} })
    conforms_to: Optional[list[Standard]] = Field(default=None, description="""An implementing rule or other specification.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'], 'slot_uri': 'dcterms:conformsTo'} })
    contact_point: Optional[list[Kind]] = Field(default=None, description="""Contact information that can be used for sending comments about the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset', 'DatasetSeries'],
         'recommended': True,
         'slot_uri': 'dcat:contactPoint'} })
    creator: Optional[list[Agent]] = Field(default=None, description="""An entity responsible for producing the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset'], 'slot_uri': 'dcterms:creator'} })
    dataset_distribution: Optional[list[Distribution]] = Field(default=None, description="""An available Distribution for the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:distribution'} })
    description: list[str] = Field(default=..., description="""A free-text account of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    documentation: Optional[list[Document]] = Field(default=None, description="""A page or document about this Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset', 'Distribution'],
         'slot_uri': 'foaf:page'} })
    frequency: Optional[Frequency] = Field(default=None, description="""The frequency at which the Dataset is updated.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:accrualPeriodicity'} })
    geographical_coverage: Optional[list[Location]] = Field(default=None, description="""A geographic region that is covered by the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:spatial'} })
    has_version: Optional[list[Dataset]] = Field(default=None, description="""A related Dataset that is a version, edition, or adaptation of the described Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:hasVersion'} })
    identifier: Optional[list[str]] = Field(default=None, description="""The main identifier for the Dataset, e.g. the URI or other unique identifier in the context of the Catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:identifier'} })
    in_series: Optional[list[DatasetSeries]] = Field(default=None, description="""A dataset series of which the dataset is part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:inSeries'} })
    is_referenced_by: Optional[list[Resource]] = Field(default=None, description="""A related resource, such as a publication, that references, cites, or otherwise points to the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:isReferencedBy'} })
    keyword: Optional[list[str]] = Field(default=None, description="""A keyword or tag describing the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'],
         'recommended': True,
         'slot_uri': 'dcat:keyword'} })
    landing_page: Optional[list[Document]] = Field(default=None, description="""A web page that provides access to the Dataset, its Distributions and/or additional information.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'], 'slot_uri': 'dcat:landingPage'} })
    language: Optional[list[LinguisticSystem]] = Field(default=None, description="""A language of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'CatalogueRecord', 'Dataset', 'Distribution'],
         'slot_uri': 'dcterms:language'} })
    modification_date: Optional[date] = Field(default=None, description="""The most recent date on which the Dataset was changed or modified.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue',
                       'CatalogueRecord',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution'],
         'slot_uri': 'dcterms:modified'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""A secondary identifier of the Dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'slot_uri': 'adms:identifier'} })
    provenance: Optional[list[ProvenanceStatement]] = Field(default=None, description="""A statement about the lineage of a Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:provenance'} })
    publisher: Optional[Agent] = Field(default=None, description="""An entity (organisation) responsible for making the Dataset available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'DataService', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:publisher'} })
    qualified_attribution: Optional[list[Attribution]] = Field(default=None, description="""An Agent having some form of responsibility for the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'prov:qualifiedAttribution'} })
    qualified_relation: Optional[list[Relationship]] = Field(default=None, description="""A description of a relationship with another resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:qualifiedRelation'} })
    related_resource: Optional[list[Resource]] = Field(default=None, description="""A related resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:relation'} })
    release_date: Optional[date] = Field(default=None, description="""The date of formal issuance (e.g., publication) of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries', 'Distribution'],
         'slot_uri': 'dcterms:issued'} })
    sample: Optional[list[Distribution]] = Field(default=None, description="""A sample distribution of the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'adms:sample'} })
    source: Optional[list[Dataset]] = Field(default=None, description="""A related Dataset from which the described Dataset is derived.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:source'} })
    spatial_resolution: Optional[Decimal] = Field(default=None, description="""The minimum spatial separation resolvable in a dataset, measured in meters.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'Distribution'],
         'slot_uri': 'dcat:spatialResolutionInMeters'} })
    temporal_coverage: Optional[list[PeriodOfTime]] = Field(default=None, description="""A temporal period that the Dataset covers.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:temporal'} })
    temporal_resolution: Optional[str] = Field(default=None, description="""The minimum time period resolvable in the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'Distribution'],
         'slot_uri': 'dcat:temporalResolution'} })
    theme: Optional[list[Concept]] = Field(default=None, description="""A category of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'],
         'recommended': True,
         'slot_uri': 'dcat:theme'} })
    title: list[str] = Field(default=..., description="""A name given to the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    type: Optional[list[Concept]] = Field(default=None, description="""A type of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    version: Optional[str] = Field(default=None, description="""The version indicator (name or identifier) of a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:version'} })
    version_notes: Optional[list[str]] = Field(default=None, description="""A description of the differences between this version and a previous version of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'adms:versionNotes'} })
    was_generated_by: list[DataGeneratingActivity] = Field(default=..., description="""An activity that generated, or provides the business context for, the creation of the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'EvaluatedEntity'],
         'notes': ['stricter than DCAT-AP'],
         'slot_uri': 'prov:wasGeneratedBy'} })
    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    is_about_entity: Optional[list[EvaluatedEntity]] = Field(default=None, description="""A slot to provide the EvaluatedEntity a Dataset is about.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'],
         'exact_mappings': ['IAO:0000136'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:subject'} })
    is_about_activity: Optional[list[EvaluatedActivity]] = Field(default=None, description="""A slot to provide the EvaluatedActivity a Dataset is about.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'],
         'exact_mappings': ['IAO:0000136'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:subject'} })


class AnalysisDataset(Dataset):
    """
    A Dataset that was generated by an analysis of some previously generated data. For example, a dataset that contains the data of an assignment of a chemical structure to a sample based on the spectral data obtained from the sample is an AnalyticalDataset.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcat:Dataset',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'in_subset': ['domain_agnostic_core'],
         'slot_usage': {'was_generated_by': {'inlined_as_list': True,
                                             'multivalued': True,
                                             'name': 'was_generated_by',
                                             'range': 'DataAnalysis'}}})

    access_rights: Optional[RightsStatement] = Field(default=None, description="""Information that indicates whether the Dataset is publicly accessible, has access restrictions or is not public.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'], 'slot_uri': 'dcterms:accessRights'} })
    applicable_legislation: Optional[list[LegalResource]] = Field(default=None, description="""The legislation that mandates the creation or management of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution'],
         'slot_uri': 'dcatap:applicableLegislation'} })
    conforms_to: Optional[list[Standard]] = Field(default=None, description="""An implementing rule or other specification.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'], 'slot_uri': 'dcterms:conformsTo'} })
    contact_point: Optional[list[Kind]] = Field(default=None, description="""Contact information that can be used for sending comments about the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset', 'DatasetSeries'],
         'recommended': True,
         'slot_uri': 'dcat:contactPoint'} })
    creator: Optional[list[Agent]] = Field(default=None, description="""An entity responsible for producing the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset'], 'slot_uri': 'dcterms:creator'} })
    dataset_distribution: Optional[list[Distribution]] = Field(default=None, description="""An available Distribution for the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:distribution'} })
    description: list[str] = Field(default=..., description="""A free-text account of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    documentation: Optional[list[Document]] = Field(default=None, description="""A page or document about this Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset', 'Distribution'],
         'slot_uri': 'foaf:page'} })
    frequency: Optional[Frequency] = Field(default=None, description="""The frequency at which the Dataset is updated.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:accrualPeriodicity'} })
    geographical_coverage: Optional[list[Location]] = Field(default=None, description="""A geographic region that is covered by the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:spatial'} })
    has_version: Optional[list[Dataset]] = Field(default=None, description="""A related Dataset that is a version, edition, or adaptation of the described Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:hasVersion'} })
    identifier: Optional[list[str]] = Field(default=None, description="""The main identifier for the Dataset, e.g. the URI or other unique identifier in the context of the Catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:identifier'} })
    in_series: Optional[list[DatasetSeries]] = Field(default=None, description="""A dataset series of which the dataset is part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:inSeries'} })
    is_referenced_by: Optional[list[Resource]] = Field(default=None, description="""A related resource, such as a publication, that references, cites, or otherwise points to the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:isReferencedBy'} })
    keyword: Optional[list[str]] = Field(default=None, description="""A keyword or tag describing the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'],
         'recommended': True,
         'slot_uri': 'dcat:keyword'} })
    landing_page: Optional[list[Document]] = Field(default=None, description="""A web page that provides access to the Dataset, its Distributions and/or additional information.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'], 'slot_uri': 'dcat:landingPage'} })
    language: Optional[list[LinguisticSystem]] = Field(default=None, description="""A language of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'CatalogueRecord', 'Dataset', 'Distribution'],
         'slot_uri': 'dcterms:language'} })
    modification_date: Optional[date] = Field(default=None, description="""The most recent date on which the Dataset was changed or modified.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue',
                       'CatalogueRecord',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution'],
         'slot_uri': 'dcterms:modified'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""A secondary identifier of the Dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'slot_uri': 'adms:identifier'} })
    provenance: Optional[list[ProvenanceStatement]] = Field(default=None, description="""A statement about the lineage of a Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:provenance'} })
    publisher: Optional[Agent] = Field(default=None, description="""An entity (organisation) responsible for making the Dataset available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'DataService', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:publisher'} })
    qualified_attribution: Optional[list[Attribution]] = Field(default=None, description="""An Agent having some form of responsibility for the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'prov:qualifiedAttribution'} })
    qualified_relation: Optional[list[Relationship]] = Field(default=None, description="""A description of a relationship with another resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:qualifiedRelation'} })
    related_resource: Optional[list[Resource]] = Field(default=None, description="""A related resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:relation'} })
    release_date: Optional[date] = Field(default=None, description="""The date of formal issuance (e.g., publication) of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries', 'Distribution'],
         'slot_uri': 'dcterms:issued'} })
    sample: Optional[list[Distribution]] = Field(default=None, description="""A sample distribution of the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'adms:sample'} })
    source: Optional[list[Dataset]] = Field(default=None, description="""A related Dataset from which the described Dataset is derived.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:source'} })
    spatial_resolution: Optional[Decimal] = Field(default=None, description="""The minimum spatial separation resolvable in a dataset, measured in meters.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'Distribution'],
         'slot_uri': 'dcat:spatialResolutionInMeters'} })
    temporal_coverage: Optional[list[PeriodOfTime]] = Field(default=None, description="""A temporal period that the Dataset covers.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:temporal'} })
    temporal_resolution: Optional[str] = Field(default=None, description="""The minimum time period resolvable in the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'Distribution'],
         'slot_uri': 'dcat:temporalResolution'} })
    theme: Optional[list[Concept]] = Field(default=None, description="""A category of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'],
         'recommended': True,
         'slot_uri': 'dcat:theme'} })
    title: list[str] = Field(default=..., description="""A name given to the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    type: Optional[list[Concept]] = Field(default=None, description="""A type of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    version: Optional[str] = Field(default=None, description="""The version indicator (name or identifier) of a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:version'} })
    version_notes: Optional[list[str]] = Field(default=None, description="""A description of the differences between this version and a previous version of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'adms:versionNotes'} })
    was_generated_by: list[DataAnalysis] = Field(default=..., description="""An activity that generated, or provides the business context for, the creation of the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'EvaluatedEntity'],
         'notes': ['stricter than DCAT-AP'],
         'slot_uri': 'prov:wasGeneratedBy'} })
    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    is_about_entity: Optional[list[EvaluatedEntity]] = Field(default=None, description="""A slot to provide the EvaluatedEntity a Dataset is about.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'],
         'exact_mappings': ['IAO:0000136'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:subject'} })
    is_about_activity: Optional[list[EvaluatedActivity]] = Field(default=None, description="""A slot to provide the EvaluatedActivity a Dataset is about.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'],
         'exact_mappings': ['IAO:0000136'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:subject'} })


class DatasetSeries(ConfiguredBaseModel):
    """
    See [DCAT-AP specs:DatasetSeries](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#DatasetSeries)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcat:DatasetSeries',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'slot_usage': {'applicable_legislation': {'description': 'The legislation '
                                                                  'that mandates the '
                                                                  'creation or '
                                                                  'management of the '
                                                                  'Dataset Series.',
                                                   'inlined_as_list': True,
                                                   'multivalued': True,
                                                   'name': 'applicable_legislation',
                                                   'range': 'LegalResource',
                                                   'required': False,
                                                   'slot_uri': 'dcatap:applicableLegislation'},
                        'contact_point': {'description': 'Contact information that can '
                                                         'be used for sending comments '
                                                         'about the Dataset Series.',
                                          'inlined_as_list': True,
                                          'multivalued': True,
                                          'name': 'contact_point',
                                          'range': 'Kind',
                                          'required': False,
                                          'slot_uri': 'dcat:contactPoint'},
                        'description': {'description': 'A free-text account of the '
                                                       'Dataset Series.',
                                        'inlined_as_list': True,
                                        'multivalued': True,
                                        'name': 'description',
                                        'range': 'string',
                                        'required': True,
                                        'slot_uri': 'dcterms:description'},
                        'frequency': {'description': 'The frequency at which the '
                                                     'Dataset Series is updated.',
                                      'inlined_as_list': False,
                                      'multivalued': False,
                                      'name': 'frequency',
                                      'range': 'Frequency',
                                      'required': False,
                                      'slot_uri': 'dcterms:accrualPeriodicity'},
                        'geographical_coverage': {'description': 'A geographic region '
                                                                 'that is covered by '
                                                                 'the Dataset Series.',
                                                  'inlined_as_list': True,
                                                  'multivalued': True,
                                                  'name': 'geographical_coverage',
                                                  'range': 'Location',
                                                  'required': False,
                                                  'slot_uri': 'dcterms:spatial'},
                        'modification_date': {'description': 'The most recent date on '
                                                             'which the Dataset Series '
                                                             'was changed or modified.',
                                              'inlined_as_list': False,
                                              'multivalued': False,
                                              'name': 'modification_date',
                                              'range': 'date',
                                              'required': False,
                                              'slot_uri': 'dcterms:modified'},
                        'publisher': {'description': 'An entity (organisation) '
                                                     'responsible for ensuring the '
                                                     'coherency of the Dataset Series ',
                                      'inlined_as_list': True,
                                      'multivalued': False,
                                      'name': 'publisher',
                                      'range': 'Agent',
                                      'required': False,
                                      'slot_uri': 'dcterms:publisher'},
                        'release_date': {'description': 'The date of formal issuance '
                                                        '(e.g., publication) of the '
                                                        'Dataset Series.',
                                         'inlined_as_list': False,
                                         'multivalued': False,
                                         'name': 'release_date',
                                         'range': 'date',
                                         'required': False,
                                         'slot_uri': 'dcterms:issued'},
                        'temporal_coverage': {'description': 'A temporal period that '
                                                             'the Dataset Series '
                                                             'covers.',
                                              'inlined_as_list': True,
                                              'multivalued': True,
                                              'name': 'temporal_coverage',
                                              'range': 'PeriodOfTime',
                                              'required': False,
                                              'slot_uri': 'dcterms:temporal'},
                        'title': {'description': 'A name given to the Dataset Series.',
                                  'inlined_as_list': True,
                                  'multivalued': True,
                                  'name': 'title',
                                  'range': 'string',
                                  'required': True,
                                  'slot_uri': 'dcterms:title'}}})

    applicable_legislation: Optional[list[LegalResource]] = Field(default=None, description="""The legislation that mandates the creation or management of the Dataset Series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution'],
         'slot_uri': 'dcatap:applicableLegislation'} })
    contact_point: Optional[list[Kind]] = Field(default=None, description="""Contact information that can be used for sending comments about the Dataset Series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcat:contactPoint'} })
    description: list[str] = Field(default=..., description="""A free-text account of the Dataset Series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    frequency: Optional[Frequency] = Field(default=None, description="""The frequency at which the Dataset Series is updated.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:accrualPeriodicity'} })
    geographical_coverage: Optional[list[Location]] = Field(default=None, description="""A geographic region that is covered by the Dataset Series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:spatial'} })
    modification_date: Optional[date] = Field(default=None, description="""The most recent date on which the Dataset Series was changed or modified.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue',
                       'CatalogueRecord',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution'],
         'slot_uri': 'dcterms:modified'} })
    publisher: Optional[Agent] = Field(default=None, description="""An entity (organisation) responsible for ensuring the coherency of the Dataset Series """, json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'DataService', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:publisher'} })
    release_date: Optional[date] = Field(default=None, description="""The date of formal issuance (e.g., publication) of the Dataset Series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries', 'Distribution'],
         'slot_uri': 'dcterms:issued'} })
    temporal_coverage: Optional[list[PeriodOfTime]] = Field(default=None, description="""A temporal period that the Dataset Series covers.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:temporal'} })
    title: list[str] = Field(default=..., description="""A name given to the Dataset Series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })


class DefinedTerm(ConfiguredBaseModel):
    """
    A word, name, acronym or phrase that is defined in a controlled vocabulary (CV) and that is used to provide an additional rdf:type or dcterms:type of a class within this schema.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'schema:DefinedTerm',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'in_subset': ['domain_agnostic_core'],
         'slot_usage': {'title': {'name': 'title', 'slot_uri': 'schema:name'}}})

    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'schema:name'} })
    from_CV: Optional[str] = Field(default=None, description="""The URL of the controlled vocabulary.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DefinedTerm'], 'slot_uri': 'schema:inDefinedTermSet'} })


class Device(AgenticEntity):
    """
    A material instrument that is designed to perform a function primarily by means of its mechanical or electrical nature.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'aliases': ['hardware instrument'],
         'class_uri': 'prov:Agent',
         'exact_mappings': ['epos:Equipment',
                            'OBI:0000968',
                            'http://purl.obolibrary.org/obo/NCIT_C62103',
                            'http://semanticscience.org/resource/SIO_000956',
                            'http://purl.allotrope.org/ontologies/equipment#AFE_0000354'],
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'in_subset': ['domain_agnostic_core'],
         'slot_usage': {'has_part': {'description': 'The slot to specify parts of a '
                                                    'Device that are themselves '
                                                    'Devices.',
                                     'inlined': True,
                                     'inlined_as_list': True,
                                     'multivalued': True,
                                     'name': 'has_part',
                                     'range': 'Device'},
                        'other_identifier': {'description': 'A slot to provide a '
                                                            'secondary identifier for '
                                                            'a Device.',
                                             'inlined_as_list': True,
                                             'multivalued': True,
                                             'name': 'other_identifier',
                                             'range': 'Identifier',
                                             'required': False}}})

    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""A slot to provide a secondary identifier for a Device.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'slot_uri': 'adms:identifier'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[QuantitativeAttribute]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_part: Optional[list[Device]] = Field(default=None, description="""The slot to specify parts of a Device that are themselves Devices.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'slot_uri': 'dcterms:hasPart'} })
    part_of: Optional[list[AgenticEntity]] = Field(default=None, description="""The slot to provide the AgenticEntity of which theAgenticEntity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class Distribution(ConfiguredBaseModel):
    """
    See [DCAT-AP specs:Distribution](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Distribution)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcat:Distribution',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'slot_usage': {'access_URL': {'description': 'A URL that gives access to a '
                                                      'Distribution of the Dataset.',
                                       'inlined_as_list': True,
                                       'multivalued': True,
                                       'name': 'access_URL',
                                       'range': 'Resource',
                                       'required': True,
                                       'slot_uri': 'dcat:accessURL'},
                        'access_service': {'description': 'A data service that gives '
                                                          'access to the distribution '
                                                          'of the dataset.',
                                           'inlined_as_list': True,
                                           'multivalued': True,
                                           'name': 'access_service',
                                           'range': 'DataService',
                                           'required': False,
                                           'slot_uri': 'dcat:accessService'},
                        'applicable_legislation': {'description': 'The legislation '
                                                                  'that mandates the '
                                                                  'creation or '
                                                                  'management of the '
                                                                  'Distribution.',
                                                   'inlined_as_list': True,
                                                   'multivalued': True,
                                                   'name': 'applicable_legislation',
                                                   'range': 'LegalResource',
                                                   'required': False,
                                                   'slot_uri': 'dcatap:applicableLegislation'},
                        'availability': {'description': 'An indication how long it is '
                                                        'planned to keep the '
                                                        'Distribution of the Dataset '
                                                        'available.',
                                         'inlined_as_list': False,
                                         'multivalued': False,
                                         'name': 'availability',
                                         'range': 'Concept',
                                         'recommended': True,
                                         'required': False,
                                         'slot_uri': 'dcatap:availability'},
                        'byte_size': {'description': 'The size of a Distribution in '
                                                     'bytes.',
                                      'inlined_as_list': False,
                                      'multivalued': False,
                                      'name': 'byte_size',
                                      'range': 'nonNegativeInteger',
                                      'required': False,
                                      'slot_uri': 'dcat:byteSize'},
                        'checksum': {'description': 'A mechanism that can be used to '
                                                    'verify that the contents of a '
                                                    'distribution have not changed.',
                                     'inlined_as_list': True,
                                     'multivalued': False,
                                     'name': 'checksum',
                                     'range': 'Checksum',
                                     'required': False,
                                     'slot_uri': 'spdx:checksum'},
                        'compression_format': {'description': 'The format of the file '
                                                              'in which the data is '
                                                              'contained in a '
                                                              'compressed form, e.g. '
                                                              'to reduce the size of '
                                                              'the downloadable file.',
                                               'inlined_as_list': True,
                                               'multivalued': False,
                                               'name': 'compression_format',
                                               'range': 'MediaType',
                                               'required': False,
                                               'slot_uri': 'dcat:compressFormat'},
                        'description': {'description': 'A free-text account of the '
                                                       'Distribution.',
                                        'inlined_as_list': True,
                                        'multivalued': True,
                                        'name': 'description',
                                        'range': 'string',
                                        'recommended': True,
                                        'required': False,
                                        'slot_uri': 'dcterms:description'},
                        'documentation': {'description': 'A page or document about '
                                                         'this Distribution.',
                                          'inlined_as_list': True,
                                          'multivalued': True,
                                          'name': 'documentation',
                                          'range': 'Document',
                                          'required': False,
                                          'slot_uri': 'foaf:page'},
                        'download_URL': {'description': 'A URL that is a direct link '
                                                        'to a downloadable file in a '
                                                        'given format.',
                                         'inlined_as_list': True,
                                         'multivalued': True,
                                         'name': 'download_URL',
                                         'range': 'Resource',
                                         'required': False,
                                         'slot_uri': 'dcat:downloadURL'},
                        'format': {'description': 'The file format of the '
                                                  'Distribution.',
                                   'inlined_as_list': True,
                                   'multivalued': False,
                                   'name': 'format',
                                   'range': 'MediaTypeOrExtent',
                                   'recommended': True,
                                   'required': False,
                                   'slot_uri': 'dcterms:format'},
                        'has_policy': {'description': 'The policy expressing the '
                                                      'rights associated with the '
                                                      'distribution if using the '
                                                      '[[ODRL]] vocabulary.',
                                       'inlined_as_list': True,
                                       'multivalued': False,
                                       'name': 'has_policy',
                                       'range': 'Policy',
                                       'required': False,
                                       'slot_uri': 'odrl:hasPolicy'},
                        'language': {'description': 'A language used in the '
                                                    'Distribution.',
                                     'inlined_as_list': True,
                                     'multivalued': True,
                                     'name': 'language',
                                     'range': 'LinguisticSystem',
                                     'required': False,
                                     'slot_uri': 'dcterms:language'},
                        'licence': {'description': 'A licence under which the '
                                                   'Distribution is made available.',
                                    'inlined_as_list': True,
                                    'multivalued': False,
                                    'name': 'licence',
                                    'range': 'LicenseDocument',
                                    'required': False,
                                    'slot_uri': 'dcterms:license'},
                        'linked_schemas': {'description': 'An established schema to '
                                                          'which the described '
                                                          'Distribution conforms.',
                                           'inlined_as_list': True,
                                           'multivalued': True,
                                           'name': 'linked_schemas',
                                           'range': 'Standard',
                                           'required': False,
                                           'slot_uri': 'dcterms:conformsTo'},
                        'media_type': {'description': 'The media type of the '
                                                      'Distribution as defined in the '
                                                      'official register of media '
                                                      'types managed by IANA.',
                                       'inlined_as_list': False,
                                       'multivalued': False,
                                       'name': 'media_type',
                                       'range': 'MediaType',
                                       'required': False,
                                       'slot_uri': 'dcat:mediaType'},
                        'modification_date': {'description': 'The most recent date on '
                                                             'which the Distribution '
                                                             'was changed or modified.',
                                              'inlined_as_list': False,
                                              'multivalued': False,
                                              'name': 'modification_date',
                                              'range': 'date',
                                              'required': False,
                                              'slot_uri': 'dcterms:modified'},
                        'packaging_format': {'description': 'The format of the file in '
                                                            'which one or more data '
                                                            'files are grouped '
                                                            'together, e.g. to enable '
                                                            'a set of related files to '
                                                            'be downloaded together.',
                                             'inlined_as_list': True,
                                             'multivalued': False,
                                             'name': 'packaging_format',
                                             'range': 'MediaType',
                                             'required': False,
                                             'slot_uri': 'dcat:packageFormat'},
                        'release_date': {'description': 'The date of formal issuance '
                                                        '(e.g., publication) of the '
                                                        'Distribution.',
                                         'inlined_as_list': False,
                                         'multivalued': False,
                                         'name': 'release_date',
                                         'range': 'date',
                                         'required': False,
                                         'slot_uri': 'dcterms:issued'},
                        'rights': {'description': 'A statement that specifies rights '
                                                  'associated with the Distribution.',
                                   'inlined_as_list': True,
                                   'multivalued': False,
                                   'name': 'rights',
                                   'range': 'RightsStatement',
                                   'required': False,
                                   'slot_uri': 'dcterms:rights'},
                        'spatial_resolution': {'description': 'The minimum spatial '
                                                              'separation resolvable '
                                                              'in a dataset '
                                                              'distribution, measured '
                                                              'in meters.',
                                               'inlined_as_list': False,
                                               'multivalued': False,
                                               'name': 'spatial_resolution',
                                               'range': 'decimal',
                                               'required': False,
                                               'slot_uri': 'dcat:spatialResolutionInMeters'},
                        'status': {'description': 'The status of the distribution in '
                                                  'the context of maturity lifecycle.',
                                   'inlined_as_list': True,
                                   'multivalued': False,
                                   'name': 'status',
                                   'range': 'Concept',
                                   'required': False,
                                   'slot_uri': 'adms:status'},
                        'temporal_resolution': {'description': 'The minimum time '
                                                               'period resolvable in '
                                                               'the dataset '
                                                               'distribution.',
                                                'inlined_as_list': True,
                                                'multivalued': False,
                                                'name': 'temporal_resolution',
                                                'range': 'duration',
                                                'required': False,
                                                'slot_uri': 'dcat:temporalResolution'},
                        'title': {'description': 'A name given to the Distribution.',
                                  'inlined_as_list': True,
                                  'multivalued': True,
                                  'name': 'title',
                                  'range': 'string',
                                  'required': False,
                                  'slot_uri': 'dcterms:title'}}})

    access_URL: list[Resource] = Field(default=..., description="""A URL that gives access to a Distribution of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Distribution'], 'slot_uri': 'dcat:accessURL'} })
    access_service: Optional[list[DataService]] = Field(default=None, description="""A data service that gives access to the distribution of the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Distribution'], 'slot_uri': 'dcat:accessService'} })
    applicable_legislation: Optional[list[LegalResource]] = Field(default=None, description="""The legislation that mandates the creation or management of the Distribution.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution'],
         'slot_uri': 'dcatap:applicableLegislation'} })
    availability: Optional[Concept] = Field(default=None, description="""An indication how long it is planned to keep the Distribution of the Dataset available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Distribution'],
         'recommended': True,
         'slot_uri': 'dcatap:availability'} })
    byte_size: Optional[int] = Field(default=None, description="""The size of a Distribution in bytes.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Distribution'], 'slot_uri': 'dcat:byteSize'} })
    checksum: Optional[Checksum] = Field(default=None, description="""A mechanism that can be used to verify that the contents of a distribution have not changed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Distribution'], 'slot_uri': 'spdx:checksum'} })
    compression_format: Optional[MediaType] = Field(default=None, description="""The format of the file in which the data is contained in a compressed form, e.g. to reduce the size of the downloadable file.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Distribution'], 'slot_uri': 'dcat:compressFormat'} })
    description: Optional[list[str]] = Field(default=None, description="""A free-text account of the Distribution.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'recommended': True,
         'slot_uri': 'dcterms:description'} })
    documentation: Optional[list[Document]] = Field(default=None, description="""A page or document about this Distribution.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset', 'Distribution'],
         'slot_uri': 'foaf:page'} })
    download_URL: Optional[list[Resource]] = Field(default=None, description="""A URL that is a direct link to a downloadable file in a given format.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Distribution'], 'slot_uri': 'dcat:downloadURL'} })
    format: Optional[MediaTypeOrExtent] = Field(default=None, description="""The file format of the Distribution.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Distribution'],
         'recommended': True,
         'slot_uri': 'dcterms:format'} })
    has_policy: Optional[Policy] = Field(default=None, description="""The policy expressing the rights associated with the distribution if using the [[ODRL]] vocabulary.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Distribution'], 'slot_uri': 'odrl:hasPolicy'} })
    language: Optional[list[LinguisticSystem]] = Field(default=None, description="""A language used in the Distribution.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'CatalogueRecord', 'Dataset', 'Distribution'],
         'slot_uri': 'dcterms:language'} })
    licence: Optional[LicenseDocument] = Field(default=None, description="""A licence under which the Distribution is made available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'DataService', 'Distribution'],
         'slot_uri': 'dcterms:license'} })
    linked_schemas: Optional[list[Standard]] = Field(default=None, description="""An established schema to which the described Distribution conforms.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Distribution'], 'slot_uri': 'dcterms:conformsTo'} })
    media_type: Optional[MediaType] = Field(default=None, description="""The media type of the Distribution as defined in the official register of media types managed by IANA.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Distribution'], 'slot_uri': 'dcat:mediaType'} })
    modification_date: Optional[date] = Field(default=None, description="""The most recent date on which the Distribution was changed or modified.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue',
                       'CatalogueRecord',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution'],
         'slot_uri': 'dcterms:modified'} })
    packaging_format: Optional[MediaType] = Field(default=None, description="""The format of the file in which one or more data files are grouped together, e.g. to enable a set of related files to be downloaded together.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Distribution'], 'slot_uri': 'dcat:packageFormat'} })
    release_date: Optional[date] = Field(default=None, description="""The date of formal issuance (e.g., publication) of the Distribution.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries', 'Distribution'],
         'slot_uri': 'dcterms:issued'} })
    rights: Optional[RightsStatement] = Field(default=None, description="""A statement that specifies rights associated with the Distribution.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Distribution'], 'slot_uri': 'dcterms:rights'} })
    spatial_resolution: Optional[Decimal] = Field(default=None, description="""The minimum spatial separation resolvable in a dataset distribution, measured in meters.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'Distribution'],
         'slot_uri': 'dcat:spatialResolutionInMeters'} })
    status: Optional[Concept] = Field(default=None, description="""The status of the distribution in the context of maturity lifecycle.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Distribution'], 'slot_uri': 'adms:status'} })
    temporal_resolution: Optional[str] = Field(default=None, description="""The minimum time period resolvable in the dataset distribution.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'Distribution'],
         'slot_uri': 'dcat:temporalResolution'} })
    title: Optional[list[str]] = Field(default=None, description="""A name given to the Distribution.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })


class Entity(ClassifierMixin):
    """
    A physical, digital, conceptual, or other kind of thing with some fixed aspects; entities may be real or imaginary.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Entity',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'in_subset': ['domain_agnostic_core'],
         'mixins': ['ClassifierMixin'],
         'slot_usage': {'description': {'description': 'The slot to provide a '
                                                       'description for the Entity.',
                                        'name': 'description'},
                        'has_part': {'description': 'A slot to provide a part of the '
                                                    'Entity.',
                                     'inlined_as_list': True,
                                     'multivalued': True,
                                     'name': 'has_part',
                                     'range': 'Entity'},
                        'other_identifier': {'description': 'A slot to provide a '
                                                            'secondary identifier of '
                                                            'the Entity.',
                                             'inlined_as_list': True,
                                             'multivalued': True,
                                             'name': 'other_identifier',
                                             'range': 'Identifier',
                                             'required': False},
                        'part_of': {'description': 'The slot to specify an Entity of '
                                                   'which the Entity is a part.',
                                    'inlined_as_list': True,
                                    'multivalued': True,
                                    'name': 'part_of',
                                    'notes': ['not in DCAT-AP'],
                                    'range': 'Entity'},
                        'title': {'description': 'The slot to provide a title for the '
                                                 'Entity.',
                                  'multivalued': True,
                                  'name': 'title'}}})

    title: Optional[list[str]] = Field(default=None, description="""The slot to provide a title for the Entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""The slot to provide a description for the Entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""A slot to provide a secondary identifier of the Entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'slot_uri': 'adms:identifier'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[QuantitativeAttribute]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_part: Optional[list[Entity]] = Field(default=None, description="""A slot to provide a part of the Entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'slot_uri': 'dcterms:hasPart'} })
    part_of: Optional[list[Entity]] = Field(default=None, description="""The slot to specify an Entity of which the Entity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class EvaluatedActivity(Activity):
    """
    An activity or process that is being evaluated in a DataGeneratingActivity.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Activity',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'in_subset': ['domain_agnostic_core'],
         'slot_usage': {'other_identifier': {'description': 'A slot to provide a '
                                                            'secondary identifier of '
                                                            'the EvaluatedActivity.',
                                             'inlined_as_list': True,
                                             'multivalued': True,
                                             'name': 'other_identifier',
                                             'range': 'Identifier',
                                             'required': False}}})

    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    title: Optional[list[str]] = Field(default=None, description="""The slot to provide a title for the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[list[str]] = Field(default=None, description="""The slot to provide a description for the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:description'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""A slot to provide a secondary identifier of the EvaluatedActivity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'adms:identifier'} })
    has_part: Optional[list[Activity]] = Field(default=None, description="""The slot to provide an Activity that is part of the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:hasPart'} })
    had_input_entity: Optional[list[Entity]] = Field(default=None, description="""The slot to specify the Entity that was used as an input of an Activity that is to be changed, consumed or transformed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:used'} })
    had_output_entity: Optional[list[Entity]] = Field(default=None, description="""The slot to specify the Entity that was generated as an output of an Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:generated'} })
    had_input_activity: Optional[list[Activity]] = Field(default=None, description="""The slot to provide a previous Activity that informed the Activity by being causally via a shared participant.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:wasInformedBy'} })
    carried_out_by: Optional[list[AgenticEntity]] = Field(default=None, description="""The slot to specify the AgenticEntity that played a certain part in carrying out the Activity, either via having a specific role, function or disposition that was realized in the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[QuantitativeAttribute]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    part_of: Optional[list[Activity]] = Field(default=None, description="""The slot to provide an Activity of which the Activity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class EvaluatedEntity(Entity):
    """
    An Entity that is being evaluated in a DataGeneratingActivity.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Entity',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'in_subset': ['domain_agnostic_core'],
         'slot_usage': {'description': {'description': 'The slot to provide a '
                                                       'description for the '
                                                       'EvaluatedEntity.',
                                        'name': 'description'},
                        'other_identifier': {'description': 'A slot to provide a '
                                                            'secondary identifier of '
                                                            'the EvaluatedEntity.',
                                             'inlined_as_list': True,
                                             'multivalued': True,
                                             'name': 'other_identifier',
                                             'range': 'Identifier',
                                             'required': False},
                        'title': {'description': 'The slot to provide a title for the '
                                                 'EvaluatedEntity.',
                                  'multivalued': True,
                                  'name': 'title'},
                        'was_generated_by': {'description': 'A slot to provide the '
                                                            'Activity which created '
                                                            'the EvaluatedEntity.',
                                             'inlined_as_list': True,
                                             'multivalued': True,
                                             'name': 'was_generated_by',
                                             'range': 'Activity'}}})

    was_generated_by: Optional[list[Activity]] = Field(default=None, description="""A slot to provide the Activity which created the EvaluatedEntity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'EvaluatedEntity'], 'slot_uri': 'prov:wasGeneratedBy'} })
    title: Optional[list[str]] = Field(default=None, description="""The slot to provide a title for the EvaluatedEntity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""The slot to provide a description for the EvaluatedEntity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""A slot to provide a secondary identifier of the EvaluatedEntity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'slot_uri': 'adms:identifier'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[QuantitativeAttribute]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_part: Optional[list[Entity]] = Field(default=None, description="""A slot to provide a part of the Entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'slot_uri': 'dcterms:hasPart'} })
    part_of: Optional[list[Entity]] = Field(default=None, description="""The slot to specify an Entity of which the Entity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class AnalysisSourceData(EvaluatedEntity):
    """
    Information that was evaluated within a DataAnalysis.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Entity',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'in_subset': ['domain_agnostic_core'],
         'slot_usage': {'was_generated_by': {'description': 'A slot to provide the '
                                                            'Activity which created '
                                                            'the AnalysisSourceData.',
                                             'inlined_as_list': True,
                                             'multivalued': True,
                                             'name': 'was_generated_by',
                                             'range': 'DataGeneratingActivity'}}})

    was_generated_by: Optional[list[DataGeneratingActivity]] = Field(default=None, description="""A slot to provide the Activity which created the AnalysisSourceData.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'EvaluatedEntity'], 'slot_uri': 'prov:wasGeneratedBy'} })
    title: Optional[list[str]] = Field(default=None, description="""The slot to provide a title for the EvaluatedEntity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""The slot to provide a description for the EvaluatedEntity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""A slot to provide a secondary identifier of the EvaluatedEntity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'slot_uri': 'adms:identifier'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[QuantitativeAttribute]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_part: Optional[list[Entity]] = Field(default=None, description="""A slot to provide a part of the Entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'slot_uri': 'dcterms:hasPart'} })
    part_of: Optional[list[Entity]] = Field(default=None, description="""The slot to specify an Entity of which the Entity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class Kind(ConfiguredBaseModel):
    """
    See [DCAT-AP specs:Kind](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Kind)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'vcard:Kind',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus'})

    pass


class Location(ConfiguredBaseModel):
    """
    See [DCAT-AP specs:Location](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Location)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcterms:Location',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'slot_usage': {'bbox': {'description': 'The geographic bounding box of a '
                                                'resource.',
                                 'inlined_as_list': False,
                                 'multivalued': False,
                                 'name': 'bbox',
                                 'range': 'string',
                                 'recommended': True,
                                 'required': False,
                                 'slot_uri': 'dcat:bbox'},
                        'centroid': {'description': 'The geographic center (centroid) '
                                                    'of a resource.',
                                     'inlined_as_list': False,
                                     'multivalued': False,
                                     'name': 'centroid',
                                     'range': 'string',
                                     'recommended': True,
                                     'required': False,
                                     'slot_uri': 'dcat:centroid'},
                        'geometry': {'description': 'The corresponding geometry for a '
                                                    'resource.',
                                     'inlined_as_list': False,
                                     'multivalued': False,
                                     'name': 'geometry',
                                     'range': 'Geometry',
                                     'required': False,
                                     'slot_uri': 'locn:geometry'}}})

    bbox: Optional[str] = Field(default=None, description="""The geographic bounding box of a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Location'], 'recommended': True, 'slot_uri': 'dcat:bbox'} })
    centroid: Optional[str] = Field(default=None, description="""The geographic center (centroid) of a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Location'], 'recommended': True, 'slot_uri': 'dcat:centroid'} })
    geometry: Optional[Geometry] = Field(default=None, description="""The corresponding geometry for a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Location'], 'slot_uri': 'locn:geometry'} })


class Plan(ClassifierMixin):
    """
    A piece of information that specifies how an activity has to be carried out by its agents including what kind of steps have to be taken and what kind of parameters have to be met/set.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'aliases': ['Plan Specification', 'Method', 'Procedure'],
         'class_uri': 'prov:Plan',
         'examples': [{'description': 'We assigned the structure of sample CRS-37013 '
                                      'using a 13C NMR (CHMO:0000595) and the '
                                      'settings: pulse sequence: zgpg30, temperature: '
                                      '298.0 K, number of scans: 1024, Solvent : '
                                      'chloroform-D1 (CDCl3).'}],
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'in_subset': ['domain_agnostic_core'],
         'mixins': ['ClassifierMixin']})

    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class QualitativeAttribute(ClassifierMixin):
    """
    A piece of information that is attributed to an Entity, Activity or AgenticEntity.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Entity',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'in_subset': ['domain_agnostic_core'],
         'mixins': ['ClassifierMixin'],
         'slot_usage': {'value': {'description': 'The slot to provide the literal '
                                                 'value of the QualitativeAttribute.',
                                  'name': 'value',
                                  'required': True}}})

    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    value: str = Field(default=..., description="""The slot to provide the literal value of the QualitativeAttribute.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QualitativeAttribute', 'QuantitativeAttribute'],
         'in_subset': ['domain_agnostic_core'],
         'slot_uri': 'prov:value'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class QuantitativeAttribute(ClassifierMixin):
    """
    A quantifiable piece of information that is attributed to an Entity, Activity or AgenticEntity.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'qudt:Quantity',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'in_subset': ['domain_agnostic_core'],
         'mixins': ['ClassifierMixin'],
         'slot_usage': {'value': {'description': 'The slot to provide the literal '
                                                 'value of the QuantitativeAttribute.',
                                  'name': 'value',
                                  'range': 'float',
                                  'required': True}}})

    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    value: float = Field(default=..., description="""The slot to provide the literal value of the QuantitativeAttribute.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QualitativeAttribute', 'QuantitativeAttribute'],
         'in_subset': ['domain_agnostic_core'],
         'slot_uri': 'prov:value'} })
    has_quantity_type: str = Field(default=..., description="""The type of quality that is quantifiable according to the QUDT ontology.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'description': 'Binds the type of a quantifiable attribute to a '
                                      'QUDT Quantity Kind instance from the QUDT '
                                      'Quantity Kind vocabulary.',
                       'obligation_level': 'RECOMMENDED',
                       'range': 'QUDTQuantityKindEnum'}],
         'domain_of': ['QuantitativeAttribute'],
         'slot_uri': 'qudt:hasQuantityKind'} })
    unit: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'description': 'Restricts the allowable defined terms to the '
                                      'QUDT Unit vocabulary.',
                       'obligation_level': 'RECOMMENDED',
                       'range': 'QUDTUnitEnum'}],
         'domain_of': ['QuantitativeAttribute'],
         'recommended': True,
         'slot_uri': 'qudt:unit'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class Relationship(ConfiguredBaseModel):
    """
    See [DCAT-AP specs:Relationship](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Relationship)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcat:Relationship',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'slot_usage': {'had_role': {'description': 'A function of an entity or agent '
                                                    'with respect to another entity or '
                                                    'resource.',
                                     'inlined_as_list': True,
                                     'multivalued': True,
                                     'name': 'had_role',
                                     'range': 'Role',
                                     'required': True,
                                     'slot_uri': 'dcat:hadRole'},
                        'relation': {'description': 'A resource related to the source '
                                                    'resource.',
                                     'inlined_as_list': True,
                                     'multivalued': True,
                                     'name': 'relation',
                                     'range': 'Resource',
                                     'required': True,
                                     'slot_uri': 'dcterms:relation'}}})

    had_role: list[Role] = Field(default=..., description="""A function of an entity or agent with respect to another entity or resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Relationship'], 'slot_uri': 'dcat:hadRole'} })
    relation: list[Resource] = Field(default=..., description="""A resource related to the source resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Relationship'], 'slot_uri': 'dcterms:relation'} })


class Software(AgenticEntity):
    """
    An instrument composed of a series of instructions that can be interpreted by or directly executed by a computer.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:SoftwareAgent',
         'exact_mappings': ['schema:SoftwareApplication'],
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'in_subset': ['domain_agnostic_core'],
         'slot_usage': {'has_part': {'description': 'The slot to specify parts of a '
                                                    'Software that are themselves '
                                                    'Software.',
                                     'inlined': True,
                                     'inlined_as_list': True,
                                     'multivalued': True,
                                     'name': 'has_part',
                                     'range': 'Software'},
                        'other_identifier': {'description': 'A slot to provide a '
                                                            'secondary identifier for '
                                                            'a Software.',
                                             'inlined_as_list': True,
                                             'multivalued': True,
                                             'name': 'other_identifier',
                                             'range': 'Identifier',
                                             'required': False}}})

    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""A slot to provide a secondary identifier for a Software.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'slot_uri': 'adms:identifier'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[QuantitativeAttribute]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_part: Optional[list[Software]] = Field(default=None, description="""The slot to specify parts of a Software that are themselves Software.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'slot_uri': 'dcterms:hasPart'} })
    part_of: Optional[list[AgenticEntity]] = Field(default=None, description="""The slot to provide the AgenticEntity of which theAgenticEntity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class SupportiveEntity(ConfiguredBaseModel):
    """
    The supportive entities are supporting the main entities in the Application Profile. They are included in the Application Profile because they form the range of properties.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus'})

    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class Attribution(SupportiveEntity):
    """
    See [DCAT-AP specs:Attribution](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Attribution)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Attribution',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus'})

    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class ChecksumAlgorithm(SupportiveEntity):
    """
    See [DCAT-AP specs:ChecksumAlgorithm](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#ChecksumAlgorithm)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'spdx:ChecksumAlgorithm',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus'})

    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class Concept(SupportiveEntity):
    """
    See [DCAT-AP specs:Concept](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Concept)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'skos:Concept',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'slot_usage': {'preferred_label': {'description': 'A preferred label of the '
                                                           'concept.',
                                            'inlined_as_list': True,
                                            'multivalued': True,
                                            'name': 'preferred_label',
                                            'range': 'string',
                                            'required': True,
                                            'slot_uri': 'skos:prefLabel'}}})

    preferred_label: list[str] = Field(default=..., description="""A preferred label of the concept.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Concept'], 'slot_uri': 'skos:prefLabel'} })
    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class ConceptScheme(SupportiveEntity):
    """
    See [DCAT-AP specs:ConceptScheme](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#ConceptScheme)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'skos:ConceptScheme',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'slot_usage': {'title': {'description': 'A name of the concept scheme.',
                                  'inlined_as_list': True,
                                  'multivalued': True,
                                  'name': 'title',
                                  'range': 'string',
                                  'required': True,
                                  'slot_uri': 'dcterms:title'}}})

    title: list[str] = Field(default=..., description="""A name of the concept scheme.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class Document(SupportiveEntity):
    """
    See [DCAT-AP specs:Document](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Document)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'foaf:Document',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus'})

    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class Frequency(SupportiveEntity):
    """
    See [DCAT-AP specs:Frequency](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Frequency)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcterms:Frequency',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus'})

    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class Geometry(SupportiveEntity):
    """
    See [DCAT-AP specs:Geometry](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Geometry)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'locn:Geometry',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus'})

    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class Identifier(SupportiveEntity):
    """
    See [DCAT-AP specs:Identifier](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Identifier)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'adms:Identifier',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'slot_usage': {'notation': {'description': 'A string that is an identifier in '
                                                    'the context of the identifier '
                                                    'scheme referenced by its '
                                                    'datatype.',
                                     'inlined_as_list': False,
                                     'multivalued': False,
                                     'name': 'notation',
                                     'range': 'string',
                                     'required': True,
                                     'slot_uri': 'skos:notation'}}})

    notation: str = Field(default=..., description="""A string that is an identifier in the context of the identifier scheme referenced by its datatype.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Identifier'], 'slot_uri': 'skos:notation'} })
    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class LegalResource(SupportiveEntity):
    """
    See [DCAT-AP specs:LegalResource](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#LegalResource)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'eli:LegalResource',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus'})

    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class LicenseDocument(SupportiveEntity):
    """
    See [DCAT-AP specs:LicenseDocument](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#LicenseDocument)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcterms:LicenseDocument',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'slot_usage': {'type': {'description': 'A type of licence, e.g. indicating '
                                                "'public domain' or 'royalties "
                                                "required'.",
                                 'inlined_as_list': True,
                                 'multivalued': True,
                                 'name': 'type',
                                 'range': 'Concept',
                                 'recommended': True,
                                 'required': False,
                                 'slot_uri': 'dcterms:type'}}})

    type: Optional[list[Concept]] = Field(default=None, description="""A type of licence, e.g. indicating 'public domain' or 'royalties required'.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'recommended': True,
         'slot_uri': 'dcterms:type'} })
    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class LinguisticSystem(SupportiveEntity):
    """
    See [DCAT-AP specs:LinguisticSystem](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#LinguisticSystem)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcterms:LinguisticSystem',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus'})

    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class MediaType(SupportiveEntity):
    """
    See [DCAT-AP specs:MediaType](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#MediaType)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcterms:MediaType',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus'})

    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class MediaTypeOrExtent(SupportiveEntity):
    """
    See [DCAT-AP specs:MediaTypeOrExtent](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#MediaTypeOrExtent)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcterms:MediaTypeOrExtent',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus'})

    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class PeriodOfTime(SupportiveEntity):
    """
    See [DCAT-AP specs:PeriodOfTime](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#PeriodOfTime)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcterms:PeriodOfTime',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'slot_usage': {'beginning': {'description': 'The beginning of a period or '
                                                     'interval.',
                                      'inlined_as_list': True,
                                      'multivalued': False,
                                      'name': 'beginning',
                                      'range': 'TimeInstant',
                                      'required': False,
                                      'slot_uri': 'time:hasBeginning'},
                        'end': {'description': 'The end of a period or interval.',
                                'inlined_as_list': True,
                                'multivalued': False,
                                'name': 'end',
                                'range': 'TimeInstant',
                                'required': False,
                                'slot_uri': 'time:hasEnd'},
                        'end_date': {'description': 'The end of the period.',
                                     'inlined_as_list': True,
                                     'multivalued': False,
                                     'name': 'end_date',
                                     'range': 'date',
                                     'recommended': True,
                                     'required': False,
                                     'slot_uri': 'dcat:endDate'},
                        'start_date': {'description': 'The start of the period.',
                                       'inlined_as_list': False,
                                       'multivalued': False,
                                       'name': 'start_date',
                                       'range': 'date',
                                       'recommended': True,
                                       'required': False,
                                       'slot_uri': 'dcat:startDate'}}})

    beginning: Optional[TimeInstant] = Field(default=None, description="""The beginning of a period or interval.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PeriodOfTime'], 'slot_uri': 'time:hasBeginning'} })
    end: Optional[TimeInstant] = Field(default=None, description="""The end of a period or interval.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PeriodOfTime'], 'slot_uri': 'time:hasEnd'} })
    end_date: Optional[date] = Field(default=None, description="""The end of the period.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PeriodOfTime'], 'recommended': True, 'slot_uri': 'dcat:endDate'} })
    start_date: Optional[date] = Field(default=None, description="""The start of the period.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PeriodOfTime'],
         'recommended': True,
         'slot_uri': 'dcat:startDate'} })
    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class Policy(SupportiveEntity):
    """
    See [DCAT-AP specs:Policy](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Policy)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'odrl:Policy',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus'})

    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class ProvenanceStatement(SupportiveEntity):
    """
    See [DCAT-AP specs:ProvenanceStatement](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#ProvenanceStatement)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcterms:ProvenanceStatement',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus'})

    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class Resource(SupportiveEntity):
    """
    See [DCAT-AP specs:Resource](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Resource)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'rdfs:Resource',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus'})

    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class RightsStatement(SupportiveEntity):
    """
    See [DCAT-AP specs:RightsStatement](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#RightsStatement)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcterms:RightsStatement',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus'})

    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class Role(SupportiveEntity):
    """
    See [DCAT-AP specs:Role](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Role)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcat:Role',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus'})

    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class Standard(SupportiveEntity):
    """
    See [DCAT-AP specs:Standard](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Standard)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcterms:Standard',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus'})

    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class Surrounding(ClassifierMixin):
    """
    The surrounding in which the dataset creating activity took place (e.g. a lab).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Location',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus',
         'in_subset': ['domain_agnostic_core'],
         'mixins': ['ClassifierMixin']})

    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class TimeInstant(SupportiveEntity):
    """
    See [DCAT-AP specs:TimeInstant](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#TimeInstant)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'time:Instant',
         'from_schema': 'https://w3id.org/nfdi-de/dcat-ap-plus'})

    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class ProcessStepMixin(ConfiguredBaseModel):
    """
    The recurring description every activity in this profile shares, after the metadata4ing processing-step pattern: what kind (rdf_type/type), when, with which machine, tools and configuration, following which procedure, with which inputs and outputs, as part of and before which other steps. Kind, plan, inputs, outputs and parts come from DCAT-AP+ Activity.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['m4i:ProcessingStep'],
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'mixin': True,
         'slot_usage': {'used_machine': {'inlined': False,
                                         'inlined_as_list': False,
                                         'multivalued': True,
                                         'name': 'used_machine'},
                        'used_tool': {'inlined': False,
                                      'inlined_as_list': False,
                                      'multivalued': True,
                                      'name': 'used_tool'}}})

    started_at_time: Optional[datetime ] = Field(default=None, description="""When the activity started.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['schema:startTime'],
         'slot_uri': 'prov:startedAtTime'} })
    ended_at_time: Optional[datetime ] = Field(default=None, description="""When the activity ended.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['schema:endTime'],
         'slot_uri': 'prov:endedAtTime'} })
    precedes: Optional[list[str]] = Field(default=None, description="""An activity that started after this one ended, within the same process chain. Gives the order of steps; use had_input_activity when the later step also uses an output of this one.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['BFO:0000063'],
         'domain_of': ['ProcessStepMixin'],
         'slot_uri': 'dc_mse:precedes'} })
    used_machine: Optional[list[str]] = Field(default=None, description="""A machine or instrument from the machine pool that carried out the activity.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['m4i:hasEmployedTool'],
         'domain_of': ['ProcessStepMixin'],
         'is_a': 'carried_out_by',
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    used_tool: Optional[list[str]] = Field(default=None, description="""A tool from the tool list (torch, contact tip, indenter, extensometer, grips, cutting insert, ...).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['m4i:hasEmployedTool'],
         'is_a': 'carried_out_by',
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    uses_configuration: Optional[list[DeviceConfiguration]] = Field(default=None, description="""The configuration of a machine or tool as used in this run. Always a run-specific node that is based_on a standard configuration from the registry; it states only the settings that differ and is empty apart from based_on when nothing changed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['m4i:usesConfiguration'],
         'slot_uri': 'dc_mse:uses_configuration'} })


class TemplateMixin(ConfiguredBaseModel):
    """
    Makes a plan reusable: it gets an IRI, a version and a status, and it can be based_on another template. Templates live in the registry. A run always carries its own plan or configuration node that is based_on a template and states only the settings that differ (none, if nothing changed).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'mixin': True,
         'slot_usage': {'has_quantitative_attribute': {'name': 'has_quantitative_attribute',
                                                       'range': 'Quantity'},
                        'id': {'name': 'id', 'required': True}}})

    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    record_type: Literal["TemplateMixin"] = Field(default="TemplateMixin", description="""Names the profile class of a record in a list whose range is a parent class (e.g. a WAAMProcedure in the list of procedures). Needed by the LinkML object loader; forms set it automatically. CoreMeta4Cat uses activity_designator for the same purpose.""", json_schema_extra = { "linkml_meta": {'designates_type': True,
         'domain_of': ['TemplateMixin', 'ManufacturingProcess', 'Characterization'],
         'slot_uri': 'dc_mse:record_type'} })
    template_version: Optional[str] = Field(default=None, description="""Version label of the template.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'dcat:version'} })
    previous_version: Optional[str] = Field(default=None, description="""The previous version of the same template (version history, not a variant).""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'prov:wasRevisionOf'} })
    based_on: Optional[str] = Field(default=None, description="""The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -> group variant -> run).""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'prov:wasDerivedFrom'} })
    template_status: Optional[TemplateStatusEnum] = Field(default=None, description="""Life-cycle status of a template. Only active templates should be offered in forms.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'dc_mse:template_status'} })
    document_reference: Optional[list[Document]] = Field(default=None, description="""The human-readable document of the SOP or configuration (PDF, wiki page).""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'foaf:page'} })
    has_quantitative_attribute: Optional[list[Quantity]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })


class EquipmentMixin(ConfiguredBaseModel):
    """
    The identity and normal context of a machine or tool: who made it, which model and serial number, where it stands, what it can do, and the configuration it is normally used with.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Only facts that stay true across runs. Never put run settings '
                      'here (design note §4).'],
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'mixin': True})

    manufacturer: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EquipmentMixin'], 'slot_uri': 'schema:manufacturer'} })
    model_name: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EquipmentMixin'], 'slot_uri': 'schema:model'} })
    serial_number: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EquipmentMixin'], 'slot_uri': 'schema:serialNumber'} })
    located_in: Optional[Surrounding] = Field(default=None, description="""Where the machine or tool normally is (lab, hall).""", json_schema_extra = { "linkml_meta": {'domain_of': ['EquipmentMixin'], 'slot_uri': 'prov:atLocation'} })
    capable_of: Optional[list[DefinedTerm]] = Field(default=None, description="""Techniques the machine or tool can carry out; used to filter the machine pool in forms.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['m4i:implementsMethod'],
         'domain_of': ['EquipmentMixin'],
         'slot_uri': 'dc_mse:capable_of'} })
    standard_configuration: Optional[str] = Field(default=None, description="""The configuration a machine or tool is normally used with.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EquipmentMixin'], 'slot_uri': 'dc_mse:standard_configuration'} })


class WAAMSettingsMixin(ConfiguredBaseModel):
    """
    The named WAAM settings; everything else goes into the generic attributes.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE', 'mixin': True})

    arc_process_variant: Optional[list[QualitativeAttribute]] = Field(default=None, description="""Process variant / transfer mode as named by the power source (catalogue D10, D11).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'is_a': 'has_qualitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:arc_process_variant'} })
    wire_feed_speed: Optional[list[Quantity]] = Field(default=None, description="""Wire feed speed setpoint (catalogue D12).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:wire_feed_speed'} })
    travel_speed: Optional[list[Quantity]] = Field(default=None, description="""Travel speed setpoint (catalogue D21).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:travel_speed'} })
    contact_tip_to_work_distance: Optional[list[Quantity]] = Field(default=None, description="""Contact-tip-to-work distance (stick-out) setpoint (catalogue D29).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:contact_tip_to_work_distance'} })
    shielding_gas: Optional[list[QualitativeAttribute]] = Field(default=None, description="""Shielding gas composition or trade name (catalogue D34).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'is_a': 'has_qualitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:shielding_gas'} })
    shielding_gas_flow_rate: Optional[list[Quantity]] = Field(default=None, description="""Shielding gas flow rate setpoint (catalogue D36).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:shielding_gas_flow_rate'} })
    interpass_temperature: Optional[list[Quantity]] = Field(default=None, description="""Target interpass temperature, with tolerance as lower/upper bound (catalogue D40).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:interpass_temperature'} })
    interlayer_dwell_logic: Optional[DwellLogicEnum] = Field(default=None, description="""How the wait between layers is decided (catalogue D41).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'slot_uri': 'dc_mse:interlayer_dwell_logic'} })
    interlayer_dwell_time: Optional[list[Quantity]] = Field(default=None, description="""Fixed dwell time, when the dwell logic is FIXED_TIME (catalogue D41).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:interlayer_dwell_time'} })
    deposition_strategy: Optional[DepositionStrategyEnum] = Field(default=None, description="""Deposition pattern (catalogue D23).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'], 'slot_uri': 'dc_mse:deposition_strategy'} })
    programmed_layer_height: Optional[list[Quantity]] = Field(default=None, description="""Programmed z-increment per layer (catalogue D26).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:programmed_layer_height'} })
    number_of_layers: Optional[int] = Field(default=None, description="""Planned number of layers (catalogue D27).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'], 'slot_uri': 'dc_mse:number_of_layers'} })
    toolpath_program: Optional[Document] = Field(default=None, description="""The machine or robot program that holds positions, speeds and per-layer changes (catalogue D22).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'], 'slot_uri': 'dc_mse:toolpath_program'} })


class TensileTestSettingsMixin(ConfiguredBaseModel):
    """
    The named tensile-test settings (catalogue TC2); used by TensileTestProcedure.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE', 'mixin': True})

    test_standard: Optional[list[Standard]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['TensileTestSettingsMixin'], 'slot_uri': 'dcterms:conformsTo'} })
    test_rate_control: Optional[TestRateControlEnum] = Field(default=None, description="""What the test rate refers to; papers mix crosshead speed and strain rate (catalogue TC2).""", json_schema_extra = { "linkml_meta": {'domain_of': ['TensileTestSettingsMixin'],
         'slot_uri': 'dc_mse:test_rate_control'} })
    test_rate: Optional[list[Quantity]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['TensileTestSettingsMixin'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:test_rate'} })
    test_temperature: Optional[list[Quantity]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['TensileTestSettingsMixin'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:test_temperature'} })


class Quantity(QuantitativeAttribute):
    """
    A QuantitativeAttribute with an optional role and optional bounds (tolerance or window). Absent role means specified.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'qudt:Quantity',
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE'})

    value_role: Optional[ValueRoleEnum] = Field(default=None, description="""Whether the value was specified (setpoint), is nominal (datasheet, design), was measured, or was derived. Absent means specified, which is the normal case for metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Quantity'], 'slot_uri': 'dc_mse:value_role'} })
    lower_bound: Optional[float] = Field(default=None, json_schema_extra = { "linkml_meta": {'close_mappings': ['m4i:hasMinimumValue'],
         'domain_of': ['Quantity'],
         'slot_uri': 'dc_mse:lower_bound'} })
    upper_bound: Optional[float] = Field(default=None, json_schema_extra = { "linkml_meta": {'close_mappings': ['m4i:hasMaximumValue'],
         'domain_of': ['Quantity'],
         'slot_uri': 'dc_mse:upper_bound'} })
    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    value: float = Field(default=..., description="""The slot to provide the literal value of the QuantitativeAttribute.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QualitativeAttribute', 'QuantitativeAttribute'],
         'in_subset': ['domain_agnostic_core'],
         'slot_uri': 'prov:value'} })
    has_quantity_type: str = Field(default=..., description="""The type of quality that is quantifiable according to the QUDT ontology.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'description': 'Binds the type of a quantifiable attribute to a '
                                      'QUDT Quantity Kind instance from the QUDT '
                                      'Quantity Kind vocabulary.',
                       'obligation_level': 'RECOMMENDED',
                       'range': 'QUDTQuantityKindEnum'}],
         'domain_of': ['QuantitativeAttribute'],
         'slot_uri': 'qudt:hasQuantityKind'} })
    unit: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'description': 'Restricts the allowable defined terms to the '
                                      'QUDT Unit vocabulary.',
                       'obligation_level': 'RECOMMENDED',
                       'range': 'QUDTUnitEnum'}],
         'domain_of': ['QuantitativeAttribute'],
         'recommended': True,
         'slot_uri': 'qudt:unit'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class Machine(EquipmentMixin, Device):
    """
    An entry in the machine pool: a machine, instrument or sensor that is described once and referenced by IRI. Holds only facts that stay true across runs; run-specific settings go into a DeviceConfiguration.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Agent',
         'close_mappings': ['m4i:Tool'],
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'mixins': ['EquipmentMixin'],
         'slot_usage': {'has_part': {'inlined': False,
                                     'inlined_as_list': False,
                                     'multivalued': True,
                                     'name': 'has_part',
                                     'range': 'Device'},
                        'has_quantitative_attribute': {'name': 'has_quantitative_attribute',
                                                       'range': 'Quantity'},
                        'id': {'name': 'id', 'required': True}}})

    manufacturer: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EquipmentMixin'], 'slot_uri': 'schema:manufacturer'} })
    model_name: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EquipmentMixin'], 'slot_uri': 'schema:model'} })
    serial_number: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EquipmentMixin'], 'slot_uri': 'schema:serialNumber'} })
    located_in: Optional[Surrounding] = Field(default=None, description="""Where the machine or tool normally is (lab, hall).""", json_schema_extra = { "linkml_meta": {'domain_of': ['EquipmentMixin'], 'slot_uri': 'prov:atLocation'} })
    capable_of: Optional[list[DefinedTerm]] = Field(default=None, description="""Techniques the machine or tool can carry out; used to filter the machine pool in forms.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['m4i:implementsMethod'],
         'domain_of': ['EquipmentMixin'],
         'slot_uri': 'dc_mse:capable_of'} })
    standard_configuration: Optional[str] = Field(default=None, description="""The configuration a machine or tool is normally used with.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EquipmentMixin'], 'slot_uri': 'dc_mse:standard_configuration'} })
    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""A slot to provide a secondary identifier for a Device.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'slot_uri': 'adms:identifier'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[Quantity]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_part: Optional[list[str]] = Field(default=None, description="""The slot to specify parts of a Device that are themselves Devices.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'slot_uri': 'dcterms:hasPart'} })
    part_of: Optional[list[AgenticEntity]] = Field(default=None, description="""The slot to provide the AgenticEntity of which theAgenticEntity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class Tool(EquipmentMixin, Device):
    """
    An entry in the tool list. Can be mounted on a machine (part_of).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Agent',
         'exact_mappings': ['m4i:Tool'],
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'mixins': ['EquipmentMixin'],
         'slot_usage': {'has_quantitative_attribute': {'name': 'has_quantitative_attribute',
                                                       'range': 'Quantity'},
                        'id': {'name': 'id', 'required': True},
                        'part_of': {'inlined': False,
                                    'inlined_as_list': False,
                                    'multivalued': True,
                                    'name': 'part_of',
                                    'range': 'Device'}}})

    is_consumable: Optional[bool] = Field(default=None, description="""True for tools that wear and are replaced (contact tip, nozzle, cutting insert).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Tool'], 'slot_uri': 'dc_mse:is_consumable'} })
    manufacturer: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EquipmentMixin'], 'slot_uri': 'schema:manufacturer'} })
    model_name: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EquipmentMixin'], 'slot_uri': 'schema:model'} })
    serial_number: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['EquipmentMixin'], 'slot_uri': 'schema:serialNumber'} })
    located_in: Optional[Surrounding] = Field(default=None, description="""Where the machine or tool normally is (lab, hall).""", json_schema_extra = { "linkml_meta": {'domain_of': ['EquipmentMixin'], 'slot_uri': 'prov:atLocation'} })
    capable_of: Optional[list[DefinedTerm]] = Field(default=None, description="""Techniques the machine or tool can carry out; used to filter the machine pool in forms.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['m4i:implementsMethod'],
         'domain_of': ['EquipmentMixin'],
         'slot_uri': 'dc_mse:capable_of'} })
    standard_configuration: Optional[str] = Field(default=None, description="""The configuration a machine or tool is normally used with.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EquipmentMixin'], 'slot_uri': 'dc_mse:standard_configuration'} })
    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""A slot to provide a secondary identifier for a Device.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'slot_uri': 'adms:identifier'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[Quantity]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_part: Optional[list[Device]] = Field(default=None, description="""The slot to specify parts of a Device that are themselves Devices.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'slot_uri': 'dcterms:hasPart'} })
    part_of: Optional[list[str]] = Field(default=None, description="""The slot to provide the AgenticEntity of which theAgenticEntity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class Procedure(TemplateMixin, Plan):
    """
    A standard operating procedure or standard parameter set (template, in the registry), or the procedure as run (inlined in the run, based_on a template, holding only the deltas).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Plan',
         'close_mappings': ['m4i:Method'],
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'mixins': ['TemplateMixin'],
         'slot_usage': {'based_on': {'name': 'based_on', 'range': 'Procedure'},
                        'previous_version': {'name': 'previous_version',
                                             'range': 'Procedure'}}})

    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    record_type: Literal["Procedure"] = Field(default="Procedure", description="""Names the profile class of a record in a list whose range is a parent class (e.g. a WAAMProcedure in the list of procedures). Needed by the LinkML object loader; forms set it automatically. CoreMeta4Cat uses activity_designator for the same purpose.""", json_schema_extra = { "linkml_meta": {'designates_type': True,
         'domain_of': ['TemplateMixin', 'ManufacturingProcess', 'Characterization'],
         'slot_uri': 'dc_mse:record_type'} })
    template_version: Optional[str] = Field(default=None, description="""Version label of the template.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'dcat:version'} })
    previous_version: Optional[str] = Field(default=None, description="""The previous version of the same template (version history, not a variant).""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'prov:wasRevisionOf'} })
    based_on: Optional[str] = Field(default=None, description="""The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -> group variant -> run).""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'prov:wasDerivedFrom'} })
    template_status: Optional[TemplateStatusEnum] = Field(default=None, description="""Life-cycle status of a template. Only active templates should be offered in forms.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'dc_mse:template_status'} })
    document_reference: Optional[list[Document]] = Field(default=None, description="""The human-readable document of the SOP or configuration (PDF, wiki page).""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'foaf:page'} })
    has_quantitative_attribute: Optional[list[Quantity]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class WAAMProcedure(Procedure, WAAMSettingsMixin):
    """
    A Procedure with the named WAAM settings. As a template it holds the full parameter set; as a run node it holds only the settings that differ from its template.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Plan',
         'comments': ['Settings without a named slot go into '
                      'has_quantitative_attribute / has_qualitative_attribute.'],
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'mixins': ['WAAMSettingsMixin'],
         'slot_usage': {'based_on': {'name': 'based_on', 'range': 'WAAMProcedure'}}})

    arc_process_variant: Optional[list[QualitativeAttribute]] = Field(default=None, description="""Process variant / transfer mode as named by the power source (catalogue D10, D11).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'is_a': 'has_qualitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:arc_process_variant'} })
    wire_feed_speed: Optional[list[Quantity]] = Field(default=None, description="""Wire feed speed setpoint (catalogue D12).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:wire_feed_speed'} })
    travel_speed: Optional[list[Quantity]] = Field(default=None, description="""Travel speed setpoint (catalogue D21).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:travel_speed'} })
    contact_tip_to_work_distance: Optional[list[Quantity]] = Field(default=None, description="""Contact-tip-to-work distance (stick-out) setpoint (catalogue D29).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:contact_tip_to_work_distance'} })
    shielding_gas: Optional[list[QualitativeAttribute]] = Field(default=None, description="""Shielding gas composition or trade name (catalogue D34).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'is_a': 'has_qualitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:shielding_gas'} })
    shielding_gas_flow_rate: Optional[list[Quantity]] = Field(default=None, description="""Shielding gas flow rate setpoint (catalogue D36).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:shielding_gas_flow_rate'} })
    interpass_temperature: Optional[list[Quantity]] = Field(default=None, description="""Target interpass temperature, with tolerance as lower/upper bound (catalogue D40).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:interpass_temperature'} })
    interlayer_dwell_logic: Optional[DwellLogicEnum] = Field(default=None, description="""How the wait between layers is decided (catalogue D41).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'slot_uri': 'dc_mse:interlayer_dwell_logic'} })
    interlayer_dwell_time: Optional[list[Quantity]] = Field(default=None, description="""Fixed dwell time, when the dwell logic is FIXED_TIME (catalogue D41).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:interlayer_dwell_time'} })
    deposition_strategy: Optional[DepositionStrategyEnum] = Field(default=None, description="""Deposition pattern (catalogue D23).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'], 'slot_uri': 'dc_mse:deposition_strategy'} })
    programmed_layer_height: Optional[list[Quantity]] = Field(default=None, description="""Programmed z-increment per layer (catalogue D26).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:programmed_layer_height'} })
    number_of_layers: Optional[int] = Field(default=None, description="""Planned number of layers (catalogue D27).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'], 'slot_uri': 'dc_mse:number_of_layers'} })
    toolpath_program: Optional[Document] = Field(default=None, description="""The machine or robot program that holds positions, speeds and per-layer changes (catalogue D22).""", json_schema_extra = { "linkml_meta": {'domain_of': ['WAAMSettingsMixin'], 'slot_uri': 'dc_mse:toolpath_program'} })
    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    record_type: Literal["WAAMProcedure"] = Field(default="WAAMProcedure", description="""Names the profile class of a record in a list whose range is a parent class (e.g. a WAAMProcedure in the list of procedures). Needed by the LinkML object loader; forms set it automatically. CoreMeta4Cat uses activity_designator for the same purpose.""", json_schema_extra = { "linkml_meta": {'designates_type': True,
         'domain_of': ['TemplateMixin', 'ManufacturingProcess', 'Characterization'],
         'slot_uri': 'dc_mse:record_type'} })
    template_version: Optional[str] = Field(default=None, description="""Version label of the template.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'dcat:version'} })
    previous_version: Optional[str] = Field(default=None, description="""The previous version of the same template (version history, not a variant).""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'prov:wasRevisionOf'} })
    based_on: Optional[str] = Field(default=None, description="""The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -> group variant -> run).""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'prov:wasDerivedFrom'} })
    template_status: Optional[TemplateStatusEnum] = Field(default=None, description="""Life-cycle status of a template. Only active templates should be offered in forms.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'dc_mse:template_status'} })
    document_reference: Optional[list[Document]] = Field(default=None, description="""The human-readable document of the SOP or configuration (PDF, wiki page).""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'foaf:page'} })
    has_quantitative_attribute: Optional[list[Quantity]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class TensileTestProcedure(Procedure, TensileTestSettingsMixin):
    """
    A Procedure with the named tensile-test settings (standard, rate and its kind, temperature).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Plan',
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'mixins': ['TensileTestSettingsMixin'],
         'slot_usage': {'based_on': {'name': 'based_on',
                                     'range': 'TensileTestProcedure'}}})

    test_standard: Optional[list[Standard]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['TensileTestSettingsMixin'], 'slot_uri': 'dcterms:conformsTo'} })
    test_rate_control: Optional[TestRateControlEnum] = Field(default=None, description="""What the test rate refers to; papers mix crosshead speed and strain rate (catalogue TC2).""", json_schema_extra = { "linkml_meta": {'domain_of': ['TensileTestSettingsMixin'],
         'slot_uri': 'dc_mse:test_rate_control'} })
    test_rate: Optional[list[Quantity]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['TensileTestSettingsMixin'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:test_rate'} })
    test_temperature: Optional[list[Quantity]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['TensileTestSettingsMixin'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:test_temperature'} })
    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    record_type: Literal["TensileTestProcedure"] = Field(default="TensileTestProcedure", description="""Names the profile class of a record in a list whose range is a parent class (e.g. a WAAMProcedure in the list of procedures). Needed by the LinkML object loader; forms set it automatically. CoreMeta4Cat uses activity_designator for the same purpose.""", json_schema_extra = { "linkml_meta": {'designates_type': True,
         'domain_of': ['TemplateMixin', 'ManufacturingProcess', 'Characterization'],
         'slot_uri': 'dc_mse:record_type'} })
    template_version: Optional[str] = Field(default=None, description="""Version label of the template.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'dcat:version'} })
    previous_version: Optional[str] = Field(default=None, description="""The previous version of the same template (version history, not a variant).""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'prov:wasRevisionOf'} })
    based_on: Optional[str] = Field(default=None, description="""The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -> group variant -> run).""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'prov:wasDerivedFrom'} })
    template_status: Optional[TemplateStatusEnum] = Field(default=None, description="""Life-cycle status of a template. Only active templates should be offered in forms.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'dc_mse:template_status'} })
    document_reference: Optional[list[Document]] = Field(default=None, description="""The human-readable document of the SOP or configuration (PDF, wiki page).""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'foaf:page'} })
    has_quantitative_attribute: Optional[list[Quantity]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class DeviceConfiguration(TemplateMixin, Plan):
    """
    A set of settings for one machine or tool. Standard configurations live in the registry; a run-specific configuration is based_on one and states only the changed settings.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Plan',
         'close_mappings': ['m4i:Configuration'],
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'mixins': ['TemplateMixin'],
         'slot_usage': {'based_on': {'name': 'based_on',
                                     'range': 'DeviceConfiguration'},
                        'previous_version': {'name': 'previous_version',
                                             'range': 'DeviceConfiguration'}}})

    configures: Optional[str] = Field(default=None, description="""The machine or tool this configuration applies to.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DeviceConfiguration'],
         'exact_mappings': ['m4i:configures'],
         'slot_uri': 'dc_mse:configures'} })
    configuration_file: Optional[list[Document]] = Field(default=None, description="""A machine program, parameter file or export that holds the configuration.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['m4i:hasFile'],
         'domain_of': ['DeviceConfiguration'],
         'slot_uri': 'dc_mse:configuration_file'} })
    sampling_rate: Optional[list[Quantity]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['DeviceConfiguration'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:sampling_rate'} })
    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    record_type: Literal["DeviceConfiguration"] = Field(default="DeviceConfiguration", description="""Names the profile class of a record in a list whose range is a parent class (e.g. a WAAMProcedure in the list of procedures). Needed by the LinkML object loader; forms set it automatically. CoreMeta4Cat uses activity_designator for the same purpose.""", json_schema_extra = { "linkml_meta": {'designates_type': True,
         'domain_of': ['TemplateMixin', 'ManufacturingProcess', 'Characterization'],
         'slot_uri': 'dc_mse:record_type'} })
    template_version: Optional[str] = Field(default=None, description="""Version label of the template.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'dcat:version'} })
    previous_version: Optional[str] = Field(default=None, description="""The previous version of the same template (version history, not a variant).""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'prov:wasRevisionOf'} })
    based_on: Optional[str] = Field(default=None, description="""The template this one derives from. Every setting stated here overrides the setting of the same slot in the template; every setting not stated is inherited. Chains are allowed (institute SOP -> group variant -> run).""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'prov:wasDerivedFrom'} })
    template_status: Optional[TemplateStatusEnum] = Field(default=None, description="""Life-cycle status of a template. Only active templates should be offered in forms.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'dc_mse:template_status'} })
    document_reference: Optional[list[Document]] = Field(default=None, description="""The human-readable document of the SOP or configuration (PDF, wiki page).""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemplateMixin'], 'slot_uri': 'foaf:page'} })
    has_quantitative_attribute: Optional[list[Quantity]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    title: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class Material(Entity):
    """
    A material input, described at lot level (wire lot, substrate plate, powder lot). The kind (wire, plate, powder) goes into type; certificate values into the attributes.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Entity',
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'slot_usage': {'has_quantitative_attribute': {'name': 'has_quantitative_attribute',
                                                       'range': 'Quantity'},
                        'id': {'name': 'id', 'required': True}}})

    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    material_designation: Optional[str] = Field(default=None, description="""Standard designation of the material (e.g. \"AWS A5.18 ER70S-6\", \"EN ISO 14341-A G 42 3 M21 3Si1\").""", json_schema_extra = { "linkml_meta": {'domain_of': ['Material'], 'slot_uri': 'dc_mse:material_designation'} })
    lot_number: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Material'], 'slot_uri': 'dc_mse:lot_number'} })
    supplier: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Material'], 'slot_uri': 'dc_mse:supplier'} })
    certificate: Optional[Document] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Material'], 'slot_uri': 'dc_mse:certificate'} })
    title: Optional[list[str]] = Field(default=None, description="""The slot to provide a title for the Entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""The slot to provide a description for the Entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""A slot to provide a secondary identifier of the Entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'slot_uri': 'adms:identifier'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[Quantity]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_part: Optional[list[Entity]] = Field(default=None, description="""A slot to provide a part of the Entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'slot_uri': 'dcterms:hasPart'} })
    part_of: Optional[list[Entity]] = Field(default=None, description="""The slot to specify an Entity of which the Entity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class Workpiece(EvaluatedEntity):
    """
    A physical part: a wall or block produced by a manufacturing step, a purchased blank, or a new state of an existing part after a step such as heat treatment.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Entity',
         'comments': ['Decided (manifest D13): a step that changes the material state '
                      'produces a new Workpiece with its own IRI, derived_from the '
                      'previous state, and specimens point to the state they were cut '
                      'from.',
                      'Rule of thumb for a new state: a later measurement would give a '
                      'different result because of the step. New IRI: heat treatment, '
                      'machining, surface treatment (peening, coating), repair or '
                      'further deposition. Same IRI: non-destructive measurements (CT, '
                      'scanning, visual inspection), storage, transport.'],
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'slot_usage': {'id': {'name': 'id', 'required': True},
                        'was_generated_by': {'inlined': False,
                                             'inlined_as_list': False,
                                             'multivalued': True,
                                             'name': 'was_generated_by'}}})

    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    derived_from: Optional[str] = Field(default=None, description="""The sample or workpiece this sample was cut or prepared from.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Workpiece', 'Specimen'], 'slot_uri': 'prov:wasDerivedFrom'} })
    made_of: Optional[list[str]] = Field(default=None, description="""The material lot(s) a workpiece consists of, when no generating step is recorded (purchased blanks, bar stock). For built parts this follows from the step's used_material.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Workpiece'], 'slot_uri': 'dc_mse:made_of'} })
    was_generated_by: Optional[list[str]] = Field(default=None, description="""A slot to provide the Activity which created the EvaluatedEntity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'EvaluatedEntity'], 'slot_uri': 'prov:wasGeneratedBy'} })
    title: Optional[list[str]] = Field(default=None, description="""The slot to provide a title for the EvaluatedEntity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""The slot to provide a description for the EvaluatedEntity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""A slot to provide a secondary identifier of the EvaluatedEntity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'slot_uri': 'adms:identifier'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[QuantitativeAttribute]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_part: Optional[list[Entity]] = Field(default=None, description="""A slot to provide a part of the Entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'slot_uri': 'dcterms:hasPart'} })
    part_of: Optional[list[Entity]] = Field(default=None, description="""The slot to specify an Entity of which the Entity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class Specimen(EvaluatedEntity):
    """
    A specimen or section taken from a workpiece, with where and how it was taken.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Entity',
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'slot_usage': {'derived_from': {'name': 'derived_from', 'recommended': True},
                        'id': {'name': 'id', 'required': True},
                        'was_generated_by': {'inlined': False,
                                             'inlined_as_list': False,
                                             'multivalued': True,
                                             'name': 'was_generated_by'}}})

    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    derived_from: Optional[str] = Field(default=None, description="""The sample or workpiece this sample was cut or prepared from.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Workpiece', 'Specimen'],
         'recommended': True,
         'slot_uri': 'prov:wasDerivedFrom'} })
    extraction_location: Optional[LocationInPart] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Specimen'], 'slot_uri': 'dc_mse:extraction_location'} })
    specimen_orientation: Optional[SpecimenOrientationEnum] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Specimen'], 'slot_uri': 'dc_mse:specimen_orientation'} })
    surface_condition: Optional[SurfaceConditionEnum] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Specimen'], 'slot_uri': 'dc_mse:surface_condition'} })
    specimen_geometry: Optional[str] = Field(default=None, description="""Specimen type and nominal geometry, e.g. \"ISO 6892-1 round, d0 = 4 mm, L0 = 20 mm\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Specimen'], 'slot_uri': 'dc_mse:specimen_geometry'} })
    was_generated_by: Optional[list[str]] = Field(default=None, description="""A slot to provide the Activity which created the EvaluatedEntity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'EvaluatedEntity'], 'slot_uri': 'prov:wasGeneratedBy'} })
    title: Optional[list[str]] = Field(default=None, description="""The slot to provide a title for the EvaluatedEntity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""The slot to provide a description for the EvaluatedEntity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""A slot to provide a secondary identifier of the EvaluatedEntity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'slot_uri': 'adms:identifier'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[QuantitativeAttribute]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_part: Optional[list[Entity]] = Field(default=None, description="""A slot to provide a part of the Entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'slot_uri': 'dcterms:hasPart'} })
    part_of: Optional[list[Entity]] = Field(default=None, description="""The slot to specify an Entity of which the Entity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class LocationInPart(ConfiguredBaseModel):
    """
    Where in the workpiece a specimen or measurement was taken. The coordinate frame (build direction, travel direction) is defined per workpiece; see the design note.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dc_mse:LocationInPart',
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE'})

    region_label: Optional[str] = Field(default=None, description="""Region name as used in the lab's cut plan (e.g. \"middle\", \"MB\", \"top left\").""", json_schema_extra = { "linkml_meta": {'domain_of': ['LocationInPart'], 'slot_uri': 'dc_mse:region_label'} })
    height_above_substrate: Optional[list[Quantity]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['LocationInPart'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:height_above_substrate'} })
    position_along_path: Optional[list[Quantity]] = Field(default=None, description="""Distance from the start of the deposition path (begin/middle/end effects).""", json_schema_extra = { "linkml_meta": {'domain_of': ['LocationInPart'],
         'is_a': 'has_quantitative_attribute',
         'recommended': True,
         'slot_uri': 'dc_mse:position_along_path'} })
    description: Optional[str] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })


class ManufacturingProcess(ProcessStepMixin, EvaluatedActivity):
    """
    Any production or preparation step (deposition, machining, heat treatment, specimen cutting). The kind goes into rdf_type/type; the settings into the realized Procedure.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Activity',
         'close_mappings': ['m4i:ProcessingStep'],
         'comments': ['A step that changes an existing workpiece lists it in '
                      'used_workpiece and the new state in generated_item (manifest '
                      'D13).'],
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'mixins': ['ProcessStepMixin'],
         'slot_usage': {'generated_item': {'inlined': False,
                                           'inlined_as_list': False,
                                           'multivalued': True,
                                           'name': 'generated_item'},
                        'has_quantitative_attribute': {'name': 'has_quantitative_attribute',
                                                       'range': 'Quantity'},
                        'id': {'name': 'id', 'required': True},
                        'realized_plan': {'inlined': True,
                                          'name': 'realized_plan',
                                          'range': 'Procedure'},
                        'used_material': {'inlined': False,
                                          'inlined_as_list': False,
                                          'multivalued': True,
                                          'name': 'used_material'},
                        'used_workpiece': {'inlined': False,
                                           'inlined_as_list': False,
                                           'multivalued': True,
                                           'name': 'used_workpiece'}}})

    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    record_type: Literal["ManufacturingProcess"] = Field(default="ManufacturingProcess", description="""Names the profile class of a record in a list whose range is a parent class (e.g. a WAAMProcedure in the list of procedures). Needed by the LinkML object loader; forms set it automatically. CoreMeta4Cat uses activity_designator for the same purpose.""", json_schema_extra = { "linkml_meta": {'designates_type': True,
         'domain_of': ['TemplateMixin', 'ManufacturingProcess', 'Characterization'],
         'slot_uri': 'dc_mse:record_type'} })
    used_material: Optional[list[str]] = Field(default=None, description="""Material consumed or transformed (wire lot, substrate plate, powder lot).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ManufacturingProcess'],
         'is_a': 'had_input_entity',
         'recommended': True,
         'slot_uri': 'prov:used'} })
    used_workpiece: Optional[list[str]] = Field(default=None, description="""An existing workpiece that is processed further (machining, heat treatment, repair).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ManufacturingProcess'],
         'is_a': 'had_input_entity',
         'recommended': True,
         'slot_uri': 'prov:used'} })
    generated_item: Optional[list[str]] = Field(default=None, description="""The workpiece or specimen produced by the step.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ManufacturingProcess'],
         'is_a': 'had_output_entity',
         'recommended': True,
         'slot_uri': 'prov:generated'} })
    realized_plan: Optional[Union[Procedure,WAAMProcedure,TensileTestProcedure]] = Field(default=None, description="""The slot to specify the Plan (i.e. directive information or procedure) that was realized by an Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity', 'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core'],
         'slot_uri': 'prov:used'} })
    started_at_time: Optional[datetime ] = Field(default=None, description="""When the activity started.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['schema:startTime'],
         'slot_uri': 'prov:startedAtTime'} })
    ended_at_time: Optional[datetime ] = Field(default=None, description="""When the activity ended.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['schema:endTime'],
         'slot_uri': 'prov:endedAtTime'} })
    precedes: Optional[list[str]] = Field(default=None, description="""An activity that started after this one ended, within the same process chain. Gives the order of steps; use had_input_activity when the later step also uses an output of this one.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['BFO:0000063'],
         'domain_of': ['ProcessStepMixin'],
         'slot_uri': 'dc_mse:precedes'} })
    used_machine: Optional[list[str]] = Field(default=None, description="""A machine or instrument from the machine pool that carried out the activity.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['m4i:hasEmployedTool'],
         'domain_of': ['ProcessStepMixin'],
         'is_a': 'carried_out_by',
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    used_tool: Optional[list[str]] = Field(default=None, description="""A tool from the tool list (torch, contact tip, indenter, extensometer, grips, cutting insert, ...).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['m4i:hasEmployedTool'],
         'is_a': 'carried_out_by',
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    uses_configuration: Optional[list[DeviceConfiguration]] = Field(default=None, description="""The configuration of a machine or tool as used in this run. Always a run-specific node that is based_on a standard configuration from the registry; it states only the settings that differ and is empty apart from based_on when nothing changed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['m4i:usesConfiguration'],
         'slot_uri': 'dc_mse:uses_configuration'} })
    title: Optional[list[str]] = Field(default=None, description="""The slot to provide a title for the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[list[str]] = Field(default=None, description="""The slot to provide a description for the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:description'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""A slot to provide a secondary identifier of the EvaluatedActivity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'adms:identifier'} })
    has_part: Optional[list[Activity]] = Field(default=None, description="""The slot to provide an Activity that is part of the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:hasPart'} })
    had_input_entity: Optional[list[Entity]] = Field(default=None, description="""The slot to specify the Entity that was used as an input of an Activity that is to be changed, consumed or transformed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:used'} })
    had_output_entity: Optional[list[Entity]] = Field(default=None, description="""The slot to specify the Entity that was generated as an output of an Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:generated'} })
    had_input_activity: Optional[list[Activity]] = Field(default=None, description="""The slot to provide a previous Activity that informed the Activity by being causally via a shared participant.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:wasInformedBy'} })
    carried_out_by: Optional[list[AgenticEntity]] = Field(default=None, description="""The slot to specify the AgenticEntity that played a certain part in carrying out the Activity, either via having a specific role, function or disposition that was realized in the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[Quantity]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    part_of: Optional[list[Activity]] = Field(default=None, description="""The slot to provide an Activity of which the Activity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class WAAMDeposition(ManufacturingProcess):
    """
    A ManufacturingProcess whose plan is a WAAMProcedure (one build, one or more walls).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Activity',
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'slot_usage': {'realized_plan': {'inlined': True,
                                          'name': 'realized_plan',
                                          'range': 'WAAMProcedure'}}})

    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    record_type: Literal["WAAMDeposition"] = Field(default="WAAMDeposition", description="""Names the profile class of a record in a list whose range is a parent class (e.g. a WAAMProcedure in the list of procedures). Needed by the LinkML object loader; forms set it automatically. CoreMeta4Cat uses activity_designator for the same purpose.""", json_schema_extra = { "linkml_meta": {'designates_type': True,
         'domain_of': ['TemplateMixin', 'ManufacturingProcess', 'Characterization'],
         'slot_uri': 'dc_mse:record_type'} })
    used_material: Optional[list[str]] = Field(default=None, description="""Material consumed or transformed (wire lot, substrate plate, powder lot).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ManufacturingProcess'],
         'is_a': 'had_input_entity',
         'recommended': True,
         'slot_uri': 'prov:used'} })
    used_workpiece: Optional[list[str]] = Field(default=None, description="""An existing workpiece that is processed further (machining, heat treatment, repair).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ManufacturingProcess'],
         'is_a': 'had_input_entity',
         'recommended': True,
         'slot_uri': 'prov:used'} })
    generated_item: Optional[list[str]] = Field(default=None, description="""The workpiece or specimen produced by the step.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ManufacturingProcess'],
         'is_a': 'had_output_entity',
         'recommended': True,
         'slot_uri': 'prov:generated'} })
    realized_plan: Optional[WAAMProcedure] = Field(default=None, description="""The slot to specify the Plan (i.e. directive information or procedure) that was realized by an Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity', 'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core'],
         'slot_uri': 'prov:used'} })
    started_at_time: Optional[datetime ] = Field(default=None, description="""When the activity started.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['schema:startTime'],
         'slot_uri': 'prov:startedAtTime'} })
    ended_at_time: Optional[datetime ] = Field(default=None, description="""When the activity ended.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['schema:endTime'],
         'slot_uri': 'prov:endedAtTime'} })
    precedes: Optional[list[str]] = Field(default=None, description="""An activity that started after this one ended, within the same process chain. Gives the order of steps; use had_input_activity when the later step also uses an output of this one.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['BFO:0000063'],
         'domain_of': ['ProcessStepMixin'],
         'slot_uri': 'dc_mse:precedes'} })
    used_machine: Optional[list[str]] = Field(default=None, description="""A machine or instrument from the machine pool that carried out the activity.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['m4i:hasEmployedTool'],
         'domain_of': ['ProcessStepMixin'],
         'is_a': 'carried_out_by',
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    used_tool: Optional[list[str]] = Field(default=None, description="""A tool from the tool list (torch, contact tip, indenter, extensometer, grips, cutting insert, ...).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['m4i:hasEmployedTool'],
         'is_a': 'carried_out_by',
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    uses_configuration: Optional[list[DeviceConfiguration]] = Field(default=None, description="""The configuration of a machine or tool as used in this run. Always a run-specific node that is based_on a standard configuration from the registry; it states only the settings that differ and is empty apart from based_on when nothing changed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['m4i:usesConfiguration'],
         'slot_uri': 'dc_mse:uses_configuration'} })
    title: Optional[list[str]] = Field(default=None, description="""The slot to provide a title for the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[list[str]] = Field(default=None, description="""The slot to provide a description for the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:description'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""A slot to provide a secondary identifier of the EvaluatedActivity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'adms:identifier'} })
    has_part: Optional[list[Activity]] = Field(default=None, description="""The slot to provide an Activity that is part of the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:hasPart'} })
    had_input_entity: Optional[list[Entity]] = Field(default=None, description="""The slot to specify the Entity that was used as an input of an Activity that is to be changed, consumed or transformed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:used'} })
    had_output_entity: Optional[list[Entity]] = Field(default=None, description="""The slot to specify the Entity that was generated as an output of an Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:generated'} })
    had_input_activity: Optional[list[Activity]] = Field(default=None, description="""The slot to provide a previous Activity that informed the Activity by being causally via a shared participant.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:wasInformedBy'} })
    carried_out_by: Optional[list[AgenticEntity]] = Field(default=None, description="""The slot to specify the AgenticEntity that played a certain part in carrying out the Activity, either via having a specific role, function or disposition that was realized in the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[Quantity]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    part_of: Optional[list[Activity]] = Field(default=None, description="""The slot to provide an Activity of which the Activity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class ProcessMonitoring(ProcessStepMixin, DataGeneratingActivity):
    """
    Recording of signals during a manufacturing step. The signals are the data.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Activity',
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'mixins': ['ProcessStepMixin'],
         'slot_usage': {'evaluated_activity': {'inlined': False,
                                               'inlined_as_list': False,
                                               'multivalued': True,
                                               'name': 'evaluated_activity',
                                               'range': 'ManufacturingProcess'}}})

    investigated_property: Optional[list[DefinedTerm]] = Field(default=None, description="""A property whose values are contained in the generated data (e.g. arc current, ultimate tensile strength). Names the property only; the values are data, not metadata.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['m4i:investigatesProperty', 'schema:variableMeasured'],
         'domain_of': ['ProcessMonitoring', 'Characterization'],
         'slot_uri': 'dc_mse:investigated_property'} })
    started_at_time: Optional[datetime ] = Field(default=None, description="""When the activity started.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['schema:startTime'],
         'slot_uri': 'prov:startedAtTime'} })
    ended_at_time: Optional[datetime ] = Field(default=None, description="""When the activity ended.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['schema:endTime'],
         'slot_uri': 'prov:endedAtTime'} })
    precedes: Optional[list[str]] = Field(default=None, description="""An activity that started after this one ended, within the same process chain. Gives the order of steps; use had_input_activity when the later step also uses an output of this one.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['BFO:0000063'],
         'domain_of': ['ProcessStepMixin'],
         'slot_uri': 'dc_mse:precedes'} })
    used_machine: Optional[list[str]] = Field(default=None, description="""A machine or instrument from the machine pool that carried out the activity.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['m4i:hasEmployedTool'],
         'domain_of': ['ProcessStepMixin'],
         'is_a': 'carried_out_by',
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    used_tool: Optional[list[str]] = Field(default=None, description="""A tool from the tool list (torch, contact tip, indenter, extensometer, grips, cutting insert, ...).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['m4i:hasEmployedTool'],
         'is_a': 'carried_out_by',
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    uses_configuration: Optional[list[DeviceConfiguration]] = Field(default=None, description="""The configuration of a machine or tool as used in this run. Always a run-specific node that is based_on a standard configuration from the registry; it states only the settings that differ and is empty apart from based_on when nothing changed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['m4i:usesConfiguration'],
         'slot_uri': 'dc_mse:uses_configuration'} })
    evaluated_entity: Optional[list[EvaluatedEntity]] = Field(default=None, description="""The slot to specify the Entity about which the DataGeneratingActivity produced information.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity'],
         'in_subset': ['domain_agnostic_core'],
         'is_a': 'had_input_entity',
         'recommended': True,
         'slot_uri': 'prov:used'} })
    evaluated_activity: Optional[list[str]] = Field(default=None, description="""The slot to specify the Activity about which the DataGeneratingActivity produced information.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity'],
         'in_subset': ['domain_agnostic_core'],
         'is_a': 'had_input_activity',
         'recommended': True,
         'slot_uri': 'prov:wasInformedBy'} })
    realized_plan: Optional[Plan] = Field(default=None, description="""The slot to specify the Plan (i.e. directive information or procedure) that was realized by an Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity', 'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core'],
         'slot_uri': 'prov:used'} })
    occurred_in: Optional[Surrounding] = Field(default=None, description="""The slot to specify the Surrounding in which an Activity took place.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity'],
         'in_subset': ['domain_agnostic_core'],
         'slot_uri': 'prov:atLocation'} })
    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    title: Optional[list[str]] = Field(default=None, description="""The slot to provide a title for the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[list[str]] = Field(default=None, description="""The slot to provide a description for the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:description'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""The slot to provide a secondary identifier of the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'adms:identifier'} })
    has_part: Optional[list[Activity]] = Field(default=None, description="""The slot to provide an Activity that is part of the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:hasPart'} })
    had_input_entity: Optional[list[Entity]] = Field(default=None, description="""The slot to specify the Entity that was used as an input of an Activity that is to be changed, consumed or transformed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:used'} })
    had_output_entity: Optional[list[Entity]] = Field(default=None, description="""The slot to specify the Entity that was generated as an output of an Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:generated'} })
    had_input_activity: Optional[list[Activity]] = Field(default=None, description="""The slot to provide a previous Activity that informed the Activity by being causally via a shared participant.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:wasInformedBy'} })
    carried_out_by: Optional[list[AgenticEntity]] = Field(default=None, description="""The slot to specify the AgenticEntity that played a certain part in carrying out the Activity, either via having a specific role, function or disposition that was realized in the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[QuantitativeAttribute]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    part_of: Optional[list[Activity]] = Field(default=None, description="""The slot to provide an Activity of which the Activity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class Characterization(ProcessStepMixin, DataGeneratingActivity):
    """
    A test or measurement on a workpiece or specimen.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Activity',
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'mixins': ['ProcessStepMixin'],
         'slot_usage': {'evaluated_entity': {'inlined': False,
                                             'inlined_as_list': False,
                                             'multivalued': True,
                                             'name': 'evaluated_entity',
                                             'range': 'EvaluatedEntity'},
                        'realized_plan': {'inlined': True,
                                          'name': 'realized_plan',
                                          'range': 'Procedure'}}})

    record_type: Literal["Characterization"] = Field(default="Characterization", description="""Names the profile class of a record in a list whose range is a parent class (e.g. a WAAMProcedure in the list of procedures). Needed by the LinkML object loader; forms set it automatically. CoreMeta4Cat uses activity_designator for the same purpose.""", json_schema_extra = { "linkml_meta": {'designates_type': True,
         'domain_of': ['TemplateMixin', 'ManufacturingProcess', 'Characterization'],
         'slot_uri': 'dc_mse:record_type'} })
    investigated_property: Optional[list[DefinedTerm]] = Field(default=None, description="""A property whose values are contained in the generated data (e.g. arc current, ultimate tensile strength). Names the property only; the values are data, not metadata.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['m4i:investigatesProperty', 'schema:variableMeasured'],
         'domain_of': ['ProcessMonitoring', 'Characterization'],
         'slot_uri': 'dc_mse:investigated_property'} })
    started_at_time: Optional[datetime ] = Field(default=None, description="""When the activity started.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['schema:startTime'],
         'slot_uri': 'prov:startedAtTime'} })
    ended_at_time: Optional[datetime ] = Field(default=None, description="""When the activity ended.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['schema:endTime'],
         'slot_uri': 'prov:endedAtTime'} })
    precedes: Optional[list[str]] = Field(default=None, description="""An activity that started after this one ended, within the same process chain. Gives the order of steps; use had_input_activity when the later step also uses an output of this one.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['BFO:0000063'],
         'domain_of': ['ProcessStepMixin'],
         'slot_uri': 'dc_mse:precedes'} })
    used_machine: Optional[list[str]] = Field(default=None, description="""A machine or instrument from the machine pool that carried out the activity.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['m4i:hasEmployedTool'],
         'domain_of': ['ProcessStepMixin'],
         'is_a': 'carried_out_by',
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    used_tool: Optional[list[str]] = Field(default=None, description="""A tool from the tool list (torch, contact tip, indenter, extensometer, grips, cutting insert, ...).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['m4i:hasEmployedTool'],
         'is_a': 'carried_out_by',
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    uses_configuration: Optional[list[DeviceConfiguration]] = Field(default=None, description="""The configuration of a machine or tool as used in this run. Always a run-specific node that is based_on a standard configuration from the registry; it states only the settings that differ and is empty apart from based_on when nothing changed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['m4i:usesConfiguration'],
         'slot_uri': 'dc_mse:uses_configuration'} })
    evaluated_entity: Optional[list[str]] = Field(default=None, description="""The slot to specify the Entity about which the DataGeneratingActivity produced information.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity'],
         'in_subset': ['domain_agnostic_core'],
         'is_a': 'had_input_entity',
         'recommended': True,
         'slot_uri': 'prov:used'} })
    evaluated_activity: Optional[list[EvaluatedActivity]] = Field(default=None, description="""The slot to specify the Activity about which the DataGeneratingActivity produced information.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity'],
         'in_subset': ['domain_agnostic_core'],
         'is_a': 'had_input_activity',
         'recommended': True,
         'slot_uri': 'prov:wasInformedBy'} })
    realized_plan: Optional[Union[Procedure,WAAMProcedure,TensileTestProcedure]] = Field(default=None, description="""The slot to specify the Plan (i.e. directive information or procedure) that was realized by an Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity', 'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core'],
         'slot_uri': 'prov:used'} })
    occurred_in: Optional[Surrounding] = Field(default=None, description="""The slot to specify the Surrounding in which an Activity took place.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity'],
         'in_subset': ['domain_agnostic_core'],
         'slot_uri': 'prov:atLocation'} })
    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    title: Optional[list[str]] = Field(default=None, description="""The slot to provide a title for the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[list[str]] = Field(default=None, description="""The slot to provide a description for the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:description'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""The slot to provide a secondary identifier of the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'adms:identifier'} })
    has_part: Optional[list[Activity]] = Field(default=None, description="""The slot to provide an Activity that is part of the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:hasPart'} })
    had_input_entity: Optional[list[Entity]] = Field(default=None, description="""The slot to specify the Entity that was used as an input of an Activity that is to be changed, consumed or transformed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:used'} })
    had_output_entity: Optional[list[Entity]] = Field(default=None, description="""The slot to specify the Entity that was generated as an output of an Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:generated'} })
    had_input_activity: Optional[list[Activity]] = Field(default=None, description="""The slot to provide a previous Activity that informed the Activity by being causally via a shared participant.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:wasInformedBy'} })
    carried_out_by: Optional[list[AgenticEntity]] = Field(default=None, description="""The slot to specify the AgenticEntity that played a certain part in carrying out the Activity, either via having a specific role, function or disposition that was realized in the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[QuantitativeAttribute]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    part_of: Optional[list[Activity]] = Field(default=None, description="""The slot to provide an Activity of which the Activity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class TensileTest(Characterization):
    """
    A Characterization whose plan is a TensileTestProcedure.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'prov:Activity',
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'slot_usage': {'realized_plan': {'inlined': True,
                                          'name': 'realized_plan',
                                          'range': 'TensileTestProcedure'}}})

    record_type: Literal["TensileTest"] = Field(default="TensileTest", description="""Names the profile class of a record in a list whose range is a parent class (e.g. a WAAMProcedure in the list of procedures). Needed by the LinkML object loader; forms set it automatically. CoreMeta4Cat uses activity_designator for the same purpose.""", json_schema_extra = { "linkml_meta": {'designates_type': True,
         'domain_of': ['TemplateMixin', 'ManufacturingProcess', 'Characterization'],
         'slot_uri': 'dc_mse:record_type'} })
    investigated_property: Optional[list[DefinedTerm]] = Field(default=None, description="""A property whose values are contained in the generated data (e.g. arc current, ultimate tensile strength). Names the property only; the values are data, not metadata.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['m4i:investigatesProperty', 'schema:variableMeasured'],
         'domain_of': ['ProcessMonitoring', 'Characterization'],
         'slot_uri': 'dc_mse:investigated_property'} })
    started_at_time: Optional[datetime ] = Field(default=None, description="""When the activity started.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['schema:startTime'],
         'slot_uri': 'prov:startedAtTime'} })
    ended_at_time: Optional[datetime ] = Field(default=None, description="""When the activity ended.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['schema:endTime'],
         'slot_uri': 'prov:endedAtTime'} })
    precedes: Optional[list[str]] = Field(default=None, description="""An activity that started after this one ended, within the same process chain. Gives the order of steps; use had_input_activity when the later step also uses an output of this one.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['BFO:0000063'],
         'domain_of': ['ProcessStepMixin'],
         'slot_uri': 'dc_mse:precedes'} })
    used_machine: Optional[list[str]] = Field(default=None, description="""A machine or instrument from the machine pool that carried out the activity.""", json_schema_extra = { "linkml_meta": {'close_mappings': ['m4i:hasEmployedTool'],
         'domain_of': ['ProcessStepMixin'],
         'is_a': 'carried_out_by',
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    used_tool: Optional[list[str]] = Field(default=None, description="""A tool from the tool list (torch, contact tip, indenter, extensometer, grips, cutting insert, ...).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['m4i:hasEmployedTool'],
         'is_a': 'carried_out_by',
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    uses_configuration: Optional[list[DeviceConfiguration]] = Field(default=None, description="""The configuration of a machine or tool as used in this run. Always a run-specific node that is based_on a standard configuration from the registry; it states only the settings that differ and is empty apart from based_on when nothing changed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProcessStepMixin'],
         'exact_mappings': ['m4i:usesConfiguration'],
         'slot_uri': 'dc_mse:uses_configuration'} })
    evaluated_entity: Optional[list[str]] = Field(default=None, description="""The slot to specify the Entity about which the DataGeneratingActivity produced information.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity'],
         'in_subset': ['domain_agnostic_core'],
         'is_a': 'had_input_entity',
         'recommended': True,
         'slot_uri': 'prov:used'} })
    evaluated_activity: Optional[list[EvaluatedActivity]] = Field(default=None, description="""The slot to specify the Activity about which the DataGeneratingActivity produced information.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity'],
         'in_subset': ['domain_agnostic_core'],
         'is_a': 'had_input_activity',
         'recommended': True,
         'slot_uri': 'prov:wasInformedBy'} })
    realized_plan: Optional[TensileTestProcedure] = Field(default=None, description="""The slot to specify the Plan (i.e. directive information or procedure) that was realized by an Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity', 'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core'],
         'slot_uri': 'prov:used'} })
    occurred_in: Optional[Surrounding] = Field(default=None, description="""The slot to specify the Surrounding in which an Activity took place.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataGeneratingActivity'],
         'in_subset': ['domain_agnostic_core'],
         'slot_uri': 'prov:atLocation'} })
    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    title: Optional[list[str]] = Field(default=None, description="""The slot to provide a title for the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:title'} })
    description: Optional[list[str]] = Field(default=None, description="""The slot to provide a description for the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:description'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""The slot to provide a secondary identifier of the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'adms:identifier'} })
    has_part: Optional[list[Activity]] = Field(default=None, description="""The slot to provide an Activity that is part of the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Catalogue', 'Entity'],
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:hasPart'} })
    had_input_entity: Optional[list[Entity]] = Field(default=None, description="""The slot to specify the Entity that was used as an input of an Activity that is to be changed, consumed or transformed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:used'} })
    had_output_entity: Optional[list[Entity]] = Field(default=None, description="""The slot to specify the Entity that was generated as an output of an Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:generated'} })
    had_input_activity: Optional[list[Activity]] = Field(default=None, description="""The slot to provide a previous Activity that informed the Activity by being causally via a shared participant.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:wasInformedBy'} })
    carried_out_by: Optional[list[AgenticEntity]] = Field(default=None, description="""The slot to specify the AgenticEntity that played a certain part in carrying out the Activity, either via having a specific role, function or disposition that was realized in the Activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'prov:wasAssociatedWith'} })
    has_qualitative_attribute: Optional[list[QualitativeAttribute]] = Field(default=None, description="""The slot to relate a qualitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    has_quantitative_attribute: Optional[list[QuantitativeAttribute]] = Field(default=None, description="""The slot to relate a quantitative attribute to an EvaluatedEntity, EvaluatedActivity or AgenticEntity""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity', 'TemplateMixin'],
         'in_subset': ['domain_agnostic_core'],
         'notes': ['not in DCAT-AP'],
         'recommended': True,
         'slot_uri': 'dcterms:relation'} })
    part_of: Optional[list[Activity]] = Field(default=None, description="""The slot to provide an Activity of which the Activity is a part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Entity'],
         'in_subset': ['domain_agnostic_core'],
         'inverse': 'has_part',
         'notes': ['not in DCAT-AP'],
         'slot_uri': 'dcterms:isPartOf'} })
    type: Optional[DefinedTerm] = Field(default=None, description="""This slot is described in more detail within the class in which it is used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    rdf_type: Optional[DefinedTerm] = Field(default=None, description="""The slot to specify the ontology class that is instantiated by an entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ClassifierMixin'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'rdf:type'} })


class ProcessMonitoringDataset(Dataset):
    """
    A dcat:Dataset recorded during a manufacturing step: generated by a ProcessMonitoring, about the ManufacturingProcess it observed.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcat:Dataset',
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'slot_usage': {'is_about_activity': {'inlined': False,
                                              'inlined_as_list': False,
                                              'multivalued': True,
                                              'name': 'is_about_activity',
                                              'range': 'ManufacturingProcess'},
                        'was_generated_by': {'inlined': True,
                                             'inlined_as_list': True,
                                             'multivalued': True,
                                             'name': 'was_generated_by',
                                             'range': 'ProcessMonitoring'}}})

    access_rights: Optional[RightsStatement] = Field(default=None, description="""Information that indicates whether the Dataset is publicly accessible, has access restrictions or is not public.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'], 'slot_uri': 'dcterms:accessRights'} })
    applicable_legislation: Optional[list[LegalResource]] = Field(default=None, description="""The legislation that mandates the creation or management of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution'],
         'slot_uri': 'dcatap:applicableLegislation'} })
    conforms_to: Optional[list[Standard]] = Field(default=None, description="""An implementing rule or other specification.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'], 'slot_uri': 'dcterms:conformsTo'} })
    contact_point: Optional[list[Kind]] = Field(default=None, description="""Contact information that can be used for sending comments about the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset', 'DatasetSeries'],
         'recommended': True,
         'slot_uri': 'dcat:contactPoint'} })
    creator: Optional[list[Agent]] = Field(default=None, description="""An entity responsible for producing the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset'], 'slot_uri': 'dcterms:creator'} })
    dataset_distribution: Optional[list[Distribution]] = Field(default=None, description="""An available Distribution for the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:distribution'} })
    description: list[str] = Field(default=..., description="""A free-text account of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    documentation: Optional[list[Document]] = Field(default=None, description="""A page or document about this Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset', 'Distribution'],
         'slot_uri': 'foaf:page'} })
    frequency: Optional[Frequency] = Field(default=None, description="""The frequency at which the Dataset is updated.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:accrualPeriodicity'} })
    geographical_coverage: Optional[list[Location]] = Field(default=None, description="""A geographic region that is covered by the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:spatial'} })
    has_version: Optional[list[Dataset]] = Field(default=None, description="""A related Dataset that is a version, edition, or adaptation of the described Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:hasVersion'} })
    identifier: Optional[list[str]] = Field(default=None, description="""The main identifier for the Dataset, e.g. the URI or other unique identifier in the context of the Catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:identifier'} })
    in_series: Optional[list[DatasetSeries]] = Field(default=None, description="""A dataset series of which the dataset is part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:inSeries'} })
    is_referenced_by: Optional[list[Resource]] = Field(default=None, description="""A related resource, such as a publication, that references, cites, or otherwise points to the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:isReferencedBy'} })
    keyword: Optional[list[str]] = Field(default=None, description="""A keyword or tag describing the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'],
         'recommended': True,
         'slot_uri': 'dcat:keyword'} })
    landing_page: Optional[list[Document]] = Field(default=None, description="""A web page that provides access to the Dataset, its Distributions and/or additional information.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'], 'slot_uri': 'dcat:landingPage'} })
    language: Optional[list[LinguisticSystem]] = Field(default=None, description="""A language of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'CatalogueRecord', 'Dataset', 'Distribution'],
         'slot_uri': 'dcterms:language'} })
    modification_date: Optional[date] = Field(default=None, description="""The most recent date on which the Dataset was changed or modified.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue',
                       'CatalogueRecord',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution'],
         'slot_uri': 'dcterms:modified'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""A secondary identifier of the Dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'slot_uri': 'adms:identifier'} })
    provenance: Optional[list[ProvenanceStatement]] = Field(default=None, description="""A statement about the lineage of a Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:provenance'} })
    publisher: Optional[Agent] = Field(default=None, description="""An entity (organisation) responsible for making the Dataset available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'DataService', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:publisher'} })
    qualified_attribution: Optional[list[Attribution]] = Field(default=None, description="""An Agent having some form of responsibility for the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'prov:qualifiedAttribution'} })
    qualified_relation: Optional[list[Relationship]] = Field(default=None, description="""A description of a relationship with another resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:qualifiedRelation'} })
    related_resource: Optional[list[Resource]] = Field(default=None, description="""A related resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:relation'} })
    release_date: Optional[date] = Field(default=None, description="""The date of formal issuance (e.g., publication) of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries', 'Distribution'],
         'slot_uri': 'dcterms:issued'} })
    sample: Optional[list[Distribution]] = Field(default=None, description="""A sample distribution of the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'adms:sample'} })
    source: Optional[list[Dataset]] = Field(default=None, description="""A related Dataset from which the described Dataset is derived.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:source'} })
    spatial_resolution: Optional[Decimal] = Field(default=None, description="""The minimum spatial separation resolvable in a dataset, measured in meters.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'Distribution'],
         'slot_uri': 'dcat:spatialResolutionInMeters'} })
    temporal_coverage: Optional[list[PeriodOfTime]] = Field(default=None, description="""A temporal period that the Dataset covers.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:temporal'} })
    temporal_resolution: Optional[str] = Field(default=None, description="""The minimum time period resolvable in the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'Distribution'],
         'slot_uri': 'dcat:temporalResolution'} })
    theme: Optional[list[Concept]] = Field(default=None, description="""A category of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'],
         'recommended': True,
         'slot_uri': 'dcat:theme'} })
    title: list[str] = Field(default=..., description="""A name given to the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    type: Optional[list[Concept]] = Field(default=None, description="""A type of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    version: Optional[str] = Field(default=None, description="""The version indicator (name or identifier) of a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:version'} })
    version_notes: Optional[list[str]] = Field(default=None, description="""A description of the differences between this version and a previous version of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'adms:versionNotes'} })
    was_generated_by: list[ProcessMonitoring] = Field(default=..., description="""An activity that generated, or provides the business context for, the creation of the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'EvaluatedEntity'],
         'notes': ['stricter than DCAT-AP'],
         'slot_uri': 'prov:wasGeneratedBy'} })
    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    is_about_entity: Optional[list[EvaluatedEntity]] = Field(default=None, description="""A slot to provide the EvaluatedEntity a Dataset is about.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'],
         'exact_mappings': ['IAO:0000136'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:subject'} })
    is_about_activity: Optional[list[str]] = Field(default=None, description="""A slot to provide the EvaluatedActivity a Dataset is about.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'],
         'exact_mappings': ['IAO:0000136'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:subject'} })


class CharacterizationDataset(Dataset):
    """
    A dcat:Dataset from a test or measurement: generated by a Characterization, about the workpiece or specimen it characterised.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'dcat:Dataset',
         'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE',
         'slot_usage': {'is_about_entity': {'inlined': False,
                                            'inlined_as_list': False,
                                            'multivalued': True,
                                            'name': 'is_about_entity',
                                            'range': 'EvaluatedEntity'},
                        'was_generated_by': {'inlined': True,
                                             'inlined_as_list': True,
                                             'multivalued': True,
                                             'name': 'was_generated_by',
                                             'range': 'Characterization'}}})

    access_rights: Optional[RightsStatement] = Field(default=None, description="""Information that indicates whether the Dataset is publicly accessible, has access restrictions or is not public.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'], 'slot_uri': 'dcterms:accessRights'} })
    applicable_legislation: Optional[list[LegalResource]] = Field(default=None, description="""The legislation that mandates the creation or management of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution'],
         'slot_uri': 'dcatap:applicableLegislation'} })
    conforms_to: Optional[list[Standard]] = Field(default=None, description="""An implementing rule or other specification.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'], 'slot_uri': 'dcterms:conformsTo'} })
    contact_point: Optional[list[Kind]] = Field(default=None, description="""Contact information that can be used for sending comments about the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset', 'DatasetSeries'],
         'recommended': True,
         'slot_uri': 'dcat:contactPoint'} })
    creator: Optional[list[Agent]] = Field(default=None, description="""An entity responsible for producing the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset'], 'slot_uri': 'dcterms:creator'} })
    dataset_distribution: Optional[list[Distribution]] = Field(default=None, description="""An available Distribution for the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:distribution'} })
    description: list[str] = Field(default=..., description="""A free-text account of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant',
                       'LocationInPart'],
         'slot_uri': 'dcterms:description'} })
    documentation: Optional[list[Document]] = Field(default=None, description="""A page or document about this Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset', 'Distribution'],
         'slot_uri': 'foaf:page'} })
    frequency: Optional[Frequency] = Field(default=None, description="""The frequency at which the Dataset is updated.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:accrualPeriodicity'} })
    geographical_coverage: Optional[list[Location]] = Field(default=None, description="""A geographic region that is covered by the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:spatial'} })
    has_version: Optional[list[Dataset]] = Field(default=None, description="""A related Dataset that is a version, edition, or adaptation of the described Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:hasVersion'} })
    identifier: Optional[list[str]] = Field(default=None, description="""The main identifier for the Dataset, e.g. the URI or other unique identifier in the context of the Catalogue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:identifier'} })
    in_series: Optional[list[DatasetSeries]] = Field(default=None, description="""A dataset series of which the dataset is part.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:inSeries'} })
    is_referenced_by: Optional[list[Resource]] = Field(default=None, description="""A related resource, such as a publication, that references, cites, or otherwise points to the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:isReferencedBy'} })
    keyword: Optional[list[str]] = Field(default=None, description="""A keyword or tag describing the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'],
         'recommended': True,
         'slot_uri': 'dcat:keyword'} })
    landing_page: Optional[list[Document]] = Field(default=None, description="""A web page that provides access to the Dataset, its Distributions and/or additional information.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'], 'slot_uri': 'dcat:landingPage'} })
    language: Optional[list[LinguisticSystem]] = Field(default=None, description="""A language of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'CatalogueRecord', 'Dataset', 'Distribution'],
         'slot_uri': 'dcterms:language'} })
    modification_date: Optional[date] = Field(default=None, description="""The most recent date on which the Dataset was changed or modified.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue',
                       'CatalogueRecord',
                       'Dataset',
                       'DatasetSeries',
                       'Distribution'],
         'slot_uri': 'dcterms:modified'} })
    other_identifier: Optional[list[Identifier]] = Field(default=None, description="""A secondary identifier of the Dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity', 'AgenticEntity', 'Dataset', 'Entity'],
         'slot_uri': 'adms:identifier'} })
    provenance: Optional[list[ProvenanceStatement]] = Field(default=None, description="""A statement about the lineage of a Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:provenance'} })
    publisher: Optional[Agent] = Field(default=None, description="""An entity (organisation) responsible for making the Dataset available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'DataService', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:publisher'} })
    qualified_attribution: Optional[list[Attribution]] = Field(default=None, description="""An Agent having some form of responsibility for the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'prov:qualifiedAttribution'} })
    qualified_relation: Optional[list[Relationship]] = Field(default=None, description="""A description of a relationship with another resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:qualifiedRelation'} })
    related_resource: Optional[list[Resource]] = Field(default=None, description="""A related resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:relation'} })
    release_date: Optional[date] = Field(default=None, description="""The date of formal issuance (e.g., publication) of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries', 'Distribution'],
         'slot_uri': 'dcterms:issued'} })
    sample: Optional[list[Distribution]] = Field(default=None, description="""A sample distribution of the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'adms:sample'} })
    source: Optional[list[Dataset]] = Field(default=None, description="""A related Dataset from which the described Dataset is derived.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcterms:source'} })
    spatial_resolution: Optional[Decimal] = Field(default=None, description="""The minimum spatial separation resolvable in a dataset, measured in meters.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'Distribution'],
         'slot_uri': 'dcat:spatialResolutionInMeters'} })
    temporal_coverage: Optional[list[PeriodOfTime]] = Field(default=None, description="""A temporal period that the Dataset covers.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Catalogue', 'Dataset', 'DatasetSeries'],
         'slot_uri': 'dcterms:temporal'} })
    temporal_resolution: Optional[str] = Field(default=None, description="""The minimum time period resolvable in the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'Distribution'],
         'slot_uri': 'dcat:temporalResolution'} })
    theme: Optional[list[Concept]] = Field(default=None, description="""A category of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataService', 'Dataset'],
         'recommended': True,
         'slot_uri': 'dcat:theme'} })
    title: list[str] = Field(default=..., description="""A name given to the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Any',
                       'Attribution',
                       'Catalogue',
                       'CatalogueRecord',
                       'ChecksumAlgorithm',
                       'Concept',
                       'ConceptScheme',
                       'DataService',
                       'Dataset',
                       'DatasetSeries',
                       'DefinedTerm',
                       'Distribution',
                       'Document',
                       'Entity',
                       'Frequency',
                       'Geometry',
                       'Identifier',
                       'LegalResource',
                       'LicenseDocument',
                       'LinguisticSystem',
                       'MediaType',
                       'MediaTypeOrExtent',
                       'PeriodOfTime',
                       'Plan',
                       'Policy',
                       'ProvenanceStatement',
                       'QualitativeAttribute',
                       'QuantitativeAttribute',
                       'Resource',
                       'RightsStatement',
                       'Role',
                       'Standard',
                       'SupportiveEntity',
                       'Surrounding',
                       'TimeInstant'],
         'slot_uri': 'dcterms:title'} })
    type: Optional[list[Concept]] = Field(default=None, description="""A type of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Agent', 'ClassifierMixin', 'Dataset', 'LicenseDocument'],
         'slot_uri': 'dcterms:type'} })
    version: Optional[str] = Field(default=None, description="""The version indicator (name or identifier) of a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'dcat:version'} })
    version_notes: Optional[list[str]] = Field(default=None, description="""A description of the differences between this version and a previous version of the Dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'], 'slot_uri': 'adms:versionNotes'} })
    was_generated_by: list[Union[Characterization,TensileTest]] = Field(default=..., description="""An activity that generated, or provides the business context for, the creation of the dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset', 'EvaluatedEntity'],
         'notes': ['stricter than DCAT-AP'],
         'slot_uri': 'prov:wasGeneratedBy'} })
    id: str = Field(default=..., description="""A slot to provide an URI for an entity within this schema.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Activity',
                       'AgenticEntity',
                       'Dataset',
                       'DefinedTerm',
                       'Document',
                       'Entity',
                       'LegalResource',
                       'LicenseDocument',
                       'Resource',
                       'TemplateMixin',
                       'Material',
                       'Workpiece',
                       'Specimen',
                       'ManufacturingProcess'],
         'in_subset': ['domain_agnostic_core']} })
    is_about_entity: Optional[list[str]] = Field(default=None, description="""A slot to provide the EvaluatedEntity a Dataset is about.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'],
         'exact_mappings': ['IAO:0000136'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:subject'} })
    is_about_activity: Optional[list[EvaluatedActivity]] = Field(default=None, description="""A slot to provide the EvaluatedActivity a Dataset is about.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Dataset'],
         'exact_mappings': ['IAO:0000136'],
         'in_subset': ['domain_agnostic_core'],
         'recommended': True,
         'slot_uri': 'dcterms:subject'} })


class Registry(ConfiguredBaseModel):
    """
    Container for the shared records: machine pool, tool list, material lots, standard procedures, standard configurations, and the workpieces and process steps that datasets refer to. Not a dcat:Dataset (no generating activity); serialised as plain RDF.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/HendrikBorgelt/dc_MSE'})

    machines: Optional[list[Machine]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Registry'], 'slot_uri': 'dc_mse:machines'} })
    tools: Optional[list[Tool]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Registry'], 'slot_uri': 'dc_mse:tools'} })
    materials: Optional[list[Material]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Registry'], 'slot_uri': 'dc_mse:materials'} })
    procedures: Optional[list[Union[Procedure,WAAMProcedure,TensileTestProcedure]]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Registry'], 'slot_uri': 'dc_mse:procedures'} })
    device_configurations: Optional[list[DeviceConfiguration]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Registry'], 'slot_uri': 'dc_mse:device_configurations'} })
    workpieces: Optional[list[Workpiece]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Registry'], 'slot_uri': 'dc_mse:workpieces'} })
    specimens: Optional[list[Specimen]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Registry'], 'slot_uri': 'dc_mse:specimens'} })
    process_steps: Optional[list[Union[ManufacturingProcess,WAAMDeposition]]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Registry'], 'slot_uri': 'dc_mse:process_steps'} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Agent.model_rebuild()
Catalogue.model_rebuild()
CatalogueRecord.model_rebuild()
Checksum.model_rebuild()
ClassifierMixin.model_rebuild()
Activity.model_rebuild()
AgenticEntity.model_rebuild()
DataGeneratingActivity.model_rebuild()
DataAnalysis.model_rebuild()
DataService.model_rebuild()
Dataset.model_rebuild()
AnalysisDataset.model_rebuild()
DatasetSeries.model_rebuild()
DefinedTerm.model_rebuild()
Device.model_rebuild()
Distribution.model_rebuild()
Entity.model_rebuild()
EvaluatedActivity.model_rebuild()
EvaluatedEntity.model_rebuild()
AnalysisSourceData.model_rebuild()
Kind.model_rebuild()
Location.model_rebuild()
Plan.model_rebuild()
QualitativeAttribute.model_rebuild()
QuantitativeAttribute.model_rebuild()
Relationship.model_rebuild()
Software.model_rebuild()
SupportiveEntity.model_rebuild()
Attribution.model_rebuild()
ChecksumAlgorithm.model_rebuild()
Concept.model_rebuild()
ConceptScheme.model_rebuild()
Document.model_rebuild()
Frequency.model_rebuild()
Geometry.model_rebuild()
Identifier.model_rebuild()
LegalResource.model_rebuild()
LicenseDocument.model_rebuild()
LinguisticSystem.model_rebuild()
MediaType.model_rebuild()
MediaTypeOrExtent.model_rebuild()
PeriodOfTime.model_rebuild()
Policy.model_rebuild()
ProvenanceStatement.model_rebuild()
Resource.model_rebuild()
RightsStatement.model_rebuild()
Role.model_rebuild()
Standard.model_rebuild()
Surrounding.model_rebuild()
TimeInstant.model_rebuild()
ProcessStepMixin.model_rebuild()
TemplateMixin.model_rebuild()
EquipmentMixin.model_rebuild()
WAAMSettingsMixin.model_rebuild()
TensileTestSettingsMixin.model_rebuild()
Quantity.model_rebuild()
Machine.model_rebuild()
Tool.model_rebuild()
Procedure.model_rebuild()
WAAMProcedure.model_rebuild()
TensileTestProcedure.model_rebuild()
DeviceConfiguration.model_rebuild()
Material.model_rebuild()
Workpiece.model_rebuild()
Specimen.model_rebuild()
LocationInPart.model_rebuild()
ManufacturingProcess.model_rebuild()
WAAMDeposition.model_rebuild()
ProcessMonitoring.model_rebuild()
Characterization.model_rebuild()
TensileTest.model_rebuild()
ProcessMonitoringDataset.model_rebuild()
CharacterizationDataset.model_rebuild()
Registry.model_rebuild()
