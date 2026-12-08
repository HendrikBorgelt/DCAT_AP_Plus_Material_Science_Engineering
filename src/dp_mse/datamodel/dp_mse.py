# Auto generated from dp_mse.yaml by pythongen.py version: 0.0.1
# Schema: dc_MSE
#
# id: https://w3id.org/HendrikBorgelt/dc_MSE
# description: A dcat-ap-plus profile for Material Science Engineering
# license: MIT

import dataclasses
import re
from dataclasses import dataclass
from datetime import (
    date,
    datetime,
    time
)
from typing import (
    Any,
    ClassVar,
    Dict,
    List,
    Optional,
    Union
)

from jsonasobj2 import (
    JsonObj,
    as_dict
)
from linkml_runtime.linkml_model.meta import (
    EnumDefinition,
    PermissibleValue,
    PvFormulaOptions
)
from linkml_runtime.utils.curienamespace import CurieNamespace
from linkml_runtime.utils.enumerations import EnumDefinitionImpl
from linkml_runtime.utils.formatutils import (
    camelcase,
    sfx,
    underscore
)
from linkml_runtime.utils.metamodelcore import (
    bnode,
    empty_dict,
    empty_list
)
from linkml_runtime.utils.slot import Slot
from linkml_runtime.utils.yamlutils import (
    YAMLRoot,
    extended_float,
    extended_int,
    extended_str
)
from rdflib import (
    Namespace,
    URIRef
)

from linkml_runtime.linkml_model.types import Boolean, Date, Datetime, Decimal, Float, Integer, String, Uriorcurie
from linkml_runtime.utils.metamodelcore import Bool, Decimal, URIorCURIE, XSDDate, XSDDateTime

metamodel_version = "1.12.0"
version = None

# Namespaces
AFE = CurieNamespace('AFE', 'http://purl.allotrope.org/ontologies/equipment#AFE_')
BFO = CurieNamespace('BFO', 'http://purl.obolibrary.org/obo/BFO_')
IAO = CurieNamespace('IAO', 'http://purl.obolibrary.org/obo/IAO_')
NCIT = CurieNamespace('NCIT', 'http://purl.obolibrary.org/obo/NCIT_')
OBI = CurieNamespace('OBI', 'http://purl.obolibrary.org/obo/OBI_')
SIO = CurieNamespace('SIO', 'http://semanticscience.org/resource/SIO_')
ADMS = CurieNamespace('adms', 'http://www.w3.org/ns/adms#')
DC_MSE = CurieNamespace('dc_mse', 'https://w3id.org/HendrikBorgelt/dc_MSE/')
DCAT = CurieNamespace('dcat', 'http://www.w3.org/ns/dcat#')
DCATAP = CurieNamespace('dcatap', 'http://data.europa.eu/r5r/')
DCATAP_PLUS = CurieNamespace('dcatap_plus', 'https://w3id.org/nfdi-de/dcat-ap-plus/')
DCTERMS = CurieNamespace('dcterms', 'http://purl.org/dc/terms/')
ELI = CurieNamespace('eli', 'http://data.europa.eu/eli/ontology#')
EPOS = CurieNamespace('epos', 'https://www.epos-eu.org/epos-dcat-ap#')
EX = CurieNamespace('ex', 'http://example.org/')
FOAF = CurieNamespace('foaf', 'http://xmlns.com/foaf/0.1/')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
LOCN = CurieNamespace('locn', 'http://www.w3.org/ns/locn#')
M4I = CurieNamespace('m4i', 'http://w3id.org/nfdi4ing/metadata4ing#')
ODRL = CurieNamespace('odrl', 'http://www.w3.org/ns/odrl/2/')
PROV = CurieNamespace('prov', 'http://www.w3.org/ns/prov#')
QUANTITYKIND = CurieNamespace('quantitykind', 'http://qudt.org/vocab/quantitykind/')
QUDT = CurieNamespace('qudt', 'http://qudt.org/schema/qudt/')
RDF = CurieNamespace('rdf', 'http://www.w3.org/1999/02/22-rdf-syntax-ns#')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
SCHEMA = CurieNamespace('schema', 'http://schema.org/')
SKOS = CurieNamespace('skos', 'http://www.w3.org/2004/02/skos/core#')
SPDX = CurieNamespace('spdx', 'http://spdx.org/rdf/terms#')
TIME = CurieNamespace('time', 'http://www.w3.org/2006/time#')
UNIT = CurieNamespace('unit', 'http://qudt.org/vocab/unit/')
VCARD = CurieNamespace('vcard', 'http://www.w3.org/2006/vcard/ns#')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = DC_MSE


# Types
class Duration(String):
    """ The datatype that represents durations of time. """
    type_class_uri = XSD["duration"]
    type_class_curie = "xsd:duration"
    type_name = "duration"
    type_model_uri = DC_MSE.Duration


class HexBinary(String):
    """ The datatype that represents arbitrary hex-encoded binary data. """
    type_class_uri = XSD["hexBinary"]
    type_class_curie = "xsd:hexBinary"
    type_name = "hexBinary"
    type_model_uri = DC_MSE.HexBinary


class NonNegativeInteger(Integer):
    """ The datatype that represents non-negative integers. """
    type_class_uri = XSD["nonNegativeInteger"]
    type_class_curie = "xsd:nonNegativeInteger"
    type_name = "nonNegativeInteger"
    type_model_uri = DC_MSE.NonNegativeInteger


# Class references
class TemplateMixinId(URIorCURIE):
    pass


class ActivityId(URIorCURIE):
    pass


class AgenticEntityId(URIorCURIE):
    pass


class DataGeneratingActivityId(ActivityId):
    pass


class ProcessMonitoringId(DataGeneratingActivityId):
    pass


class CharacterizationId(DataGeneratingActivityId):
    pass


class TensileTestId(CharacterizationId):
    pass


class DataAnalysisId(DataGeneratingActivityId):
    pass


class DatasetId(URIorCURIE):
    pass


class ProcessMonitoringDatasetId(DatasetId):
    pass


class CharacterizationDatasetId(DatasetId):
    pass


class AnalysisDatasetId(DatasetId):
    pass


class DefinedTermId(URIorCURIE):
    pass


class DeviceId(AgenticEntityId):
    pass


class MachineId(DeviceId):
    pass


class ToolId(DeviceId):
    pass


class EntityId(URIorCURIE):
    pass


class MaterialId(EntityId):
    pass


class EvaluatedActivityId(ActivityId):
    pass


class ManufacturingProcessId(EvaluatedActivityId):
    pass


class WAAMDepositionId(ManufacturingProcessId):
    pass


class EvaluatedEntityId(EntityId):
    pass


class WorkpieceId(EvaluatedEntityId):
    pass


class SpecimenId(EvaluatedEntityId):
    pass


class AnalysisSourceDataId(EvaluatedEntityId):
    pass


class ProcedureId(URIorCURIE):
    pass


class WAAMProcedureId(ProcedureId):
    pass


class TensileTestProcedureId(ProcedureId):
    pass


class DeviceConfigurationId(URIorCURIE):
    pass


class SoftwareId(AgenticEntityId):
    pass


class DocumentId(URIorCURIE):
    pass


class LegalResourceId(URIorCURIE):
    pass


class LicenseDocumentId(URIorCURIE):
    pass


class ResourceId(URIorCURIE):
    pass


@dataclass(repr=False)
class ProcessStepMixin(YAMLRoot):
    """
    The recurring description every activity in this profile shares, after the metadata4ing processing-step pattern:
    what kind (rdf_type/type), when, with which machine, tools and configuration, following which procedure, with
    which inputs and outputs, as part of and before which other steps. Kind, plan, inputs, outputs and parts come from
    DCAT-AP+ Activity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DC_MSE["ProcessStepMixin"]
    class_class_curie: ClassVar[str] = "dc_mse:ProcessStepMixin"
    class_name: ClassVar[str] = "ProcessStepMixin"
    class_model_uri: ClassVar[URIRef] = DC_MSE.ProcessStepMixin

    started_at_time: Optional[Union[str, XSDDateTime]] = None
    ended_at_time: Optional[Union[str, XSDDateTime]] = None
    precedes: Optional[Union[Union[str, ActivityId], list[Union[str, ActivityId]]]] = empty_list()
    used_machine: Optional[Union[Union[str, MachineId], list[Union[str, MachineId]]]] = empty_list()
    used_tool: Optional[Union[Union[str, ToolId], list[Union[str, ToolId]]]] = empty_list()
    uses_configuration: Optional[Union[dict[Union[str, DeviceConfigurationId], Union[dict, "DeviceConfiguration"]], list[Union[dict, "DeviceConfiguration"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.started_at_time is not None and not isinstance(self.started_at_time, XSDDateTime):
            self.started_at_time = XSDDateTime(self.started_at_time)

        if self.ended_at_time is not None and not isinstance(self.ended_at_time, XSDDateTime):
            self.ended_at_time = XSDDateTime(self.ended_at_time)

        if not isinstance(self.precedes, list):
            self.precedes = [self.precedes] if self.precedes is not None else []
        self.precedes = [v if isinstance(v, ActivityId) else ActivityId(v) for v in self.precedes]

        if not isinstance(self.used_machine, list):
            self.used_machine = [self.used_machine] if self.used_machine is not None else []
        self.used_machine = [v if isinstance(v, MachineId) else MachineId(v) for v in self.used_machine]

        if not isinstance(self.used_tool, list):
            self.used_tool = [self.used_tool] if self.used_tool is not None else []
        self.used_tool = [v if isinstance(v, ToolId) else ToolId(v) for v in self.used_tool]

        self._normalize_inlined_as_list(slot_name="uses_configuration", slot_type=DeviceConfiguration, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TemplateMixin(YAMLRoot):
    """
    Makes a plan reusable: it gets an IRI, a version and a status, and it can be based_on another template. Templates
    live in the registry. A run always carries its own plan or configuration node that is based_on a template and
    states only the settings that differ (none, if nothing changed).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DC_MSE["TemplateMixin"]
    class_class_curie: ClassVar[str] = "dc_mse:TemplateMixin"
    class_name: ClassVar[str] = "TemplateMixin"
    class_model_uri: ClassVar[URIRef] = DC_MSE.TemplateMixin

    id: Union[str, TemplateMixinId] = None
    record_type: Optional[str] = None
    template_version: Optional[str] = None
    previous_version: Optional[str] = None
    based_on: Optional[str] = None
    template_status: Optional[Union[str, "TemplateStatusEnum"]] = None
    document_reference: Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]] = empty_dict()
    has_quantitative_attribute: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    has_qualitative_attribute: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TemplateMixinId):
            self.id = TemplateMixinId(self.id)

        self.record_type = str(self.class_name)

        if self.template_version is not None and not isinstance(self.template_version, str):
            self.template_version = str(self.template_version)

        if self.previous_version is not None and not isinstance(self.previous_version, str):
            self.previous_version = str(self.previous_version)

        if self.based_on is not None and not isinstance(self.based_on, str):
            self.based_on = str(self.based_on)

        if self.template_status is not None and not isinstance(self.template_status, TemplateStatusEnum):
            self.template_status = TemplateStatusEnum(self.template_status)

        self._normalize_inlined_as_list(slot_name="document_reference", slot_type=Document, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="has_quantitative_attribute", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="has_qualitative_attribute", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


    def __new__(cls, *args, **kwargs):

        type_designator = "record_type"
        if not type_designator in kwargs:
            return super().__new__(cls,*args,**kwargs)
        else:
            type_designator_value = kwargs[type_designator]
            target_cls = cls._class_for("class_name", type_designator_value)


            if target_cls is None:
                raise ValueError(f"Wrong type designator value: class {cls.__name__} "
                                 f"has no subclass with ['class_name']='{kwargs[type_designator]}'")
            return super().__new__(target_cls,*args,**kwargs)



@dataclass(repr=False)
class EquipmentMixin(YAMLRoot):
    """
    The identity and normal context of a machine or tool: who made it, which model and serial number, where it stands,
    what it can do, and the configuration it is normally used with.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DC_MSE["EquipmentMixin"]
    class_class_curie: ClassVar[str] = "dc_mse:EquipmentMixin"
    class_name: ClassVar[str] = "EquipmentMixin"
    class_model_uri: ClassVar[URIRef] = DC_MSE.EquipmentMixin

    manufacturer: Optional[str] = None
    model_name: Optional[str] = None
    serial_number: Optional[str] = None
    located_in: Optional[Union[dict, "Surrounding"]] = None
    capable_of: Optional[Union[dict[Union[str, DefinedTermId], Union[dict, "DefinedTerm"]], list[Union[dict, "DefinedTerm"]]]] = empty_dict()
    standard_configuration: Optional[Union[str, DeviceConfigurationId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.manufacturer is not None and not isinstance(self.manufacturer, str):
            self.manufacturer = str(self.manufacturer)

        if self.model_name is not None and not isinstance(self.model_name, str):
            self.model_name = str(self.model_name)

        if self.serial_number is not None and not isinstance(self.serial_number, str):
            self.serial_number = str(self.serial_number)

        if self.located_in is not None and not isinstance(self.located_in, Surrounding):
            self.located_in = Surrounding(**as_dict(self.located_in))

        self._normalize_inlined_as_list(slot_name="capable_of", slot_type=DefinedTerm, key_name="id", keyed=True)

        if self.standard_configuration is not None and not isinstance(self.standard_configuration, DeviceConfigurationId):
            self.standard_configuration = DeviceConfigurationId(self.standard_configuration)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class WAAMSettingsMixin(YAMLRoot):
    """
    The named WAAM settings; everything else goes into the generic attributes.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DC_MSE["WAAMSettingsMixin"]
    class_class_curie: ClassVar[str] = "dc_mse:WAAMSettingsMixin"
    class_name: ClassVar[str] = "WAAMSettingsMixin"
    class_model_uri: ClassVar[URIRef] = DC_MSE.WAAMSettingsMixin

    arc_process_variant: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    wire_feed_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    travel_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    contact_tip_to_work_distance: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    shielding_gas: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    shielding_gas_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    interpass_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    interlayer_dwell_logic: Optional[Union[str, "DwellLogicEnum"]] = None
    interlayer_dwell_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    deposition_strategy: Optional[Union[str, "DepositionStrategyEnum"]] = None
    programmed_layer_height: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    number_of_layers: Optional[int] = None
    toolpath_program: Optional[Union[dict, "Document"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="arc_process_variant", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="wire_feed_speed", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="travel_speed", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="contact_tip_to_work_distance", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="shielding_gas", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="shielding_gas_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="interpass_temperature", slot_type=Quantity, key_name="value", keyed=False)

        if self.interlayer_dwell_logic is not None and not isinstance(self.interlayer_dwell_logic, DwellLogicEnum):
            self.interlayer_dwell_logic = DwellLogicEnum(self.interlayer_dwell_logic)

        self._normalize_inlined_as_list(slot_name="interlayer_dwell_time", slot_type=Quantity, key_name="value", keyed=False)

        if self.deposition_strategy is not None and not isinstance(self.deposition_strategy, DepositionStrategyEnum):
            self.deposition_strategy = DepositionStrategyEnum(self.deposition_strategy)

        self._normalize_inlined_as_list(slot_name="programmed_layer_height", slot_type=Quantity, key_name="value", keyed=False)

        if self.number_of_layers is not None and not isinstance(self.number_of_layers, int):
            self.number_of_layers = int(self.number_of_layers)

        if self.toolpath_program is not None and not isinstance(self.toolpath_program, Document):
            self.toolpath_program = Document(**as_dict(self.toolpath_program))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TensileTestSettingsMixin(YAMLRoot):
    """
    The named tensile-test settings (catalogue TC2); used by TensileTestProcedure.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DC_MSE["TensileTestSettingsMixin"]
    class_class_curie: ClassVar[str] = "dc_mse:TensileTestSettingsMixin"
    class_name: ClassVar[str] = "TensileTestSettingsMixin"
    class_model_uri: ClassVar[URIRef] = DC_MSE.TensileTestSettingsMixin

    test_standard: Optional[Union[Union[dict, "Standard"], list[Union[dict, "Standard"]]]] = empty_list()
    test_rate_control: Optional[Union[str, "TestRateControlEnum"]] = None
    test_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    test_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if not isinstance(self.test_standard, list):
            self.test_standard = [self.test_standard] if self.test_standard is not None else []
        self.test_standard = [v if isinstance(v, Standard) else Standard(**as_dict(v)) for v in self.test_standard]

        if self.test_rate_control is not None and not isinstance(self.test_rate_control, TestRateControlEnum):
            self.test_rate_control = TestRateControlEnum(self.test_rate_control)

        self._normalize_inlined_as_list(slot_name="test_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="test_temperature", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LocationInPart(YAMLRoot):
    """
    Where in the workpiece a specimen or measurement was taken. The coordinate frame (build direction, travel
    direction) is defined per workpiece; see the design note.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DC_MSE["LocationInPart"]
    class_class_curie: ClassVar[str] = "dc_mse:LocationInPart"
    class_name: ClassVar[str] = "LocationInPart"
    class_model_uri: ClassVar[URIRef] = DC_MSE.LocationInPart

    region_label: Optional[str] = None
    height_above_substrate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    position_along_path: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.region_label is not None and not isinstance(self.region_label, str):
            self.region_label = str(self.region_label)

        self._normalize_inlined_as_list(slot_name="height_above_substrate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="position_along_path", slot_type=Quantity, key_name="value", keyed=False)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Registry(YAMLRoot):
    """
    Container for the shared records: machine pool, tool list, material lots, standard procedures, standard
    configurations, and the workpieces and process steps that datasets refer to. Not a dcat:Dataset (no generating
    activity); serialised as plain RDF.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DC_MSE["Registry"]
    class_class_curie: ClassVar[str] = "dc_mse:Registry"
    class_name: ClassVar[str] = "Registry"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Registry

    machines: Optional[Union[dict[Union[str, MachineId], Union[dict, "Machine"]], list[Union[dict, "Machine"]]]] = empty_dict()
    tools: Optional[Union[dict[Union[str, ToolId], Union[dict, "Tool"]], list[Union[dict, "Tool"]]]] = empty_dict()
    materials: Optional[Union[dict[Union[str, MaterialId], Union[dict, "Material"]], list[Union[dict, "Material"]]]] = empty_dict()
    procedures: Optional[Union[dict[Union[str, ProcedureId], Union[dict, "Procedure"]], list[Union[dict, "Procedure"]]]] = empty_dict()
    device_configurations: Optional[Union[dict[Union[str, DeviceConfigurationId], Union[dict, "DeviceConfiguration"]], list[Union[dict, "DeviceConfiguration"]]]] = empty_dict()
    workpieces: Optional[Union[dict[Union[str, WorkpieceId], Union[dict, "Workpiece"]], list[Union[dict, "Workpiece"]]]] = empty_dict()
    specimens: Optional[Union[dict[Union[str, SpecimenId], Union[dict, "Specimen"]], list[Union[dict, "Specimen"]]]] = empty_dict()
    process_steps: Optional[Union[dict[Union[str, ManufacturingProcessId], Union[dict, "ManufacturingProcess"]], list[Union[dict, "ManufacturingProcess"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="machines", slot_type=Machine, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="tools", slot_type=Tool, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="materials", slot_type=Material, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="procedures", slot_type=Procedure, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="device_configurations", slot_type=DeviceConfiguration, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="workpieces", slot_type=Workpiece, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="specimens", slot_type=Specimen, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="process_steps", slot_type=ManufacturingProcess, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Activity(YAMLRoot):
    """
    See [DCAT-AP specs:Activity](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Activity)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Activity"]
    class_class_curie: ClassVar[str] = "prov:Activity"
    class_name: ClassVar[str] = "Activity"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Activity

    id: Union[str, ActivityId] = None
    title: Optional[Union[str, list[str]]] = empty_list()
    description: Optional[Union[str, list[str]]] = empty_list()
    other_identifier: Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]] = empty_list()
    has_part: Optional[Union[dict[Union[str, ActivityId], Union[dict, "Activity"]], list[Union[dict, "Activity"]]]] = empty_dict()
    had_input_entity: Optional[Union[dict[Union[str, EntityId], Union[dict, "Entity"]], list[Union[dict, "Entity"]]]] = empty_dict()
    had_output_entity: Optional[Union[dict[Union[str, EntityId], Union[dict, "Entity"]], list[Union[dict, "Entity"]]]] = empty_dict()
    had_input_activity: Optional[Union[dict[Union[str, ActivityId], Union[dict, "Activity"]], list[Union[dict, "Activity"]]]] = empty_dict()
    carried_out_by: Optional[Union[dict[Union[str, AgenticEntityId], Union[dict, "AgenticEntity"]], list[Union[dict, "AgenticEntity"]]]] = empty_dict()
    has_qualitative_attribute: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    has_quantitative_attribute: Optional[Union[Union[dict, "QuantitativeAttribute"], list[Union[dict, "QuantitativeAttribute"]]]] = empty_list()
    part_of: Optional[Union[dict[Union[str, ActivityId], Union[dict, "Activity"]], list[Union[dict, "Activity"]]]] = empty_dict()
    type: Optional[Union[dict, "DefinedTerm"]] = None
    rdf_type: Optional[Union[dict, "DefinedTerm"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ActivityId):
            self.id = ActivityId(self.id)

        if not isinstance(self.title, list):
            self.title = [self.title] if self.title is not None else []
        self.title = [v if isinstance(v, str) else str(v) for v in self.title]

        if not isinstance(self.description, list):
            self.description = [self.description] if self.description is not None else []
        self.description = [v if isinstance(v, str) else str(v) for v in self.description]

        self._normalize_inlined_as_list(slot_name="other_identifier", slot_type=Identifier, key_name="notation", keyed=False)

        self._normalize_inlined_as_list(slot_name="has_part", slot_type=Activity, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="had_input_entity", slot_type=Entity, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="had_output_entity", slot_type=Entity, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="had_input_activity", slot_type=Activity, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="carried_out_by", slot_type=AgenticEntity, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="has_qualitative_attribute", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="has_quantitative_attribute", slot_type=QuantitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="part_of", slot_type=Activity, key_name="id", keyed=True)

        if self.type is not None and not isinstance(self.type, DefinedTerm):
            self.type = DefinedTerm(**as_dict(self.type))

        if self.rdf_type is not None and not isinstance(self.rdf_type, DefinedTerm):
            self.rdf_type = DefinedTerm(**as_dict(self.rdf_type))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Agent(YAMLRoot):
    """
    See [DCAT-AP specs:Agent](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Agent)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = FOAF["Agent"]
    class_class_curie: ClassVar[str] = "foaf:Agent"
    class_name: ClassVar[str] = "Agent"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Agent

    name: Union[str, list[str]] = None
    type: Optional[Union[dict, "Concept"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, list):
            self.name = [self.name] if self.name is not None else []
        self.name = [v if isinstance(v, str) else str(v) for v in self.name]

        if self.type is not None and not isinstance(self.type, Concept):
            self.type = Concept(**as_dict(self.type))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AgenticEntity(YAMLRoot):
    """
    An entity that is somehow responsible for an Activity to take place.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Agent"]
    class_class_curie: ClassVar[str] = "prov:Agent"
    class_name: ClassVar[str] = "AgenticEntity"
    class_model_uri: ClassVar[URIRef] = DC_MSE.AgenticEntity

    id: Union[str, AgenticEntityId] = None
    title: Optional[str] = None
    description: Optional[str] = None
    other_identifier: Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]] = empty_list()
    has_qualitative_attribute: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    has_quantitative_attribute: Optional[Union[Union[dict, "QuantitativeAttribute"], list[Union[dict, "QuantitativeAttribute"]]]] = empty_list()
    has_part: Optional[Union[dict[Union[str, AgenticEntityId], Union[dict, "AgenticEntity"]], list[Union[dict, "AgenticEntity"]]]] = empty_dict()
    part_of: Optional[Union[dict[Union[str, AgenticEntityId], Union[dict, "AgenticEntity"]], list[Union[dict, "AgenticEntity"]]]] = empty_dict()
    type: Optional[Union[dict, "DefinedTerm"]] = None
    rdf_type: Optional[Union[dict, "DefinedTerm"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AgenticEntityId):
            self.id = AgenticEntityId(self.id)

        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        self._normalize_inlined_as_list(slot_name="other_identifier", slot_type=Identifier, key_name="notation", keyed=False)

        self._normalize_inlined_as_list(slot_name="has_qualitative_attribute", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="has_quantitative_attribute", slot_type=QuantitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="has_part", slot_type=AgenticEntity, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="part_of", slot_type=AgenticEntity, key_name="id", keyed=True)

        if self.type is not None and not isinstance(self.type, DefinedTerm):
            self.type = DefinedTerm(**as_dict(self.type))

        if self.rdf_type is not None and not isinstance(self.rdf_type, DefinedTerm):
            self.rdf_type = DefinedTerm(**as_dict(self.rdf_type))

        super().__post_init__(**kwargs)


Any = Any

@dataclass(repr=False)
class Catalogue(YAMLRoot):
    """
    See [DCAT-AP specs:Catalogue](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Catalogue)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCAT["Catalog"]
    class_class_curie: ClassVar[str] = "dcat:Catalog"
    class_name: ClassVar[str] = "Catalogue"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Catalogue

    description: Union[str, list[str]] = None
    publisher: Union[dict, Agent] = None
    title: Union[str, list[str]] = None
    applicable_legislation: Optional[Union[dict[Union[str, LegalResourceId], Union[dict, "LegalResource"]], list[Union[dict, "LegalResource"]]]] = empty_dict()
    catalogue: Optional[Union[Union[dict, "Catalogue"], list[Union[dict, "Catalogue"]]]] = empty_list()
    creator: Optional[Union[dict, Agent]] = None
    geographical_coverage: Optional[Union[Union[dict, "Location"], list[Union[dict, "Location"]]]] = empty_list()
    has_dataset: Optional[Union[dict[Union[str, DatasetId], Union[dict, "Dataset"]], list[Union[dict, "Dataset"]]]] = empty_dict()
    has_part: Optional[Union[Union[dict, "Catalogue"], list[Union[dict, "Catalogue"]]]] = empty_list()
    homepage: Optional[Union[dict, "Document"]] = None
    language: Optional[Union[Union[dict, "LinguisticSystem"], list[Union[dict, "LinguisticSystem"]]]] = empty_list()
    licence: Optional[Union[dict, "LicenseDocument"]] = None
    modification_date: Optional[Union[str, XSDDate]] = None
    record: Optional[Union[Union[dict, "CatalogueRecord"], list[Union[dict, "CatalogueRecord"]]]] = empty_list()
    release_date: Optional[Union[str, XSDDate]] = None
    rights: Optional[Union[dict, "RightsStatement"]] = None
    service: Optional[Union[Union[dict, "DataService"], list[Union[dict, "DataService"]]]] = empty_list()
    temporal_coverage: Optional[Union[Union[dict, "PeriodOfTime"], list[Union[dict, "PeriodOfTime"]]]] = empty_list()
    themes: Optional[Union[Union[dict, "ConceptScheme"], list[Union[dict, "ConceptScheme"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.description):
            self.MissingRequiredField("description")
        if not isinstance(self.description, list):
            self.description = [self.description] if self.description is not None else []
        self.description = [v if isinstance(v, str) else str(v) for v in self.description]

        if self._is_empty(self.publisher):
            self.MissingRequiredField("publisher")
        if not isinstance(self.publisher, Agent):
            self.publisher = Agent(**as_dict(self.publisher))

        if self._is_empty(self.title):
            self.MissingRequiredField("title")
        if not isinstance(self.title, list):
            self.title = [self.title] if self.title is not None else []
        self.title = [v if isinstance(v, str) else str(v) for v in self.title]

        self._normalize_inlined_as_list(slot_name="applicable_legislation", slot_type=LegalResource, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="catalogue", slot_type=Catalogue, key_name="description", keyed=False)

        if self.creator is not None and not isinstance(self.creator, Agent):
            self.creator = Agent(**as_dict(self.creator))

        if not isinstance(self.geographical_coverage, list):
            self.geographical_coverage = [self.geographical_coverage] if self.geographical_coverage is not None else []
        self.geographical_coverage = [v if isinstance(v, Location) else Location(**as_dict(v)) for v in self.geographical_coverage]

        self._normalize_inlined_as_list(slot_name="has_dataset", slot_type=Dataset, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="has_part", slot_type=Catalogue, key_name="description", keyed=False)

        if self.homepage is not None and not isinstance(self.homepage, Document):
            self.homepage = Document(**as_dict(self.homepage))

        if not isinstance(self.language, list):
            self.language = [self.language] if self.language is not None else []
        self.language = [v if isinstance(v, LinguisticSystem) else LinguisticSystem(**as_dict(v)) for v in self.language]

        if self.licence is not None and not isinstance(self.licence, LicenseDocument):
            self.licence = LicenseDocument(**as_dict(self.licence))

        if self.modification_date is not None and not isinstance(self.modification_date, XSDDate):
            self.modification_date = XSDDate(self.modification_date)

        self._normalize_inlined_as_list(slot_name="record", slot_type=CatalogueRecord, key_name="modification_date", keyed=False)

        if self.release_date is not None and not isinstance(self.release_date, XSDDate):
            self.release_date = XSDDate(self.release_date)

        if self.rights is not None and not isinstance(self.rights, RightsStatement):
            self.rights = RightsStatement(**as_dict(self.rights))

        self._normalize_inlined_as_list(slot_name="service", slot_type=DataService, key_name="title", keyed=False)

        if not isinstance(self.temporal_coverage, list):
            self.temporal_coverage = [self.temporal_coverage] if self.temporal_coverage is not None else []
        self.temporal_coverage = [v if isinstance(v, PeriodOfTime) else PeriodOfTime(**as_dict(v)) for v in self.temporal_coverage]

        self._normalize_inlined_as_list(slot_name="themes", slot_type=ConceptScheme, key_name="title", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CatalogueRecord(YAMLRoot):
    """
    See [DCAT-AP specs:CatalogueRecord](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#CatalogueRecord)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCAT["CatalogRecord"]
    class_class_curie: ClassVar[str] = "dcat:CatalogRecord"
    class_name: ClassVar[str] = "CatalogueRecord"
    class_model_uri: ClassVar[URIRef] = DC_MSE.CatalogueRecord

    modification_date: Union[str, XSDDate] = None
    primary_topic: Union[dict, Catalogue, str, DatasetId, "DatasetSeries", "DataService"] = None
    application_profile: Optional[Union[Union[dict, "Standard"], list[Union[dict, "Standard"]]]] = empty_list()
    change_type: Optional[Union[dict, "Concept"]] = None
    description: Optional[Union[str, list[str]]] = empty_list()
    language: Optional[Union[Union[dict, "LinguisticSystem"], list[Union[dict, "LinguisticSystem"]]]] = empty_list()
    listing_date: Optional[Union[str, XSDDate]] = None
    source_metadata: Optional[Union[dict, "CatalogueRecord"]] = None
    title: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.modification_date):
            self.MissingRequiredField("modification_date")
        if not isinstance(self.modification_date, XSDDate):
            self.modification_date = XSDDate(self.modification_date)

        if self._is_empty(self.primary_topic):
            self.MissingRequiredField("primary_topic")
        if not isinstance(self.primary_topic, (Catalogue, DatasetId, DatasetSeries, DataService)):
            value = self.primary_topic
            for _coerce in (lambda: Catalogue(**as_dict(value)), lambda: DatasetId(value), lambda: DatasetSeries(**as_dict(value)), lambda: DataService(**as_dict(value))):
                try:
                    self.primary_topic = _coerce()
                    break
                except (ValueError, TypeError):
                    continue
            else:
                raise ValueError(f"None of the candidate types Union[Catalogue, DatasetId, DatasetSeries, DataService] could be constructed from {value!r} for slot primary_topic")

        if not isinstance(self.application_profile, list):
            self.application_profile = [self.application_profile] if self.application_profile is not None else []
        self.application_profile = [v if isinstance(v, Standard) else Standard(**as_dict(v)) for v in self.application_profile]

        if self.change_type is not None and not isinstance(self.change_type, Concept):
            self.change_type = Concept(**as_dict(self.change_type))

        if not isinstance(self.description, list):
            self.description = [self.description] if self.description is not None else []
        self.description = [v if isinstance(v, str) else str(v) for v in self.description]

        if not isinstance(self.language, list):
            self.language = [self.language] if self.language is not None else []
        self.language = [v if isinstance(v, LinguisticSystem) else LinguisticSystem(**as_dict(v)) for v in self.language]

        if self.listing_date is not None and not isinstance(self.listing_date, XSDDate):
            self.listing_date = XSDDate(self.listing_date)

        if self.source_metadata is not None and not isinstance(self.source_metadata, CatalogueRecord):
            self.source_metadata = CatalogueRecord(**as_dict(self.source_metadata))

        if not isinstance(self.title, list):
            self.title = [self.title] if self.title is not None else []
        self.title = [v if isinstance(v, str) else str(v) for v in self.title]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Checksum(YAMLRoot):
    """
    See [DCAT-AP specs:Checksum](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Checksum)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = SPDX["Checksum"]
    class_class_curie: ClassVar[str] = "spdx:Checksum"
    class_name: ClassVar[str] = "Checksum"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Checksum

    algorithm: Union[dict, "ChecksumAlgorithm"] = None
    checksum_value: Union[str, HexBinary] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.algorithm):
            self.MissingRequiredField("algorithm")
        if not isinstance(self.algorithm, ChecksumAlgorithm):
            self.algorithm = ChecksumAlgorithm(**as_dict(self.algorithm))

        if self._is_empty(self.checksum_value):
            self.MissingRequiredField("checksum_value")
        if not isinstance(self.checksum_value, HexBinary):
            self.checksum_value = HexBinary(self.checksum_value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ClassifierMixin(YAMLRoot):
    """
    A mixin with which an entity of this schema can be classified via an additional rdf:type or dcterms:type assertion.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCATAP_PLUS["ClassifierMixin"]
    class_class_curie: ClassVar[str] = "dcatap_plus:ClassifierMixin"
    class_name: ClassVar[str] = "ClassifierMixin"
    class_model_uri: ClassVar[URIRef] = DC_MSE.ClassifierMixin

    type: Optional[Union[dict, "DefinedTerm"]] = None
    rdf_type: Optional[Union[dict, "DefinedTerm"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.type is not None and not isinstance(self.type, DefinedTerm):
            self.type = DefinedTerm(**as_dict(self.type))

        if self.rdf_type is not None and not isinstance(self.rdf_type, DefinedTerm):
            self.rdf_type = DefinedTerm(**as_dict(self.rdf_type))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DataGeneratingActivity(Activity):
    """
    An Activity (process) that has the objective to produce information (in form of a dataset) about another Activity
    or Entity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Activity"]
    class_class_curie: ClassVar[str] = "prov:Activity"
    class_name: ClassVar[str] = "DataGeneratingActivity"
    class_model_uri: ClassVar[URIRef] = DC_MSE.DataGeneratingActivity

    id: Union[str, DataGeneratingActivityId] = None
    evaluated_entity: Optional[Union[dict[Union[str, EvaluatedEntityId], Union[dict, "EvaluatedEntity"]], list[Union[dict, "EvaluatedEntity"]]]] = empty_dict()
    evaluated_activity: Optional[Union[dict[Union[str, EvaluatedActivityId], Union[dict, "EvaluatedActivity"]], list[Union[dict, "EvaluatedActivity"]]]] = empty_dict()
    realized_plan: Optional[Union[dict, "Plan"]] = None
    occurred_in: Optional[Union[dict, "Surrounding"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DataGeneratingActivityId):
            self.id = DataGeneratingActivityId(self.id)

        self._normalize_inlined_as_list(slot_name="evaluated_entity", slot_type=EvaluatedEntity, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="evaluated_activity", slot_type=EvaluatedActivity, key_name="id", keyed=True)

        if self.realized_plan is not None and not isinstance(self.realized_plan, Plan):
            self.realized_plan = Plan(**as_dict(self.realized_plan))

        if self.occurred_in is not None and not isinstance(self.occurred_in, Surrounding):
            self.occurred_in = Surrounding(**as_dict(self.occurred_in))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ProcessMonitoring(DataGeneratingActivity):
    """
    Recording of signals during a manufacturing step. The signals are the data.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Activity"]
    class_class_curie: ClassVar[str] = "prov:Activity"
    class_name: ClassVar[str] = "ProcessMonitoring"
    class_model_uri: ClassVar[URIRef] = DC_MSE.ProcessMonitoring

    id: Union[str, ProcessMonitoringId] = None
    investigated_property: Optional[Union[dict[Union[str, DefinedTermId], Union[dict, "DefinedTerm"]], list[Union[dict, "DefinedTerm"]]]] = empty_dict()
    evaluated_activity: Optional[Union[dict[Union[str, ManufacturingProcessId], Union[dict, "ManufacturingProcess"]], list[Union[dict, "ManufacturingProcess"]]]] = empty_dict()
    started_at_time: Optional[Union[str, XSDDateTime]] = None
    ended_at_time: Optional[Union[str, XSDDateTime]] = None
    precedes: Optional[Union[Union[str, ActivityId], list[Union[str, ActivityId]]]] = empty_list()
    used_machine: Optional[Union[Union[str, MachineId], list[Union[str, MachineId]]]] = empty_list()
    used_tool: Optional[Union[Union[str, ToolId], list[Union[str, ToolId]]]] = empty_list()
    uses_configuration: Optional[Union[dict[Union[str, DeviceConfigurationId], Union[dict, "DeviceConfiguration"]], list[Union[dict, "DeviceConfiguration"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ProcessMonitoringId):
            self.id = ProcessMonitoringId(self.id)

        self._normalize_inlined_as_list(slot_name="investigated_property", slot_type=DefinedTerm, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="evaluated_activity", slot_type=ManufacturingProcess, key_name="id", keyed=True)

        if self.started_at_time is not None and not isinstance(self.started_at_time, XSDDateTime):
            self.started_at_time = XSDDateTime(self.started_at_time)

        if self.ended_at_time is not None and not isinstance(self.ended_at_time, XSDDateTime):
            self.ended_at_time = XSDDateTime(self.ended_at_time)

        if not isinstance(self.precedes, list):
            self.precedes = [self.precedes] if self.precedes is not None else []
        self.precedes = [v if isinstance(v, ActivityId) else ActivityId(v) for v in self.precedes]

        if not isinstance(self.used_machine, list):
            self.used_machine = [self.used_machine] if self.used_machine is not None else []
        self.used_machine = [v if isinstance(v, MachineId) else MachineId(v) for v in self.used_machine]

        if not isinstance(self.used_tool, list):
            self.used_tool = [self.used_tool] if self.used_tool is not None else []
        self.used_tool = [v if isinstance(v, ToolId) else ToolId(v) for v in self.used_tool]

        self._normalize_inlined_as_list(slot_name="uses_configuration", slot_type=DeviceConfiguration, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Characterization(DataGeneratingActivity):
    """
    A test or measurement on a workpiece or specimen.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Activity"]
    class_class_curie: ClassVar[str] = "prov:Activity"
    class_name: ClassVar[str] = "Characterization"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Characterization

    id: Union[str, CharacterizationId] = None
    record_type: Optional[str] = None
    investigated_property: Optional[Union[dict[Union[str, DefinedTermId], Union[dict, "DefinedTerm"]], list[Union[dict, "DefinedTerm"]]]] = empty_dict()
    evaluated_entity: Optional[Union[dict[Union[str, EvaluatedEntityId], Union[dict, "EvaluatedEntity"]], list[Union[dict, "EvaluatedEntity"]]]] = empty_dict()
    realized_plan: Optional[Union[dict, "Procedure"]] = None
    started_at_time: Optional[Union[str, XSDDateTime]] = None
    ended_at_time: Optional[Union[str, XSDDateTime]] = None
    precedes: Optional[Union[Union[str, ActivityId], list[Union[str, ActivityId]]]] = empty_list()
    used_machine: Optional[Union[Union[str, MachineId], list[Union[str, MachineId]]]] = empty_list()
    used_tool: Optional[Union[Union[str, ToolId], list[Union[str, ToolId]]]] = empty_list()
    uses_configuration: Optional[Union[dict[Union[str, DeviceConfigurationId], Union[dict, "DeviceConfiguration"]], list[Union[dict, "DeviceConfiguration"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CharacterizationId):
            self.id = CharacterizationId(self.id)

        self.record_type = str(self.class_name)

        self._normalize_inlined_as_list(slot_name="investigated_property", slot_type=DefinedTerm, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="evaluated_entity", slot_type=EvaluatedEntity, key_name="id", keyed=True)

        if self.realized_plan is not None and not isinstance(self.realized_plan, Procedure):
            self.realized_plan = Procedure(**as_dict(self.realized_plan))

        if self.started_at_time is not None and not isinstance(self.started_at_time, XSDDateTime):
            self.started_at_time = XSDDateTime(self.started_at_time)

        if self.ended_at_time is not None and not isinstance(self.ended_at_time, XSDDateTime):
            self.ended_at_time = XSDDateTime(self.ended_at_time)

        if not isinstance(self.precedes, list):
            self.precedes = [self.precedes] if self.precedes is not None else []
        self.precedes = [v if isinstance(v, ActivityId) else ActivityId(v) for v in self.precedes]

        if not isinstance(self.used_machine, list):
            self.used_machine = [self.used_machine] if self.used_machine is not None else []
        self.used_machine = [v if isinstance(v, MachineId) else MachineId(v) for v in self.used_machine]

        if not isinstance(self.used_tool, list):
            self.used_tool = [self.used_tool] if self.used_tool is not None else []
        self.used_tool = [v if isinstance(v, ToolId) else ToolId(v) for v in self.used_tool]

        self._normalize_inlined_as_list(slot_name="uses_configuration", slot_type=DeviceConfiguration, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


    def __new__(cls, *args, **kwargs):

        type_designator = "record_type"
        if not type_designator in kwargs:
            return super().__new__(cls,*args,**kwargs)
        else:
            type_designator_value = kwargs[type_designator]
            target_cls = cls._class_for("class_name", type_designator_value)


            if target_cls is None:
                raise ValueError(f"Wrong type designator value: class {cls.__name__} "
                                 f"has no subclass with ['class_name']='{kwargs[type_designator]}'")
            return super().__new__(target_cls,*args,**kwargs)



@dataclass(repr=False)
class TensileTest(Characterization):
    """
    A Characterization whose plan is a TensileTestProcedure.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Activity"]
    class_class_curie: ClassVar[str] = "prov:Activity"
    class_name: ClassVar[str] = "TensileTest"
    class_model_uri: ClassVar[URIRef] = DC_MSE.TensileTest

    id: Union[str, TensileTestId] = None
    realized_plan: Optional[Union[dict, "TensileTestProcedure"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TensileTestId):
            self.id = TensileTestId(self.id)

        if self.realized_plan is not None and not isinstance(self.realized_plan, TensileTestProcedure):
            self.realized_plan = TensileTestProcedure(**as_dict(self.realized_plan))

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class DataAnalysis(DataGeneratingActivity):
    """
    An Activity that evaluates the data produced by another Activity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Activity"]
    class_class_curie: ClassVar[str] = "prov:Activity"
    class_name: ClassVar[str] = "DataAnalysis"
    class_model_uri: ClassVar[URIRef] = DC_MSE.DataAnalysis

    id: Union[str, DataAnalysisId] = None
    evaluated_entity: Optional[Union[dict[Union[str, AnalysisSourceDataId], Union[dict, "AnalysisSourceData"]], list[Union[dict, "AnalysisSourceData"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DataAnalysisId):
            self.id = DataAnalysisId(self.id)

        self._normalize_inlined_as_list(slot_name="evaluated_entity", slot_type=AnalysisSourceData, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DataService(YAMLRoot):
    """
    See [DCAT-AP specs:DataService](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#DataService)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCAT["DataService"]
    class_class_curie: ClassVar[str] = "dcat:DataService"
    class_name: ClassVar[str] = "DataService"
    class_model_uri: ClassVar[URIRef] = DC_MSE.DataService

    endpoint_URL: Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]] = empty_dict()
    title: Union[str, list[str]] = None
    access_rights: Optional[Union[dict, "RightsStatement"]] = None
    applicable_legislation: Optional[Union[dict[Union[str, LegalResourceId], Union[dict, "LegalResource"]], list[Union[dict, "LegalResource"]]]] = empty_dict()
    conforms_to: Optional[Union[Union[dict, "Standard"], list[Union[dict, "Standard"]]]] = empty_list()
    contact_point: Optional[Union[Union[dict, "Kind"], list[Union[dict, "Kind"]]]] = empty_list()
    description: Optional[Union[str, list[str]]] = empty_list()
    documentation: Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]] = empty_dict()
    endpoint_description: Optional[Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]]] = empty_dict()
    format: Optional[Union[Union[dict, "MediaTypeOrExtent"], list[Union[dict, "MediaTypeOrExtent"]]]] = empty_list()
    keyword: Optional[Union[str, list[str]]] = empty_list()
    landing_page: Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]] = empty_dict()
    licence: Optional[Union[dict, "LicenseDocument"]] = None
    publisher: Optional[Union[dict, Agent]] = None
    serves_dataset: Optional[Union[dict[Union[str, DatasetId], Union[dict, "Dataset"]], list[Union[dict, "Dataset"]]]] = empty_dict()
    theme: Optional[Union[Union[dict, "Concept"], list[Union[dict, "Concept"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.endpoint_URL):
            self.MissingRequiredField("endpoint_URL")
        self._normalize_inlined_as_list(slot_name="endpoint_URL", slot_type=Resource, key_name="id", keyed=True)

        if self._is_empty(self.title):
            self.MissingRequiredField("title")
        if not isinstance(self.title, list):
            self.title = [self.title] if self.title is not None else []
        self.title = [v if isinstance(v, str) else str(v) for v in self.title]

        if self.access_rights is not None and not isinstance(self.access_rights, RightsStatement):
            self.access_rights = RightsStatement(**as_dict(self.access_rights))

        self._normalize_inlined_as_list(slot_name="applicable_legislation", slot_type=LegalResource, key_name="id", keyed=True)

        if not isinstance(self.conforms_to, list):
            self.conforms_to = [self.conforms_to] if self.conforms_to is not None else []
        self.conforms_to = [v if isinstance(v, Standard) else Standard(**as_dict(v)) for v in self.conforms_to]

        if not isinstance(self.contact_point, list):
            self.contact_point = [self.contact_point] if self.contact_point is not None else []
        self.contact_point = [v if isinstance(v, Kind) else Kind(**as_dict(v)) for v in self.contact_point]

        if not isinstance(self.description, list):
            self.description = [self.description] if self.description is not None else []
        self.description = [v if isinstance(v, str) else str(v) for v in self.description]

        self._normalize_inlined_as_list(slot_name="documentation", slot_type=Document, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="endpoint_description", slot_type=Resource, key_name="id", keyed=True)

        if not isinstance(self.format, list):
            self.format = [self.format] if self.format is not None else []
        self.format = [v if isinstance(v, MediaTypeOrExtent) else MediaTypeOrExtent(**as_dict(v)) for v in self.format]

        if not isinstance(self.keyword, list):
            self.keyword = [self.keyword] if self.keyword is not None else []
        self.keyword = [v if isinstance(v, str) else str(v) for v in self.keyword]

        self._normalize_inlined_as_list(slot_name="landing_page", slot_type=Document, key_name="id", keyed=True)

        if self.licence is not None and not isinstance(self.licence, LicenseDocument):
            self.licence = LicenseDocument(**as_dict(self.licence))

        if self.publisher is not None and not isinstance(self.publisher, Agent):
            self.publisher = Agent(**as_dict(self.publisher))

        self._normalize_inlined_as_list(slot_name="serves_dataset", slot_type=Dataset, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="theme", slot_type=Concept, key_name="preferred_label", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Dataset(YAMLRoot):
    """
    A collection of data, published or curated by a single agent, and available for access or download in one or more
    representations.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCAT["Dataset"]
    class_class_curie: ClassVar[str] = "dcat:Dataset"
    class_name: ClassVar[str] = "Dataset"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Dataset

    id: Union[str, DatasetId] = None
    description: Union[str, list[str]] = None
    title: Union[str, list[str]] = None
    was_generated_by: Union[dict[Union[str, DataGeneratingActivityId], Union[dict, DataGeneratingActivity]], list[Union[dict, DataGeneratingActivity]]] = empty_dict()
    access_rights: Optional[Union[dict, "RightsStatement"]] = None
    applicable_legislation: Optional[Union[dict[Union[str, LegalResourceId], Union[dict, "LegalResource"]], list[Union[dict, "LegalResource"]]]] = empty_dict()
    conforms_to: Optional[Union[Union[dict, "Standard"], list[Union[dict, "Standard"]]]] = empty_list()
    contact_point: Optional[Union[Union[dict, "Kind"], list[Union[dict, "Kind"]]]] = empty_list()
    creator: Optional[Union[Union[dict, Agent], list[Union[dict, Agent]]]] = empty_list()
    dataset_distribution: Optional[Union[Union[dict, "Distribution"], list[Union[dict, "Distribution"]]]] = empty_list()
    documentation: Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]] = empty_dict()
    frequency: Optional[Union[dict, "Frequency"]] = None
    geographical_coverage: Optional[Union[Union[dict, "Location"], list[Union[dict, "Location"]]]] = empty_list()
    has_version: Optional[Union[dict[Union[str, DatasetId], Union[dict, "Dataset"]], list[Union[dict, "Dataset"]]]] = empty_dict()
    identifier: Optional[Union[str, list[str]]] = empty_list()
    in_series: Optional[Union[Union[dict, "DatasetSeries"], list[Union[dict, "DatasetSeries"]]]] = empty_list()
    is_referenced_by: Optional[Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]]] = empty_dict()
    keyword: Optional[Union[str, list[str]]] = empty_list()
    landing_page: Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]] = empty_dict()
    language: Optional[Union[Union[dict, "LinguisticSystem"], list[Union[dict, "LinguisticSystem"]]]] = empty_list()
    modification_date: Optional[Union[str, XSDDate]] = None
    other_identifier: Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]] = empty_list()
    provenance: Optional[Union[Union[dict, "ProvenanceStatement"], list[Union[dict, "ProvenanceStatement"]]]] = empty_list()
    publisher: Optional[Union[dict, Agent]] = None
    qualified_attribution: Optional[Union[Union[dict, "Attribution"], list[Union[dict, "Attribution"]]]] = empty_list()
    qualified_relation: Optional[Union[Union[dict, "Relationship"], list[Union[dict, "Relationship"]]]] = empty_list()
    related_resource: Optional[Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]]] = empty_dict()
    release_date: Optional[Union[str, XSDDate]] = None
    sample: Optional[Union[Union[dict, "Distribution"], list[Union[dict, "Distribution"]]]] = empty_list()
    source: Optional[Union[dict[Union[str, DatasetId], Union[dict, "Dataset"]], list[Union[dict, "Dataset"]]]] = empty_dict()
    spatial_resolution: Optional[Decimal] = None
    temporal_coverage: Optional[Union[Union[dict, "PeriodOfTime"], list[Union[dict, "PeriodOfTime"]]]] = empty_list()
    temporal_resolution: Optional[Union[str, Duration]] = None
    theme: Optional[Union[Union[dict, "Concept"], list[Union[dict, "Concept"]]]] = empty_list()
    type: Optional[Union[Union[dict, "Concept"], list[Union[dict, "Concept"]]]] = empty_list()
    version: Optional[str] = None
    version_notes: Optional[Union[str, list[str]]] = empty_list()
    is_about_entity: Optional[Union[dict[Union[str, EvaluatedEntityId], Union[dict, "EvaluatedEntity"]], list[Union[dict, "EvaluatedEntity"]]]] = empty_dict()
    is_about_activity: Optional[Union[dict[Union[str, EvaluatedActivityId], Union[dict, "EvaluatedActivity"]], list[Union[dict, "EvaluatedActivity"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DatasetId):
            self.id = DatasetId(self.id)

        if self._is_empty(self.description):
            self.MissingRequiredField("description")
        if not isinstance(self.description, list):
            self.description = [self.description] if self.description is not None else []
        self.description = [v if isinstance(v, str) else str(v) for v in self.description]

        if self._is_empty(self.title):
            self.MissingRequiredField("title")
        if not isinstance(self.title, list):
            self.title = [self.title] if self.title is not None else []
        self.title = [v if isinstance(v, str) else str(v) for v in self.title]

        if self._is_empty(self.was_generated_by):
            self.MissingRequiredField("was_generated_by")
        self._normalize_inlined_as_list(slot_name="was_generated_by", slot_type=DataGeneratingActivity, key_name="id", keyed=True)

        if self.access_rights is not None and not isinstance(self.access_rights, RightsStatement):
            self.access_rights = RightsStatement(**as_dict(self.access_rights))

        self._normalize_inlined_as_list(slot_name="applicable_legislation", slot_type=LegalResource, key_name="id", keyed=True)

        if not isinstance(self.conforms_to, list):
            self.conforms_to = [self.conforms_to] if self.conforms_to is not None else []
        self.conforms_to = [v if isinstance(v, Standard) else Standard(**as_dict(v)) for v in self.conforms_to]

        if not isinstance(self.contact_point, list):
            self.contact_point = [self.contact_point] if self.contact_point is not None else []
        self.contact_point = [v if isinstance(v, Kind) else Kind(**as_dict(v)) for v in self.contact_point]

        self._normalize_inlined_as_list(slot_name="creator", slot_type=Agent, key_name="name", keyed=False)

        if not isinstance(self.dataset_distribution, list):
            self.dataset_distribution = [self.dataset_distribution] if self.dataset_distribution is not None else []
        self.dataset_distribution = [v if isinstance(v, Distribution) else Distribution(**as_dict(v)) for v in self.dataset_distribution]

        self._normalize_inlined_as_list(slot_name="documentation", slot_type=Document, key_name="id", keyed=True)

        if self.frequency is not None and not isinstance(self.frequency, Frequency):
            self.frequency = Frequency(**as_dict(self.frequency))

        if not isinstance(self.geographical_coverage, list):
            self.geographical_coverage = [self.geographical_coverage] if self.geographical_coverage is not None else []
        self.geographical_coverage = [v if isinstance(v, Location) else Location(**as_dict(v)) for v in self.geographical_coverage]

        self._normalize_inlined_as_list(slot_name="has_version", slot_type=Dataset, key_name="id", keyed=True)

        if not isinstance(self.identifier, list):
            self.identifier = [self.identifier] if self.identifier is not None else []
        self.identifier = [v if isinstance(v, str) else str(v) for v in self.identifier]

        self._normalize_inlined_as_list(slot_name="in_series", slot_type=DatasetSeries, key_name="description", keyed=False)

        self._normalize_inlined_as_list(slot_name="is_referenced_by", slot_type=Resource, key_name="id", keyed=True)

        if not isinstance(self.keyword, list):
            self.keyword = [self.keyword] if self.keyword is not None else []
        self.keyword = [v if isinstance(v, str) else str(v) for v in self.keyword]

        self._normalize_inlined_as_list(slot_name="landing_page", slot_type=Document, key_name="id", keyed=True)

        if not isinstance(self.language, list):
            self.language = [self.language] if self.language is not None else []
        self.language = [v if isinstance(v, LinguisticSystem) else LinguisticSystem(**as_dict(v)) for v in self.language]

        if self.modification_date is not None and not isinstance(self.modification_date, XSDDate):
            self.modification_date = XSDDate(self.modification_date)

        self._normalize_inlined_as_list(slot_name="other_identifier", slot_type=Identifier, key_name="notation", keyed=False)

        if not isinstance(self.provenance, list):
            self.provenance = [self.provenance] if self.provenance is not None else []
        self.provenance = [v if isinstance(v, ProvenanceStatement) else ProvenanceStatement(**as_dict(v)) for v in self.provenance]

        if self.publisher is not None and not isinstance(self.publisher, Agent):
            self.publisher = Agent(**as_dict(self.publisher))

        if not isinstance(self.qualified_attribution, list):
            self.qualified_attribution = [self.qualified_attribution] if self.qualified_attribution is not None else []
        self.qualified_attribution = [v if isinstance(v, Attribution) else Attribution(**as_dict(v)) for v in self.qualified_attribution]

        if not isinstance(self.qualified_relation, list):
            self.qualified_relation = [self.qualified_relation] if self.qualified_relation is not None else []
        self.qualified_relation = [v if isinstance(v, Relationship) else Relationship(**as_dict(v)) for v in self.qualified_relation]

        self._normalize_inlined_as_list(slot_name="related_resource", slot_type=Resource, key_name="id", keyed=True)

        if self.release_date is not None and not isinstance(self.release_date, XSDDate):
            self.release_date = XSDDate(self.release_date)

        if not isinstance(self.sample, list):
            self.sample = [self.sample] if self.sample is not None else []
        self.sample = [v if isinstance(v, Distribution) else Distribution(**as_dict(v)) for v in self.sample]

        self._normalize_inlined_as_list(slot_name="source", slot_type=Dataset, key_name="id", keyed=True)

        if self.spatial_resolution is not None and not isinstance(self.spatial_resolution, Decimal):
            self.spatial_resolution = Decimal(self.spatial_resolution)

        if not isinstance(self.temporal_coverage, list):
            self.temporal_coverage = [self.temporal_coverage] if self.temporal_coverage is not None else []
        self.temporal_coverage = [v if isinstance(v, PeriodOfTime) else PeriodOfTime(**as_dict(v)) for v in self.temporal_coverage]

        if self.temporal_resolution is not None and not isinstance(self.temporal_resolution, Duration):
            self.temporal_resolution = Duration(self.temporal_resolution)

        self._normalize_inlined_as_list(slot_name="theme", slot_type=Concept, key_name="preferred_label", keyed=False)

        self._normalize_inlined_as_list(slot_name="type", slot_type=Concept, key_name="preferred_label", keyed=False)

        if self.version is not None and not isinstance(self.version, str):
            self.version = str(self.version)

        if not isinstance(self.version_notes, list):
            self.version_notes = [self.version_notes] if self.version_notes is not None else []
        self.version_notes = [v if isinstance(v, str) else str(v) for v in self.version_notes]

        self._normalize_inlined_as_list(slot_name="is_about_entity", slot_type=EvaluatedEntity, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="is_about_activity", slot_type=EvaluatedActivity, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ProcessMonitoringDataset(Dataset):
    """
    A dcat:Dataset recorded during a manufacturing step: generated by a ProcessMonitoring, about the
    ManufacturingProcess it observed.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCAT["Dataset"]
    class_class_curie: ClassVar[str] = "dcat:Dataset"
    class_name: ClassVar[str] = "ProcessMonitoringDataset"
    class_model_uri: ClassVar[URIRef] = DC_MSE.ProcessMonitoringDataset

    id: Union[str, ProcessMonitoringDatasetId] = None
    description: Union[str, list[str]] = None
    title: Union[str, list[str]] = None
    was_generated_by: Optional[Union[dict[Union[str, ProcessMonitoringId], Union[dict, ProcessMonitoring]], list[Union[dict, ProcessMonitoring]]]] = empty_dict()
    is_about_activity: Optional[Union[dict[Union[str, ManufacturingProcessId], Union[dict, "ManufacturingProcess"]], list[Union[dict, "ManufacturingProcess"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ProcessMonitoringDatasetId):
            self.id = ProcessMonitoringDatasetId(self.id)

        self._normalize_inlined_as_list(slot_name="was_generated_by", slot_type=ProcessMonitoring, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="is_about_activity", slot_type=ManufacturingProcess, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CharacterizationDataset(Dataset):
    """
    A dcat:Dataset from a test or measurement: generated by a Characterization, about the workpiece or specimen it
    characterised.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCAT["Dataset"]
    class_class_curie: ClassVar[str] = "dcat:Dataset"
    class_name: ClassVar[str] = "CharacterizationDataset"
    class_model_uri: ClassVar[URIRef] = DC_MSE.CharacterizationDataset

    id: Union[str, CharacterizationDatasetId] = None
    description: Union[str, list[str]] = None
    title: Union[str, list[str]] = None
    was_generated_by: Optional[Union[dict[Union[str, CharacterizationId], Union[dict, Characterization]], list[Union[dict, Characterization]]]] = empty_dict()
    is_about_entity: Optional[Union[dict[Union[str, EvaluatedEntityId], Union[dict, "EvaluatedEntity"]], list[Union[dict, "EvaluatedEntity"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CharacterizationDatasetId):
            self.id = CharacterizationDatasetId(self.id)

        self._normalize_inlined_as_list(slot_name="was_generated_by", slot_type=Characterization, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="is_about_entity", slot_type=EvaluatedEntity, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AnalysisDataset(Dataset):
    """
    A Dataset that was generated by an analysis of some previously generated data. For example, a dataset that
    contains the data of an assignment of a chemical structure to a sample based on the spectral data obtained from
    the sample is an AnalyticalDataset.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCAT["Dataset"]
    class_class_curie: ClassVar[str] = "dcat:Dataset"
    class_name: ClassVar[str] = "AnalysisDataset"
    class_model_uri: ClassVar[URIRef] = DC_MSE.AnalysisDataset

    id: Union[str, AnalysisDatasetId] = None
    description: Union[str, list[str]] = None
    title: Union[str, list[str]] = None
    was_generated_by: Optional[Union[dict[Union[str, DataAnalysisId], Union[dict, DataAnalysis]], list[Union[dict, DataAnalysis]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AnalysisDatasetId):
            self.id = AnalysisDatasetId(self.id)

        self._normalize_inlined_as_list(slot_name="was_generated_by", slot_type=DataAnalysis, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DatasetSeries(YAMLRoot):
    """
    See [DCAT-AP specs:DatasetSeries](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#DatasetSeries)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCAT["DatasetSeries"]
    class_class_curie: ClassVar[str] = "dcat:DatasetSeries"
    class_name: ClassVar[str] = "DatasetSeries"
    class_model_uri: ClassVar[URIRef] = DC_MSE.DatasetSeries

    description: Union[str, list[str]] = None
    title: Union[str, list[str]] = None
    applicable_legislation: Optional[Union[dict[Union[str, LegalResourceId], Union[dict, "LegalResource"]], list[Union[dict, "LegalResource"]]]] = empty_dict()
    contact_point: Optional[Union[Union[dict, "Kind"], list[Union[dict, "Kind"]]]] = empty_list()
    frequency: Optional[Union[dict, "Frequency"]] = None
    geographical_coverage: Optional[Union[Union[dict, "Location"], list[Union[dict, "Location"]]]] = empty_list()
    modification_date: Optional[Union[str, XSDDate]] = None
    publisher: Optional[Union[dict, Agent]] = None
    release_date: Optional[Union[str, XSDDate]] = None
    temporal_coverage: Optional[Union[Union[dict, "PeriodOfTime"], list[Union[dict, "PeriodOfTime"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.description):
            self.MissingRequiredField("description")
        if not isinstance(self.description, list):
            self.description = [self.description] if self.description is not None else []
        self.description = [v if isinstance(v, str) else str(v) for v in self.description]

        if self._is_empty(self.title):
            self.MissingRequiredField("title")
        if not isinstance(self.title, list):
            self.title = [self.title] if self.title is not None else []
        self.title = [v if isinstance(v, str) else str(v) for v in self.title]

        self._normalize_inlined_as_list(slot_name="applicable_legislation", slot_type=LegalResource, key_name="id", keyed=True)

        if not isinstance(self.contact_point, list):
            self.contact_point = [self.contact_point] if self.contact_point is not None else []
        self.contact_point = [v if isinstance(v, Kind) else Kind(**as_dict(v)) for v in self.contact_point]

        if self.frequency is not None and not isinstance(self.frequency, Frequency):
            self.frequency = Frequency(**as_dict(self.frequency))

        if not isinstance(self.geographical_coverage, list):
            self.geographical_coverage = [self.geographical_coverage] if self.geographical_coverage is not None else []
        self.geographical_coverage = [v if isinstance(v, Location) else Location(**as_dict(v)) for v in self.geographical_coverage]

        if self.modification_date is not None and not isinstance(self.modification_date, XSDDate):
            self.modification_date = XSDDate(self.modification_date)

        if self.publisher is not None and not isinstance(self.publisher, Agent):
            self.publisher = Agent(**as_dict(self.publisher))

        if self.release_date is not None and not isinstance(self.release_date, XSDDate):
            self.release_date = XSDDate(self.release_date)

        if not isinstance(self.temporal_coverage, list):
            self.temporal_coverage = [self.temporal_coverage] if self.temporal_coverage is not None else []
        self.temporal_coverage = [v if isinstance(v, PeriodOfTime) else PeriodOfTime(**as_dict(v)) for v in self.temporal_coverage]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DefinedTerm(YAMLRoot):
    """
    A word, name, acronym or phrase that is defined in a controlled vocabulary (CV) and that is used to provide an
    additional rdf:type or dcterms:type of a class within this schema.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = SCHEMA["DefinedTerm"]
    class_class_curie: ClassVar[str] = "schema:DefinedTerm"
    class_name: ClassVar[str] = "DefinedTerm"
    class_model_uri: ClassVar[URIRef] = DC_MSE.DefinedTerm

    id: Union[str, DefinedTermId] = None
    title: Optional[str] = None
    from_CV: Optional[Union[str, URIorCURIE]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DefinedTermId):
            self.id = DefinedTermId(self.id)

        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.from_CV is not None and not isinstance(self.from_CV, URIorCURIE):
            self.from_CV = URIorCURIE(self.from_CV)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Device(AgenticEntity):
    """
    A material instrument that is designed to perform a function primarily by means of its mechanical or electrical
    nature.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Agent"]
    class_class_curie: ClassVar[str] = "prov:Agent"
    class_name: ClassVar[str] = "Device"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Device

    id: Union[str, DeviceId] = None
    has_part: Optional[Union[dict[Union[str, DeviceId], Union[dict, "Device"]], list[Union[dict, "Device"]]]] = empty_dict()
    other_identifier: Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DeviceId):
            self.id = DeviceId(self.id)

        self._normalize_inlined_as_list(slot_name="has_part", slot_type=Device, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="other_identifier", slot_type=Identifier, key_name="notation", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Machine(Device):
    """
    An entry in the machine pool: a machine, instrument or sensor that is described once and referenced by IRI. Holds
    only facts that stay true across runs; run-specific settings go into a DeviceConfiguration.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Agent"]
    class_class_curie: ClassVar[str] = "prov:Agent"
    class_name: ClassVar[str] = "Machine"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Machine

    id: Union[str, MachineId] = None
    has_part: Optional[Union[Union[str, DeviceId], list[Union[str, DeviceId]]]] = empty_list()
    has_quantitative_attribute: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    manufacturer: Optional[str] = None
    model_name: Optional[str] = None
    serial_number: Optional[str] = None
    located_in: Optional[Union[dict, "Surrounding"]] = None
    capable_of: Optional[Union[dict[Union[str, DefinedTermId], Union[dict, DefinedTerm]], list[Union[dict, DefinedTerm]]]] = empty_dict()
    standard_configuration: Optional[Union[str, DeviceConfigurationId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MachineId):
            self.id = MachineId(self.id)

        if not isinstance(self.has_part, list):
            self.has_part = [self.has_part] if self.has_part is not None else []
        self.has_part = [v if isinstance(v, DeviceId) else DeviceId(v) for v in self.has_part]

        self._normalize_inlined_as_list(slot_name="has_quantitative_attribute", slot_type=Quantity, key_name="value", keyed=False)

        if self.manufacturer is not None and not isinstance(self.manufacturer, str):
            self.manufacturer = str(self.manufacturer)

        if self.model_name is not None and not isinstance(self.model_name, str):
            self.model_name = str(self.model_name)

        if self.serial_number is not None and not isinstance(self.serial_number, str):
            self.serial_number = str(self.serial_number)

        if self.located_in is not None and not isinstance(self.located_in, Surrounding):
            self.located_in = Surrounding(**as_dict(self.located_in))

        self._normalize_inlined_as_list(slot_name="capable_of", slot_type=DefinedTerm, key_name="id", keyed=True)

        if self.standard_configuration is not None and not isinstance(self.standard_configuration, DeviceConfigurationId):
            self.standard_configuration = DeviceConfigurationId(self.standard_configuration)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Tool(Device):
    """
    An entry in the tool list. Can be mounted on a machine (part_of).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Agent"]
    class_class_curie: ClassVar[str] = "prov:Agent"
    class_name: ClassVar[str] = "Tool"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Tool

    id: Union[str, ToolId] = None
    is_consumable: Optional[Union[bool, Bool]] = None
    part_of: Optional[Union[Union[str, DeviceId], list[Union[str, DeviceId]]]] = empty_list()
    has_quantitative_attribute: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    manufacturer: Optional[str] = None
    model_name: Optional[str] = None
    serial_number: Optional[str] = None
    located_in: Optional[Union[dict, "Surrounding"]] = None
    capable_of: Optional[Union[dict[Union[str, DefinedTermId], Union[dict, DefinedTerm]], list[Union[dict, DefinedTerm]]]] = empty_dict()
    standard_configuration: Optional[Union[str, DeviceConfigurationId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ToolId):
            self.id = ToolId(self.id)

        if self.is_consumable is not None and not isinstance(self.is_consumable, Bool):
            self.is_consumable = Bool(self.is_consumable)

        if not isinstance(self.part_of, list):
            self.part_of = [self.part_of] if self.part_of is not None else []
        self.part_of = [v if isinstance(v, DeviceId) else DeviceId(v) for v in self.part_of]

        self._normalize_inlined_as_list(slot_name="has_quantitative_attribute", slot_type=Quantity, key_name="value", keyed=False)

        if self.manufacturer is not None and not isinstance(self.manufacturer, str):
            self.manufacturer = str(self.manufacturer)

        if self.model_name is not None and not isinstance(self.model_name, str):
            self.model_name = str(self.model_name)

        if self.serial_number is not None and not isinstance(self.serial_number, str):
            self.serial_number = str(self.serial_number)

        if self.located_in is not None and not isinstance(self.located_in, Surrounding):
            self.located_in = Surrounding(**as_dict(self.located_in))

        self._normalize_inlined_as_list(slot_name="capable_of", slot_type=DefinedTerm, key_name="id", keyed=True)

        if self.standard_configuration is not None and not isinstance(self.standard_configuration, DeviceConfigurationId):
            self.standard_configuration = DeviceConfigurationId(self.standard_configuration)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Distribution(YAMLRoot):
    """
    See [DCAT-AP specs:Distribution](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Distribution)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCAT["Distribution"]
    class_class_curie: ClassVar[str] = "dcat:Distribution"
    class_name: ClassVar[str] = "Distribution"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Distribution

    access_URL: Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]] = empty_dict()
    access_service: Optional[Union[Union[dict, DataService], list[Union[dict, DataService]]]] = empty_list()
    applicable_legislation: Optional[Union[dict[Union[str, LegalResourceId], Union[dict, "LegalResource"]], list[Union[dict, "LegalResource"]]]] = empty_dict()
    availability: Optional[Union[dict, "Concept"]] = None
    byte_size: Optional[Union[int, NonNegativeInteger]] = None
    checksum: Optional[Union[dict, Checksum]] = None
    compression_format: Optional[Union[dict, "MediaType"]] = None
    description: Optional[Union[str, list[str]]] = empty_list()
    documentation: Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]] = empty_dict()
    download_URL: Optional[Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]]] = empty_dict()
    format: Optional[Union[dict, "MediaTypeOrExtent"]] = None
    has_policy: Optional[Union[dict, "Policy"]] = None
    language: Optional[Union[Union[dict, "LinguisticSystem"], list[Union[dict, "LinguisticSystem"]]]] = empty_list()
    licence: Optional[Union[dict, "LicenseDocument"]] = None
    linked_schemas: Optional[Union[Union[dict, "Standard"], list[Union[dict, "Standard"]]]] = empty_list()
    media_type: Optional[Union[dict, "MediaType"]] = None
    modification_date: Optional[Union[str, XSDDate]] = None
    packaging_format: Optional[Union[dict, "MediaType"]] = None
    release_date: Optional[Union[str, XSDDate]] = None
    rights: Optional[Union[dict, "RightsStatement"]] = None
    spatial_resolution: Optional[Decimal] = None
    status: Optional[Union[dict, "Concept"]] = None
    temporal_resolution: Optional[Union[str, Duration]] = None
    title: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.access_URL):
            self.MissingRequiredField("access_URL")
        self._normalize_inlined_as_list(slot_name="access_URL", slot_type=Resource, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="access_service", slot_type=DataService, key_name="title", keyed=False)

        self._normalize_inlined_as_list(slot_name="applicable_legislation", slot_type=LegalResource, key_name="id", keyed=True)

        if self.availability is not None and not isinstance(self.availability, Concept):
            self.availability = Concept(**as_dict(self.availability))

        if self.byte_size is not None and not isinstance(self.byte_size, NonNegativeInteger):
            self.byte_size = NonNegativeInteger(self.byte_size)

        if self.checksum is not None and not isinstance(self.checksum, Checksum):
            self.checksum = Checksum(**as_dict(self.checksum))

        if self.compression_format is not None and not isinstance(self.compression_format, MediaType):
            self.compression_format = MediaType(**as_dict(self.compression_format))

        if not isinstance(self.description, list):
            self.description = [self.description] if self.description is not None else []
        self.description = [v if isinstance(v, str) else str(v) for v in self.description]

        self._normalize_inlined_as_list(slot_name="documentation", slot_type=Document, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="download_URL", slot_type=Resource, key_name="id", keyed=True)

        if self.format is not None and not isinstance(self.format, MediaTypeOrExtent):
            self.format = MediaTypeOrExtent(**as_dict(self.format))

        if self.has_policy is not None and not isinstance(self.has_policy, Policy):
            self.has_policy = Policy(**as_dict(self.has_policy))

        if not isinstance(self.language, list):
            self.language = [self.language] if self.language is not None else []
        self.language = [v if isinstance(v, LinguisticSystem) else LinguisticSystem(**as_dict(v)) for v in self.language]

        if self.licence is not None and not isinstance(self.licence, LicenseDocument):
            self.licence = LicenseDocument(**as_dict(self.licence))

        if not isinstance(self.linked_schemas, list):
            self.linked_schemas = [self.linked_schemas] if self.linked_schemas is not None else []
        self.linked_schemas = [v if isinstance(v, Standard) else Standard(**as_dict(v)) for v in self.linked_schemas]

        if self.media_type is not None and not isinstance(self.media_type, MediaType):
            self.media_type = MediaType(**as_dict(self.media_type))

        if self.modification_date is not None and not isinstance(self.modification_date, XSDDate):
            self.modification_date = XSDDate(self.modification_date)

        if self.packaging_format is not None and not isinstance(self.packaging_format, MediaType):
            self.packaging_format = MediaType(**as_dict(self.packaging_format))

        if self.release_date is not None and not isinstance(self.release_date, XSDDate):
            self.release_date = XSDDate(self.release_date)

        if self.rights is not None and not isinstance(self.rights, RightsStatement):
            self.rights = RightsStatement(**as_dict(self.rights))

        if self.spatial_resolution is not None and not isinstance(self.spatial_resolution, Decimal):
            self.spatial_resolution = Decimal(self.spatial_resolution)

        if self.status is not None and not isinstance(self.status, Concept):
            self.status = Concept(**as_dict(self.status))

        if self.temporal_resolution is not None and not isinstance(self.temporal_resolution, Duration):
            self.temporal_resolution = Duration(self.temporal_resolution)

        if not isinstance(self.title, list):
            self.title = [self.title] if self.title is not None else []
        self.title = [v if isinstance(v, str) else str(v) for v in self.title]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Entity(YAMLRoot):
    """
    A physical, digital, conceptual, or other kind of thing with some fixed aspects; entities may be real or imaginary.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Entity"]
    class_class_curie: ClassVar[str] = "prov:Entity"
    class_name: ClassVar[str] = "Entity"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Entity

    id: Union[str, EntityId] = None
    title: Optional[Union[str, list[str]]] = empty_list()
    description: Optional[str] = None
    other_identifier: Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]] = empty_list()
    has_qualitative_attribute: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    has_quantitative_attribute: Optional[Union[Union[dict, "QuantitativeAttribute"], list[Union[dict, "QuantitativeAttribute"]]]] = empty_list()
    has_part: Optional[Union[dict[Union[str, EntityId], Union[dict, "Entity"]], list[Union[dict, "Entity"]]]] = empty_dict()
    part_of: Optional[Union[dict[Union[str, EntityId], Union[dict, "Entity"]], list[Union[dict, "Entity"]]]] = empty_dict()
    type: Optional[Union[dict, DefinedTerm]] = None
    rdf_type: Optional[Union[dict, DefinedTerm]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, EntityId):
            self.id = EntityId(self.id)

        if not isinstance(self.title, list):
            self.title = [self.title] if self.title is not None else []
        self.title = [v if isinstance(v, str) else str(v) for v in self.title]

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        self._normalize_inlined_as_list(slot_name="other_identifier", slot_type=Identifier, key_name="notation", keyed=False)

        self._normalize_inlined_as_list(slot_name="has_qualitative_attribute", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="has_quantitative_attribute", slot_type=QuantitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="has_part", slot_type=Entity, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="part_of", slot_type=Entity, key_name="id", keyed=True)

        if self.type is not None and not isinstance(self.type, DefinedTerm):
            self.type = DefinedTerm(**as_dict(self.type))

        if self.rdf_type is not None and not isinstance(self.rdf_type, DefinedTerm):
            self.rdf_type = DefinedTerm(**as_dict(self.rdf_type))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Material(Entity):
    """
    A material input, described at lot level (wire lot, substrate plate, powder lot). The kind (wire, plate, powder)
    goes into type; certificate values into the attributes.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Entity"]
    class_class_curie: ClassVar[str] = "prov:Entity"
    class_name: ClassVar[str] = "Material"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Material

    id: Union[str, MaterialId] = None
    material_designation: Optional[str] = None
    lot_number: Optional[str] = None
    supplier: Optional[str] = None
    certificate: Optional[Union[dict, "Document"]] = None
    has_quantitative_attribute: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MaterialId):
            self.id = MaterialId(self.id)

        if self.material_designation is not None and not isinstance(self.material_designation, str):
            self.material_designation = str(self.material_designation)

        if self.lot_number is not None and not isinstance(self.lot_number, str):
            self.lot_number = str(self.lot_number)

        if self.supplier is not None and not isinstance(self.supplier, str):
            self.supplier = str(self.supplier)

        if self.certificate is not None and not isinstance(self.certificate, Document):
            self.certificate = Document(**as_dict(self.certificate))

        self._normalize_inlined_as_list(slot_name="has_quantitative_attribute", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class EvaluatedActivity(Activity):
    """
    An activity or process that is being evaluated in a DataGeneratingActivity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Activity"]
    class_class_curie: ClassVar[str] = "prov:Activity"
    class_name: ClassVar[str] = "EvaluatedActivity"
    class_model_uri: ClassVar[URIRef] = DC_MSE.EvaluatedActivity

    id: Union[str, EvaluatedActivityId] = None
    other_identifier: Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, EvaluatedActivityId):
            self.id = EvaluatedActivityId(self.id)

        self._normalize_inlined_as_list(slot_name="other_identifier", slot_type=Identifier, key_name="notation", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ManufacturingProcess(EvaluatedActivity):
    """
    Any production or preparation step (deposition, machining, heat treatment, specimen cutting). The kind goes into
    rdf_type/type; the settings into the realized Procedure.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Activity"]
    class_class_curie: ClassVar[str] = "prov:Activity"
    class_name: ClassVar[str] = "ManufacturingProcess"
    class_model_uri: ClassVar[URIRef] = DC_MSE.ManufacturingProcess

    id: Union[str, ManufacturingProcessId] = None
    record_type: Optional[str] = None
    used_material: Optional[Union[Union[str, MaterialId], list[Union[str, MaterialId]]]] = empty_list()
    used_workpiece: Optional[Union[Union[str, EvaluatedEntityId], list[Union[str, EvaluatedEntityId]]]] = empty_list()
    generated_item: Optional[Union[Union[str, EvaluatedEntityId], list[Union[str, EvaluatedEntityId]]]] = empty_list()
    realized_plan: Optional[Union[dict, "Procedure"]] = None
    has_quantitative_attribute: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    started_at_time: Optional[Union[str, XSDDateTime]] = None
    ended_at_time: Optional[Union[str, XSDDateTime]] = None
    precedes: Optional[Union[Union[str, ActivityId], list[Union[str, ActivityId]]]] = empty_list()
    used_machine: Optional[Union[Union[str, MachineId], list[Union[str, MachineId]]]] = empty_list()
    used_tool: Optional[Union[Union[str, ToolId], list[Union[str, ToolId]]]] = empty_list()
    uses_configuration: Optional[Union[dict[Union[str, DeviceConfigurationId], Union[dict, "DeviceConfiguration"]], list[Union[dict, "DeviceConfiguration"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ManufacturingProcessId):
            self.id = ManufacturingProcessId(self.id)

        self.record_type = str(self.class_name)

        if not isinstance(self.used_material, list):
            self.used_material = [self.used_material] if self.used_material is not None else []
        self.used_material = [v if isinstance(v, MaterialId) else MaterialId(v) for v in self.used_material]

        if not isinstance(self.used_workpiece, list):
            self.used_workpiece = [self.used_workpiece] if self.used_workpiece is not None else []
        self.used_workpiece = [v if isinstance(v, EvaluatedEntityId) else EvaluatedEntityId(v) for v in self.used_workpiece]

        if not isinstance(self.generated_item, list):
            self.generated_item = [self.generated_item] if self.generated_item is not None else []
        self.generated_item = [v if isinstance(v, EvaluatedEntityId) else EvaluatedEntityId(v) for v in self.generated_item]

        if self.realized_plan is not None and not isinstance(self.realized_plan, Procedure):
            self.realized_plan = Procedure(**as_dict(self.realized_plan))

        self._normalize_inlined_as_list(slot_name="has_quantitative_attribute", slot_type=Quantity, key_name="value", keyed=False)

        if self.started_at_time is not None and not isinstance(self.started_at_time, XSDDateTime):
            self.started_at_time = XSDDateTime(self.started_at_time)

        if self.ended_at_time is not None and not isinstance(self.ended_at_time, XSDDateTime):
            self.ended_at_time = XSDDateTime(self.ended_at_time)

        if not isinstance(self.precedes, list):
            self.precedes = [self.precedes] if self.precedes is not None else []
        self.precedes = [v if isinstance(v, ActivityId) else ActivityId(v) for v in self.precedes]

        if not isinstance(self.used_machine, list):
            self.used_machine = [self.used_machine] if self.used_machine is not None else []
        self.used_machine = [v if isinstance(v, MachineId) else MachineId(v) for v in self.used_machine]

        if not isinstance(self.used_tool, list):
            self.used_tool = [self.used_tool] if self.used_tool is not None else []
        self.used_tool = [v if isinstance(v, ToolId) else ToolId(v) for v in self.used_tool]

        self._normalize_inlined_as_list(slot_name="uses_configuration", slot_type=DeviceConfiguration, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


    def __new__(cls, *args, **kwargs):

        type_designator = "record_type"
        if not type_designator in kwargs:
            return super().__new__(cls,*args,**kwargs)
        else:
            type_designator_value = kwargs[type_designator]
            target_cls = cls._class_for("class_name", type_designator_value)


            if target_cls is None:
                raise ValueError(f"Wrong type designator value: class {cls.__name__} "
                                 f"has no subclass with ['class_name']='{kwargs[type_designator]}'")
            return super().__new__(target_cls,*args,**kwargs)



@dataclass(repr=False)
class WAAMDeposition(ManufacturingProcess):
    """
    A ManufacturingProcess whose plan is a WAAMProcedure (one build, one or more walls).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Activity"]
    class_class_curie: ClassVar[str] = "prov:Activity"
    class_name: ClassVar[str] = "WAAMDeposition"
    class_model_uri: ClassVar[URIRef] = DC_MSE.WAAMDeposition

    id: Union[str, WAAMDepositionId] = None
    realized_plan: Optional[Union[dict, "WAAMProcedure"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, WAAMDepositionId):
            self.id = WAAMDepositionId(self.id)

        if self.realized_plan is not None and not isinstance(self.realized_plan, WAAMProcedure):
            self.realized_plan = WAAMProcedure(**as_dict(self.realized_plan))

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class EvaluatedEntity(Entity):
    """
    An Entity that is being evaluated in a DataGeneratingActivity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Entity"]
    class_class_curie: ClassVar[str] = "prov:Entity"
    class_name: ClassVar[str] = "EvaluatedEntity"
    class_model_uri: ClassVar[URIRef] = DC_MSE.EvaluatedEntity

    id: Union[str, EvaluatedEntityId] = None
    was_generated_by: Optional[Union[dict[Union[str, ActivityId], Union[dict, Activity]], list[Union[dict, Activity]]]] = empty_dict()
    title: Optional[Union[str, list[str]]] = empty_list()
    description: Optional[str] = None
    other_identifier: Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, EvaluatedEntityId):
            self.id = EvaluatedEntityId(self.id)

        self._normalize_inlined_as_list(slot_name="was_generated_by", slot_type=Activity, key_name="id", keyed=True)

        if not isinstance(self.title, list):
            self.title = [self.title] if self.title is not None else []
        self.title = [v if isinstance(v, str) else str(v) for v in self.title]

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        self._normalize_inlined_as_list(slot_name="other_identifier", slot_type=Identifier, key_name="notation", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Workpiece(EvaluatedEntity):
    """
    A physical part: a wall or block produced by a manufacturing step, a purchased blank, or a new state of an
    existing part after a step such as heat treatment.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Entity"]
    class_class_curie: ClassVar[str] = "prov:Entity"
    class_name: ClassVar[str] = "Workpiece"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Workpiece

    id: Union[str, WorkpieceId] = None
    derived_from: Optional[Union[str, EvaluatedEntityId]] = None
    made_of: Optional[Union[Union[str, MaterialId], list[Union[str, MaterialId]]]] = empty_list()
    was_generated_by: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, WorkpieceId):
            self.id = WorkpieceId(self.id)

        if self.derived_from is not None and not isinstance(self.derived_from, EvaluatedEntityId):
            self.derived_from = EvaluatedEntityId(self.derived_from)

        if not isinstance(self.made_of, list):
            self.made_of = [self.made_of] if self.made_of is not None else []
        self.made_of = [v if isinstance(v, MaterialId) else MaterialId(v) for v in self.made_of]

        if not isinstance(self.was_generated_by, list):
            self.was_generated_by = [self.was_generated_by] if self.was_generated_by is not None else []
        self.was_generated_by = [v if isinstance(v, str) else str(v) for v in self.was_generated_by]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Specimen(EvaluatedEntity):
    """
    A specimen or section taken from a workpiece, with where and how it was taken.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Entity"]
    class_class_curie: ClassVar[str] = "prov:Entity"
    class_name: ClassVar[str] = "Specimen"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Specimen

    id: Union[str, SpecimenId] = None
    derived_from: Optional[Union[str, EvaluatedEntityId]] = None
    extraction_location: Optional[Union[dict, LocationInPart]] = None
    specimen_orientation: Optional[Union[str, "SpecimenOrientationEnum"]] = None
    surface_condition: Optional[Union[str, "SurfaceConditionEnum"]] = None
    specimen_geometry: Optional[str] = None
    was_generated_by: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SpecimenId):
            self.id = SpecimenId(self.id)

        if self.derived_from is not None and not isinstance(self.derived_from, EvaluatedEntityId):
            self.derived_from = EvaluatedEntityId(self.derived_from)

        if self.extraction_location is not None and not isinstance(self.extraction_location, LocationInPart):
            self.extraction_location = LocationInPart(**as_dict(self.extraction_location))

        if self.specimen_orientation is not None and not isinstance(self.specimen_orientation, SpecimenOrientationEnum):
            self.specimen_orientation = SpecimenOrientationEnum(self.specimen_orientation)

        if self.surface_condition is not None and not isinstance(self.surface_condition, SurfaceConditionEnum):
            self.surface_condition = SurfaceConditionEnum(self.surface_condition)

        if self.specimen_geometry is not None and not isinstance(self.specimen_geometry, str):
            self.specimen_geometry = str(self.specimen_geometry)

        if not isinstance(self.was_generated_by, list):
            self.was_generated_by = [self.was_generated_by] if self.was_generated_by is not None else []
        self.was_generated_by = [v if isinstance(v, str) else str(v) for v in self.was_generated_by]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AnalysisSourceData(EvaluatedEntity):
    """
    Information that was evaluated within a DataAnalysis.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Entity"]
    class_class_curie: ClassVar[str] = "prov:Entity"
    class_name: ClassVar[str] = "AnalysisSourceData"
    class_model_uri: ClassVar[URIRef] = DC_MSE.AnalysisSourceData

    id: Union[str, AnalysisSourceDataId] = None
    was_generated_by: Optional[Union[dict[Union[str, DataGeneratingActivityId], Union[dict, DataGeneratingActivity]], list[Union[dict, DataGeneratingActivity]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AnalysisSourceDataId):
            self.id = AnalysisSourceDataId(self.id)

        self._normalize_inlined_as_list(slot_name="was_generated_by", slot_type=DataGeneratingActivity, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


class Kind(YAMLRoot):
    """
    See [DCAT-AP specs:Kind](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Kind)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VCARD["Kind"]
    class_class_curie: ClassVar[str] = "vcard:Kind"
    class_name: ClassVar[str] = "Kind"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Kind


@dataclass(repr=False)
class Location(YAMLRoot):
    """
    See [DCAT-AP specs:Location](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Location)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCTERMS["Location"]
    class_class_curie: ClassVar[str] = "dcterms:Location"
    class_name: ClassVar[str] = "Location"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Location

    bbox: Optional[str] = None
    centroid: Optional[str] = None
    geometry: Optional[Union[dict, "Geometry"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.bbox is not None and not isinstance(self.bbox, str):
            self.bbox = str(self.bbox)

        if self.centroid is not None and not isinstance(self.centroid, str):
            self.centroid = str(self.centroid)

        if self.geometry is not None and not isinstance(self.geometry, Geometry):
            self.geometry = Geometry(**as_dict(self.geometry))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Plan(YAMLRoot):
    """
    A piece of information that specifies how an activity has to be carried out by its agents including what kind of
    steps have to be taken and what kind of parameters have to be met/set.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "Plan"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Plan

    title: Optional[str] = None
    description: Optional[str] = None
    type: Optional[Union[dict, DefinedTerm]] = None
    rdf_type: Optional[Union[dict, DefinedTerm]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.type is not None and not isinstance(self.type, DefinedTerm):
            self.type = DefinedTerm(**as_dict(self.type))

        if self.rdf_type is not None and not isinstance(self.rdf_type, DefinedTerm):
            self.rdf_type = DefinedTerm(**as_dict(self.rdf_type))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Procedure(Plan):
    """
    A standard operating procedure or standard parameter set (template, in the registry), or the procedure as run
    (inlined in the run, based_on a template, holding only the deltas).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "Procedure"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Procedure

    id: Union[str, ProcedureId] = None
    based_on: Optional[Union[str, ProcedureId]] = None
    previous_version: Optional[Union[str, ProcedureId]] = None
    record_type: Optional[str] = None
    template_version: Optional[str] = None
    template_status: Optional[Union[str, "TemplateStatusEnum"]] = None
    document_reference: Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]] = empty_dict()
    has_quantitative_attribute: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    has_qualitative_attribute: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ProcedureId):
            self.id = ProcedureId(self.id)

        if self.based_on is not None and not isinstance(self.based_on, ProcedureId):
            self.based_on = ProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, ProcedureId):
            self.previous_version = ProcedureId(self.previous_version)

        self.record_type = str(self.class_name)

        if self.template_version is not None and not isinstance(self.template_version, str):
            self.template_version = str(self.template_version)

        if self.template_status is not None and not isinstance(self.template_status, TemplateStatusEnum):
            self.template_status = TemplateStatusEnum(self.template_status)

        self._normalize_inlined_as_list(slot_name="document_reference", slot_type=Document, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="has_quantitative_attribute", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="has_qualitative_attribute", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


    def __new__(cls, *args, **kwargs):

        type_designator = "record_type"
        if not type_designator in kwargs:
            return super().__new__(cls,*args,**kwargs)
        else:
            type_designator_value = kwargs[type_designator]
            target_cls = cls._class_for("class_name", type_designator_value)


            if target_cls is None:
                raise ValueError(f"Wrong type designator value: class {cls.__name__} "
                                 f"has no subclass with ['class_name']='{kwargs[type_designator]}'")
            return super().__new__(target_cls,*args,**kwargs)



@dataclass(repr=False)
class WAAMProcedure(Procedure):
    """
    A Procedure with the named WAAM settings. As a template it holds the full parameter set; as a run node it holds
    only the settings that differ from its template.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "WAAMProcedure"
    class_model_uri: ClassVar[URIRef] = DC_MSE.WAAMProcedure

    id: Union[str, WAAMProcedureId] = None
    based_on: Optional[Union[str, WAAMProcedureId]] = None
    arc_process_variant: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    wire_feed_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    travel_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    contact_tip_to_work_distance: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    shielding_gas: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    shielding_gas_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    interpass_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    interlayer_dwell_logic: Optional[Union[str, "DwellLogicEnum"]] = None
    interlayer_dwell_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    deposition_strategy: Optional[Union[str, "DepositionStrategyEnum"]] = None
    programmed_layer_height: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    number_of_layers: Optional[int] = None
    toolpath_program: Optional[Union[dict, "Document"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, WAAMProcedureId):
            self.id = WAAMProcedureId(self.id)

        if self.based_on is not None and not isinstance(self.based_on, WAAMProcedureId):
            self.based_on = WAAMProcedureId(self.based_on)

        self._normalize_inlined_as_list(slot_name="arc_process_variant", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="wire_feed_speed", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="travel_speed", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="contact_tip_to_work_distance", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="shielding_gas", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="shielding_gas_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="interpass_temperature", slot_type=Quantity, key_name="value", keyed=False)

        if self.interlayer_dwell_logic is not None and not isinstance(self.interlayer_dwell_logic, DwellLogicEnum):
            self.interlayer_dwell_logic = DwellLogicEnum(self.interlayer_dwell_logic)

        self._normalize_inlined_as_list(slot_name="interlayer_dwell_time", slot_type=Quantity, key_name="value", keyed=False)

        if self.deposition_strategy is not None and not isinstance(self.deposition_strategy, DepositionStrategyEnum):
            self.deposition_strategy = DepositionStrategyEnum(self.deposition_strategy)

        self._normalize_inlined_as_list(slot_name="programmed_layer_height", slot_type=Quantity, key_name="value", keyed=False)

        if self.number_of_layers is not None and not isinstance(self.number_of_layers, int):
            self.number_of_layers = int(self.number_of_layers)

        if self.toolpath_program is not None and not isinstance(self.toolpath_program, Document):
            self.toolpath_program = Document(**as_dict(self.toolpath_program))

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class TensileTestProcedure(Procedure):
    """
    A Procedure with the named tensile-test settings (standard, rate and its kind, temperature).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "TensileTestProcedure"
    class_model_uri: ClassVar[URIRef] = DC_MSE.TensileTestProcedure

    id: Union[str, TensileTestProcedureId] = None
    based_on: Optional[Union[str, TensileTestProcedureId]] = None
    test_standard: Optional[Union[Union[dict, "Standard"], list[Union[dict, "Standard"]]]] = empty_list()
    test_rate_control: Optional[Union[str, "TestRateControlEnum"]] = None
    test_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    test_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TensileTestProcedureId):
            self.id = TensileTestProcedureId(self.id)

        if self.based_on is not None and not isinstance(self.based_on, TensileTestProcedureId):
            self.based_on = TensileTestProcedureId(self.based_on)

        if not isinstance(self.test_standard, list):
            self.test_standard = [self.test_standard] if self.test_standard is not None else []
        self.test_standard = [v if isinstance(v, Standard) else Standard(**as_dict(v)) for v in self.test_standard]

        if self.test_rate_control is not None and not isinstance(self.test_rate_control, TestRateControlEnum):
            self.test_rate_control = TestRateControlEnum(self.test_rate_control)

        self._normalize_inlined_as_list(slot_name="test_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="test_temperature", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class DeviceConfiguration(Plan):
    """
    A set of settings for one machine or tool. Standard configurations live in the registry; a run-specific
    configuration is based_on one and states only the changed settings.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "DeviceConfiguration"
    class_model_uri: ClassVar[URIRef] = DC_MSE.DeviceConfiguration

    id: Union[str, DeviceConfigurationId] = None
    configures: Optional[Union[str, DeviceId]] = None
    configuration_file: Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]] = empty_dict()
    sampling_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    based_on: Optional[Union[str, DeviceConfigurationId]] = None
    previous_version: Optional[Union[str, DeviceConfigurationId]] = None
    record_type: Optional[str] = None
    template_version: Optional[str] = None
    template_status: Optional[Union[str, "TemplateStatusEnum"]] = None
    document_reference: Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]] = empty_dict()
    has_quantitative_attribute: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    has_qualitative_attribute: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DeviceConfigurationId):
            self.id = DeviceConfigurationId(self.id)

        if self.configures is not None and not isinstance(self.configures, DeviceId):
            self.configures = DeviceId(self.configures)

        self._normalize_inlined_as_list(slot_name="configuration_file", slot_type=Document, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="sampling_rate", slot_type=Quantity, key_name="value", keyed=False)

        if self.based_on is not None and not isinstance(self.based_on, DeviceConfigurationId):
            self.based_on = DeviceConfigurationId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, DeviceConfigurationId):
            self.previous_version = DeviceConfigurationId(self.previous_version)

        self.record_type = str(self.class_name)

        if self.template_version is not None and not isinstance(self.template_version, str):
            self.template_version = str(self.template_version)

        if self.template_status is not None and not isinstance(self.template_status, TemplateStatusEnum):
            self.template_status = TemplateStatusEnum(self.template_status)

        self._normalize_inlined_as_list(slot_name="document_reference", slot_type=Document, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="has_quantitative_attribute", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="has_qualitative_attribute", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class QualitativeAttribute(YAMLRoot):
    """
    A piece of information that is attributed to an Entity, Activity or AgenticEntity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Entity"]
    class_class_curie: ClassVar[str] = "prov:Entity"
    class_name: ClassVar[str] = "QualitativeAttribute"
    class_model_uri: ClassVar[URIRef] = DC_MSE.QualitativeAttribute

    value: str = None
    title: Optional[str] = None
    description: Optional[str] = None
    type: Optional[Union[dict, DefinedTerm]] = None
    rdf_type: Optional[Union[dict, DefinedTerm]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, str):
            self.value = str(self.value)

        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.type is not None and not isinstance(self.type, DefinedTerm):
            self.type = DefinedTerm(**as_dict(self.type))

        if self.rdf_type is not None and not isinstance(self.rdf_type, DefinedTerm):
            self.rdf_type = DefinedTerm(**as_dict(self.rdf_type))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class QuantitativeAttribute(YAMLRoot):
    """
    A quantifiable piece of information that is attributed to an Entity, Activity or AgenticEntity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = QUDT["Quantity"]
    class_class_curie: ClassVar[str] = "qudt:Quantity"
    class_name: ClassVar[str] = "QuantitativeAttribute"
    class_model_uri: ClassVar[URIRef] = DC_MSE.QuantitativeAttribute

    value: float = None
    has_quantity_type: Union[str, DefinedTermId] = None
    title: Optional[str] = None
    description: Optional[str] = None
    unit: Optional[Union[str, DefinedTermId]] = None
    type: Optional[Union[dict, DefinedTerm]] = None
    rdf_type: Optional[Union[dict, DefinedTerm]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        if self._is_empty(self.has_quantity_type):
            self.MissingRequiredField("has_quantity_type")
        if not isinstance(self.has_quantity_type, DefinedTermId):
            self.has_quantity_type = DefinedTermId(self.has_quantity_type)

        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.unit is not None and not isinstance(self.unit, DefinedTermId):
            self.unit = DefinedTermId(self.unit)

        if self.type is not None and not isinstance(self.type, DefinedTerm):
            self.type = DefinedTerm(**as_dict(self.type))

        if self.rdf_type is not None and not isinstance(self.rdf_type, DefinedTerm):
            self.rdf_type = DefinedTerm(**as_dict(self.rdf_type))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Quantity(QuantitativeAttribute):
    """
    A QuantitativeAttribute with an optional role and optional bounds (tolerance or window). Absent role means
    specified.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = QUDT["Quantity"]
    class_class_curie: ClassVar[str] = "qudt:Quantity"
    class_name: ClassVar[str] = "Quantity"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Quantity

    value: float = None
    has_quantity_type: Union[str, DefinedTermId] = None
    value_role: Optional[Union[str, "ValueRoleEnum"]] = None
    lower_bound: Optional[float] = None
    upper_bound: Optional[float] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.value_role is not None and not isinstance(self.value_role, ValueRoleEnum):
            self.value_role = ValueRoleEnum(self.value_role)

        if self.lower_bound is not None and not isinstance(self.lower_bound, float):
            self.lower_bound = float(self.lower_bound)

        if self.upper_bound is not None and not isinstance(self.upper_bound, float):
            self.upper_bound = float(self.upper_bound)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Relationship(YAMLRoot):
    """
    See [DCAT-AP specs:Relationship](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Relationship)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCAT["Relationship"]
    class_class_curie: ClassVar[str] = "dcat:Relationship"
    class_name: ClassVar[str] = "Relationship"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Relationship

    had_role: Union[Union[dict, "Role"], list[Union[dict, "Role"]]] = None
    relation: Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.had_role):
            self.MissingRequiredField("had_role")
        if not isinstance(self.had_role, list):
            self.had_role = [self.had_role] if self.had_role is not None else []
        self.had_role = [v if isinstance(v, Role) else Role(**as_dict(v)) for v in self.had_role]

        if self._is_empty(self.relation):
            self.MissingRequiredField("relation")
        self._normalize_inlined_as_list(slot_name="relation", slot_type=Resource, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Software(AgenticEntity):
    """
    An instrument composed of a series of instructions that can be interpreted by or directly executed by a computer.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["SoftwareAgent"]
    class_class_curie: ClassVar[str] = "prov:SoftwareAgent"
    class_name: ClassVar[str] = "Software"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Software

    id: Union[str, SoftwareId] = None
    has_part: Optional[Union[dict[Union[str, SoftwareId], Union[dict, "Software"]], list[Union[dict, "Software"]]]] = empty_dict()
    other_identifier: Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SoftwareId):
            self.id = SoftwareId(self.id)

        self._normalize_inlined_as_list(slot_name="has_part", slot_type=Software, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="other_identifier", slot_type=Identifier, key_name="notation", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SupportiveEntity(YAMLRoot):
    """
    The supportive entities are supporting the main entities in the Application Profile. They are included in the
    Application Profile because they form the range of properties.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCATAP_PLUS["SupportiveEntity"]
    class_class_curie: ClassVar[str] = "dcatap_plus:SupportiveEntity"
    class_name: ClassVar[str] = "SupportiveEntity"
    class_model_uri: ClassVar[URIRef] = DC_MSE.SupportiveEntity

    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Attribution(SupportiveEntity):
    """
    See [DCAT-AP specs:Attribution](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Attribution)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Attribution"]
    class_class_curie: ClassVar[str] = "prov:Attribution"
    class_name: ClassVar[str] = "Attribution"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Attribution

    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ChecksumAlgorithm(SupportiveEntity):
    """
    See [DCAT-AP specs:ChecksumAlgorithm](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#ChecksumAlgorithm)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = SPDX["ChecksumAlgorithm"]
    class_class_curie: ClassVar[str] = "spdx:ChecksumAlgorithm"
    class_name: ClassVar[str] = "ChecksumAlgorithm"
    class_model_uri: ClassVar[URIRef] = DC_MSE.ChecksumAlgorithm

    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Concept(SupportiveEntity):
    """
    See [DCAT-AP specs:Concept](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Concept)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = SKOS["Concept"]
    class_class_curie: ClassVar[str] = "skos:Concept"
    class_name: ClassVar[str] = "Concept"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Concept

    preferred_label: Union[str, list[str]] = None
    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.preferred_label):
            self.MissingRequiredField("preferred_label")
        if not isinstance(self.preferred_label, list):
            self.preferred_label = [self.preferred_label] if self.preferred_label is not None else []
        self.preferred_label = [v if isinstance(v, str) else str(v) for v in self.preferred_label]

        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ConceptScheme(SupportiveEntity):
    """
    See [DCAT-AP specs:ConceptScheme](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#ConceptScheme)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = SKOS["ConceptScheme"]
    class_class_curie: ClassVar[str] = "skos:ConceptScheme"
    class_name: ClassVar[str] = "ConceptScheme"
    class_model_uri: ClassVar[URIRef] = DC_MSE.ConceptScheme

    title: Union[str, list[str]] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.title):
            self.MissingRequiredField("title")
        if not isinstance(self.title, list):
            self.title = [self.title] if self.title is not None else []
        self.title = [v if isinstance(v, str) else str(v) for v in self.title]

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Document(SupportiveEntity):
    """
    See [DCAT-AP specs:Document](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Document)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = FOAF["Document"]
    class_class_curie: ClassVar[str] = "foaf:Document"
    class_name: ClassVar[str] = "Document"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Document

    id: Union[str, DocumentId] = None
    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DocumentId):
            self.id = DocumentId(self.id)

        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Frequency(SupportiveEntity):
    """
    See [DCAT-AP specs:Frequency](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Frequency)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCTERMS["Frequency"]
    class_class_curie: ClassVar[str] = "dcterms:Frequency"
    class_name: ClassVar[str] = "Frequency"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Frequency

    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Geometry(SupportiveEntity):
    """
    See [DCAT-AP specs:Geometry](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Geometry)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LOCN["Geometry"]
    class_class_curie: ClassVar[str] = "locn:Geometry"
    class_name: ClassVar[str] = "Geometry"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Geometry

    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Identifier(SupportiveEntity):
    """
    See [DCAT-AP specs:Identifier](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Identifier)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ADMS["Identifier"]
    class_class_curie: ClassVar[str] = "adms:Identifier"
    class_name: ClassVar[str] = "Identifier"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Identifier

    notation: str = None
    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.notation):
            self.MissingRequiredField("notation")
        if not isinstance(self.notation, str):
            self.notation = str(self.notation)

        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LegalResource(SupportiveEntity):
    """
    See [DCAT-AP specs:LegalResource](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#LegalResource)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ELI["LegalResource"]
    class_class_curie: ClassVar[str] = "eli:LegalResource"
    class_name: ClassVar[str] = "LegalResource"
    class_model_uri: ClassVar[URIRef] = DC_MSE.LegalResource

    id: Union[str, LegalResourceId] = None
    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, LegalResourceId):
            self.id = LegalResourceId(self.id)

        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LicenseDocument(SupportiveEntity):
    """
    See [DCAT-AP specs:LicenseDocument](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#LicenseDocument)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCTERMS["LicenseDocument"]
    class_class_curie: ClassVar[str] = "dcterms:LicenseDocument"
    class_name: ClassVar[str] = "LicenseDocument"
    class_model_uri: ClassVar[URIRef] = DC_MSE.LicenseDocument

    id: Union[str, LicenseDocumentId] = None
    type: Optional[Union[Union[dict, Concept], list[Union[dict, Concept]]]] = empty_list()
    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, LicenseDocumentId):
            self.id = LicenseDocumentId(self.id)

        self._normalize_inlined_as_list(slot_name="type", slot_type=Concept, key_name="preferred_label", keyed=False)

        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LinguisticSystem(SupportiveEntity):
    """
    See [DCAT-AP specs:LinguisticSystem](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#LinguisticSystem)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCTERMS["LinguisticSystem"]
    class_class_curie: ClassVar[str] = "dcterms:LinguisticSystem"
    class_name: ClassVar[str] = "LinguisticSystem"
    class_model_uri: ClassVar[URIRef] = DC_MSE.LinguisticSystem

    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MediaType(SupportiveEntity):
    """
    See [DCAT-AP specs:MediaType](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#MediaType)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCTERMS["MediaType"]
    class_class_curie: ClassVar[str] = "dcterms:MediaType"
    class_name: ClassVar[str] = "MediaType"
    class_model_uri: ClassVar[URIRef] = DC_MSE.MediaType

    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MediaTypeOrExtent(SupportiveEntity):
    """
    See [DCAT-AP specs:MediaTypeOrExtent](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#MediaTypeOrExtent)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCTERMS["MediaTypeOrExtent"]
    class_class_curie: ClassVar[str] = "dcterms:MediaTypeOrExtent"
    class_name: ClassVar[str] = "MediaTypeOrExtent"
    class_model_uri: ClassVar[URIRef] = DC_MSE.MediaTypeOrExtent

    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PeriodOfTime(SupportiveEntity):
    """
    See [DCAT-AP specs:PeriodOfTime](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#PeriodOfTime)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCTERMS["PeriodOfTime"]
    class_class_curie: ClassVar[str] = "dcterms:PeriodOfTime"
    class_name: ClassVar[str] = "PeriodOfTime"
    class_model_uri: ClassVar[URIRef] = DC_MSE.PeriodOfTime

    beginning: Optional[Union[dict, "TimeInstant"]] = None
    end: Optional[Union[dict, "TimeInstant"]] = None
    end_date: Optional[Union[str, XSDDate]] = None
    start_date: Optional[Union[str, XSDDate]] = None
    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.beginning is not None and not isinstance(self.beginning, TimeInstant):
            self.beginning = TimeInstant(**as_dict(self.beginning))

        if self.end is not None and not isinstance(self.end, TimeInstant):
            self.end = TimeInstant(**as_dict(self.end))

        if self.end_date is not None and not isinstance(self.end_date, XSDDate):
            self.end_date = XSDDate(self.end_date)

        if self.start_date is not None and not isinstance(self.start_date, XSDDate):
            self.start_date = XSDDate(self.start_date)

        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Policy(SupportiveEntity):
    """
    See [DCAT-AP specs:Policy](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Policy)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ODRL["Policy"]
    class_class_curie: ClassVar[str] = "odrl:Policy"
    class_name: ClassVar[str] = "Policy"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Policy

    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ProvenanceStatement(SupportiveEntity):
    """
    See [DCAT-AP specs:ProvenanceStatement](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#ProvenanceStatement)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCTERMS["ProvenanceStatement"]
    class_class_curie: ClassVar[str] = "dcterms:ProvenanceStatement"
    class_name: ClassVar[str] = "ProvenanceStatement"
    class_model_uri: ClassVar[URIRef] = DC_MSE.ProvenanceStatement

    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Resource(SupportiveEntity):
    """
    See [DCAT-AP specs:Resource](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Resource)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RDFS["Resource"]
    class_class_curie: ClassVar[str] = "rdfs:Resource"
    class_name: ClassVar[str] = "Resource"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Resource

    id: Union[str, ResourceId] = None
    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ResourceId):
            self.id = ResourceId(self.id)

        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RightsStatement(SupportiveEntity):
    """
    See [DCAT-AP specs:RightsStatement](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#RightsStatement)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCTERMS["RightsStatement"]
    class_class_curie: ClassVar[str] = "dcterms:RightsStatement"
    class_name: ClassVar[str] = "RightsStatement"
    class_model_uri: ClassVar[URIRef] = DC_MSE.RightsStatement

    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Role(SupportiveEntity):
    """
    See [DCAT-AP specs:Role](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Role)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCAT["Role"]
    class_class_curie: ClassVar[str] = "dcat:Role"
    class_name: ClassVar[str] = "Role"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Role

    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Standard(SupportiveEntity):
    """
    See [DCAT-AP specs:Standard](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Standard)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCTERMS["Standard"]
    class_class_curie: ClassVar[str] = "dcterms:Standard"
    class_name: ClassVar[str] = "Standard"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Standard

    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Surrounding(YAMLRoot):
    """
    The surrounding in which the dataset creating activity took place (e.g. a lab).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Location"]
    class_class_curie: ClassVar[str] = "prov:Location"
    class_name: ClassVar[str] = "Surrounding"
    class_model_uri: ClassVar[URIRef] = DC_MSE.Surrounding

    title: Optional[str] = None
    description: Optional[str] = None
    type: Optional[Union[dict, DefinedTerm]] = None
    rdf_type: Optional[Union[dict, DefinedTerm]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.type is not None and not isinstance(self.type, DefinedTerm):
            self.type = DefinedTerm(**as_dict(self.type))

        if self.rdf_type is not None and not isinstance(self.rdf_type, DefinedTerm):
            self.rdf_type = DefinedTerm(**as_dict(self.rdf_type))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TimeInstant(SupportiveEntity):
    """
    See [DCAT-AP specs:TimeInstant](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#TimeInstant)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TIME["Instant"]
    class_class_curie: ClassVar[str] = "time:Instant"
    class_name: ClassVar[str] = "TimeInstant"
    class_model_uri: ClassVar[URIRef] = DC_MSE.TimeInstant

    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


# Enumerations
class ValueRoleEnum(EnumDefinitionImpl):

    SPECIFIED = PermissibleValue(
        text="SPECIFIED",
        description="Setpoint or prescribed value.")
    NOMINAL = PermissibleValue(
        text="NOMINAL",
        description="Datasheet, certificate or design value.")
    MEASURED = PermissibleValue(
        text="MEASURED",
        description="Measured value copied into the metadata (e.g. mean current from the machine log).")
    DERIVED = PermissibleValue(
        text="DERIVED",
        description="Calculated from other values.")

    _defn = EnumDefinition(
        name="ValueRoleEnum",
    )

class TemplateStatusEnum(EnumDefinitionImpl):

    DRAFT = PermissibleValue(text="DRAFT")
    ACTIVE = PermissibleValue(text="ACTIVE")
    RETIRED = PermissibleValue(text="RETIRED")

    _defn = EnumDefinition(
        name="TemplateStatusEnum",
    )

class SpecimenOrientationEnum(EnumDefinitionImpl):
    """
    Specimen axis relative to the workpiece frame.
    """
    ALONG_BUILD_DIRECTION = PermissibleValue(
        text="ALONG_BUILD_DIRECTION",
        description="Often called \"vertical\".")
    ALONG_TRAVEL_DIRECTION = PermissibleValue(
        text="ALONG_TRAVEL_DIRECTION",
        description="Often called \"horizontal\" or \"longitudinal\".")
    TRANSVERSE = PermissibleValue(
        text="TRANSVERSE",
        description="Perpendicular to both.")
    OTHER = PermissibleValue(text="OTHER")

    _defn = EnumDefinition(
        name="SpecimenOrientationEnum",
        description="Specimen axis relative to the workpiece frame.",
    )

class SurfaceConditionEnum(EnumDefinitionImpl):

    AS_BUILT = PermissibleValue(text="AS_BUILT")
    MACHINED = PermissibleValue(text="MACHINED")
    GROUND = PermissibleValue(text="GROUND")
    POLISHED = PermissibleValue(text="POLISHED")

    _defn = EnumDefinition(
        name="SurfaceConditionEnum",
    )

class DwellLogicEnum(EnumDefinitionImpl):

    FIXED_TIME = PermissibleValue(
        text="FIXED_TIME",
        description="Wait a fixed time between layers.")
    TEMPERATURE_TRIGGERED = PermissibleValue(
        text="TEMPERATURE_TRIGGERED",
        description="Wait until the interpass temperature is reached.")
    SCHEDULED_PER_LAYER = PermissibleValue(
        text="SCHEDULED_PER_LAYER",
        description="A per-layer schedule, e.g. computed by a model; held in the toolpath program.")
    CONTINUOUS = PermissibleValue(
        text="CONTINUOUS",
        description="No dwell (continuous path).")

    _defn = EnumDefinition(
        name="DwellLogicEnum",
    )

class DepositionStrategyEnum(EnumDefinitionImpl):

    UNIDIRECTIONAL = PermissibleValue(text="UNIDIRECTIONAL")
    BIDIRECTIONAL = PermissibleValue(text="BIDIRECTIONAL")
    ZIGZAG_WITH_RETURN = PermissibleValue(text="ZIGZAG_WITH_RETURN")
    CLOSED_LOOP = PermissibleValue(text="CLOSED_LOOP")
    CONTINUOUS_SPIRAL = PermissibleValue(text="CONTINUOUS_SPIRAL")
    OSCILLATION = PermissibleValue(text="OSCILLATION")
    PARALLEL_OVERLAPPING_BEADS = PermissibleValue(text="PARALLEL_OVERLAPPING_BEADS")

    _defn = EnumDefinition(
        name="DepositionStrategyEnum",
    )

class TestRateControlEnum(EnumDefinitionImpl):

    CROSSHEAD_SPEED = PermissibleValue(text="CROSSHEAD_SPEED")
    STRAIN_RATE = PermissibleValue(text="STRAIN_RATE")
    STRESS_RATE = PermissibleValue(text="STRESS_RATE")

    _defn = EnumDefinition(
        name="TestRateControlEnum",
    )

class DatasetThemes(EnumDefinitionImpl):

    AGRI = PermissibleValue(
        text="AGRI",
        description="Agriculture, fisheries, forestry and food",
        meaning=None)
    ECON = PermissibleValue(
        text="ECON",
        description="Economy and finance",
        meaning=None)
    EDUC = PermissibleValue(
        text="EDUC",
        description="Education, culture and sport",
        meaning=None)
    ENER = PermissibleValue(
        text="ENER",
        description="Energy",
        meaning=None)
    ENVI = PermissibleValue(
        text="ENVI",
        description="Environment",
        meaning=None)
    GOVE = PermissibleValue(
        text="GOVE",
        description="Government and public sector",
        meaning=None)
    HEAL = PermissibleValue(
        text="HEAL",
        description="Health",
        meaning=None)
    INTR = PermissibleValue(
        text="INTR",
        description="International issues",
        meaning=None)
    JUST = PermissibleValue(
        text="JUST",
        description="Justice, legal system and public safety",
        meaning=None)
    OP_DATPRO = PermissibleValue(
        text="OP_DATPRO",
        description="Provisional data",
        meaning=None)
    REGI = PermissibleValue(
        text="REGI",
        description="Regions and cities",
        meaning=None)
    SOCI = PermissibleValue(
        text="SOCI",
        description="Population and society",
        meaning=None)
    TECH = PermissibleValue(
        text="TECH",
        description="Science and technology",
        meaning=None)
    TRAN = PermissibleValue(
        text="TRAN",
        description="Transport",
        meaning=None)

    _defn = EnumDefinition(
        name="DatasetThemes",
    )

class TopLevelMediaTypes(EnumDefinitionImpl):

    application = PermissibleValue(text="application")
    audio = PermissibleValue(text="audio")
    example = PermissibleValue(text="example")
    font = PermissibleValue(text="font")
    haptics = PermissibleValue(text="haptics")
    image = PermissibleValue(text="image")
    message = PermissibleValue(text="message")
    model = PermissibleValue(text="model")
    multipart = PermissibleValue(text="multipart")
    text = PermissibleValue(text="text")
    video = PermissibleValue(text="video")

    _defn = EnumDefinition(
        name="TopLevelMediaTypes",
    )

class QUDTQuantityKindEnum(EnumDefinitionImpl):
    """
    Possible kinds of quantifiable attribute types provided as QUDT QualityKind instances.
    """
    _defn = EnumDefinition(
        name="QUDTQuantityKindEnum",
        description="Possible kinds of quantifiable attribute types provided as QUDT QualityKind instances.",
    )

class QUDTUnitEnum(EnumDefinitionImpl):
    """
    Possible kinds of QUDT unit instances.
    """
    _defn = EnumDefinition(
        name="QUDTUnitEnum",
        description="Possible kinds of QUDT unit instances.",
    )

# Slots
class slots:
    pass

slots.started_at_time = Slot(uri=PROV.startedAtTime, name="started_at_time", curie=PROV.curie('startedAtTime'),
                   model_uri=DC_MSE.started_at_time, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.ended_at_time = Slot(uri=PROV.endedAtTime, name="ended_at_time", curie=PROV.curie('endedAtTime'),
                   model_uri=DC_MSE.ended_at_time, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.precedes = Slot(uri=DC_MSE.precedes, name="precedes", curie=DC_MSE.curie('precedes'),
                   model_uri=DC_MSE.precedes, domain=None, range=Optional[Union[Union[str, ActivityId], list[Union[str, ActivityId]]]])

slots.used_machine = Slot(uri=PROV.wasAssociatedWith, name="used_machine", curie=PROV.curie('wasAssociatedWith'),
                   model_uri=DC_MSE.used_machine, domain=None, range=Optional[Union[Union[str, MachineId], list[Union[str, MachineId]]]])

slots.used_tool = Slot(uri=PROV.wasAssociatedWith, name="used_tool", curie=PROV.curie('wasAssociatedWith'),
                   model_uri=DC_MSE.used_tool, domain=None, range=Optional[Union[Union[str, ToolId], list[Union[str, ToolId]]]])

slots.uses_configuration = Slot(uri=DC_MSE.uses_configuration, name="uses_configuration", curie=DC_MSE.curie('uses_configuration'),
                   model_uri=DC_MSE.uses_configuration, domain=None, range=Optional[Union[dict[Union[str, DeviceConfigurationId], Union[dict, DeviceConfiguration]], list[Union[dict, DeviceConfiguration]]]])

slots.investigated_property = Slot(uri=DC_MSE.investigated_property, name="investigated_property", curie=DC_MSE.curie('investigated_property'),
                   model_uri=DC_MSE.investigated_property, domain=None, range=Optional[Union[dict[Union[str, DefinedTermId], Union[dict, DefinedTerm]], list[Union[dict, DefinedTerm]]]])

slots.record_type = Slot(uri=DC_MSE.record_type, name="record_type", curie=DC_MSE.curie('record_type'),
                   model_uri=DC_MSE.record_type, domain=None, range=Optional[str])

slots.based_on = Slot(uri=PROV.wasDerivedFrom, name="based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DC_MSE.based_on, domain=None, range=Optional[str])

slots.previous_version = Slot(uri=PROV.wasRevisionOf, name="previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DC_MSE.previous_version, domain=None, range=Optional[str])

slots.template_version = Slot(uri=DCAT.version, name="template_version", curie=DCAT.curie('version'),
                   model_uri=DC_MSE.template_version, domain=None, range=Optional[str])

slots.template_status = Slot(uri=DC_MSE.template_status, name="template_status", curie=DC_MSE.curie('template_status'),
                   model_uri=DC_MSE.template_status, domain=None, range=Optional[Union[str, "TemplateStatusEnum"]])

slots.document_reference = Slot(uri=FOAF.page, name="document_reference", curie=FOAF.curie('page'),
                   model_uri=DC_MSE.document_reference, domain=None, range=Optional[Union[dict[Union[str, DocumentId], Union[dict, Document]], list[Union[dict, Document]]]])

slots.configures = Slot(uri=DC_MSE.configures, name="configures", curie=DC_MSE.curie('configures'),
                   model_uri=DC_MSE.configures, domain=None, range=Optional[Union[str, DeviceId]])

slots.configuration_file = Slot(uri=DC_MSE.configuration_file, name="configuration_file", curie=DC_MSE.curie('configuration_file'),
                   model_uri=DC_MSE.configuration_file, domain=None, range=Optional[Union[dict[Union[str, DocumentId], Union[dict, Document]], list[Union[dict, Document]]]])

slots.manufacturer = Slot(uri=SCHEMA.manufacturer, name="manufacturer", curie=SCHEMA.curie('manufacturer'),
                   model_uri=DC_MSE.manufacturer, domain=None, range=Optional[str])

slots.model_name = Slot(uri=SCHEMA.model, name="model_name", curie=SCHEMA.curie('model'),
                   model_uri=DC_MSE.model_name, domain=None, range=Optional[str])

slots.serial_number = Slot(uri=SCHEMA.serialNumber, name="serial_number", curie=SCHEMA.curie('serialNumber'),
                   model_uri=DC_MSE.serial_number, domain=None, range=Optional[str])

slots.located_in = Slot(uri=PROV.atLocation, name="located_in", curie=PROV.curie('atLocation'),
                   model_uri=DC_MSE.located_in, domain=None, range=Optional[Union[dict, Surrounding]])

slots.capable_of = Slot(uri=DC_MSE.capable_of, name="capable_of", curie=DC_MSE.curie('capable_of'),
                   model_uri=DC_MSE.capable_of, domain=None, range=Optional[Union[dict[Union[str, DefinedTermId], Union[dict, DefinedTerm]], list[Union[dict, DefinedTerm]]]])

slots.standard_configuration = Slot(uri=DC_MSE.standard_configuration, name="standard_configuration", curie=DC_MSE.curie('standard_configuration'),
                   model_uri=DC_MSE.standard_configuration, domain=None, range=Optional[Union[str, DeviceConfigurationId]])

slots.is_consumable = Slot(uri=DC_MSE.is_consumable, name="is_consumable", curie=DC_MSE.curie('is_consumable'),
                   model_uri=DC_MSE.is_consumable, domain=None, range=Optional[Union[bool, Bool]])

slots.material_designation = Slot(uri=DC_MSE.material_designation, name="material_designation", curie=DC_MSE.curie('material_designation'),
                   model_uri=DC_MSE.material_designation, domain=None, range=Optional[str])

slots.lot_number = Slot(uri=DC_MSE.lot_number, name="lot_number", curie=DC_MSE.curie('lot_number'),
                   model_uri=DC_MSE.lot_number, domain=None, range=Optional[str])

slots.supplier = Slot(uri=DC_MSE.supplier, name="supplier", curie=DC_MSE.curie('supplier'),
                   model_uri=DC_MSE.supplier, domain=None, range=Optional[str])

slots.certificate = Slot(uri=DC_MSE.certificate, name="certificate", curie=DC_MSE.curie('certificate'),
                   model_uri=DC_MSE.certificate, domain=None, range=Optional[Union[dict, Document]])

slots.derived_from = Slot(uri=PROV.wasDerivedFrom, name="derived_from", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DC_MSE.derived_from, domain=None, range=Optional[Union[str, EvaluatedEntityId]])

slots.made_of = Slot(uri=DC_MSE.made_of, name="made_of", curie=DC_MSE.curie('made_of'),
                   model_uri=DC_MSE.made_of, domain=None, range=Optional[Union[Union[str, MaterialId], list[Union[str, MaterialId]]]])

slots.extraction_location = Slot(uri=DC_MSE.extraction_location, name="extraction_location", curie=DC_MSE.curie('extraction_location'),
                   model_uri=DC_MSE.extraction_location, domain=None, range=Optional[Union[dict, LocationInPart]])

slots.specimen_orientation = Slot(uri=DC_MSE.specimen_orientation, name="specimen_orientation", curie=DC_MSE.curie('specimen_orientation'),
                   model_uri=DC_MSE.specimen_orientation, domain=None, range=Optional[Union[str, "SpecimenOrientationEnum"]])

slots.surface_condition = Slot(uri=DC_MSE.surface_condition, name="surface_condition", curie=DC_MSE.curie('surface_condition'),
                   model_uri=DC_MSE.surface_condition, domain=None, range=Optional[Union[str, "SurfaceConditionEnum"]])

slots.specimen_geometry = Slot(uri=DC_MSE.specimen_geometry, name="specimen_geometry", curie=DC_MSE.curie('specimen_geometry'),
                   model_uri=DC_MSE.specimen_geometry, domain=None, range=Optional[str])

slots.region_label = Slot(uri=DC_MSE.region_label, name="region_label", curie=DC_MSE.curie('region_label'),
                   model_uri=DC_MSE.region_label, domain=None, range=Optional[str])

slots.height_above_substrate = Slot(uri=DC_MSE.height_above_substrate, name="height_above_substrate", curie=DC_MSE.curie('height_above_substrate'),
                   model_uri=DC_MSE.height_above_substrate, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.position_along_path = Slot(uri=DC_MSE.position_along_path, name="position_along_path", curie=DC_MSE.curie('position_along_path'),
                   model_uri=DC_MSE.position_along_path, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.used_material = Slot(uri=PROV.used, name="used_material", curie=PROV.curie('used'),
                   model_uri=DC_MSE.used_material, domain=None, range=Optional[Union[Union[str, MaterialId], list[Union[str, MaterialId]]]])

slots.used_workpiece = Slot(uri=PROV.used, name="used_workpiece", curie=PROV.curie('used'),
                   model_uri=DC_MSE.used_workpiece, domain=None, range=Optional[Union[Union[str, EvaluatedEntityId], list[Union[str, EvaluatedEntityId]]]])

slots.generated_item = Slot(uri=PROV.generated, name="generated_item", curie=PROV.curie('generated'),
                   model_uri=DC_MSE.generated_item, domain=None, range=Optional[Union[Union[str, EvaluatedEntityId], list[Union[str, EvaluatedEntityId]]]])

slots.value_role = Slot(uri=DC_MSE.value_role, name="value_role", curie=DC_MSE.curie('value_role'),
                   model_uri=DC_MSE.value_role, domain=None, range=Optional[Union[str, "ValueRoleEnum"]])

slots.lower_bound = Slot(uri=DC_MSE.lower_bound, name="lower_bound", curie=DC_MSE.curie('lower_bound'),
                   model_uri=DC_MSE.lower_bound, domain=None, range=Optional[float])

slots.upper_bound = Slot(uri=DC_MSE.upper_bound, name="upper_bound", curie=DC_MSE.curie('upper_bound'),
                   model_uri=DC_MSE.upper_bound, domain=None, range=Optional[float])

slots.arc_process_variant = Slot(uri=DC_MSE.arc_process_variant, name="arc_process_variant", curie=DC_MSE.curie('arc_process_variant'),
                   model_uri=DC_MSE.arc_process_variant, domain=None, range=Optional[Union[Union[dict, QualitativeAttribute], list[Union[dict, QualitativeAttribute]]]])

slots.wire_feed_speed = Slot(uri=DC_MSE.wire_feed_speed, name="wire_feed_speed", curie=DC_MSE.curie('wire_feed_speed'),
                   model_uri=DC_MSE.wire_feed_speed, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.travel_speed = Slot(uri=DC_MSE.travel_speed, name="travel_speed", curie=DC_MSE.curie('travel_speed'),
                   model_uri=DC_MSE.travel_speed, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.contact_tip_to_work_distance = Slot(uri=DC_MSE.contact_tip_to_work_distance, name="contact_tip_to_work_distance", curie=DC_MSE.curie('contact_tip_to_work_distance'),
                   model_uri=DC_MSE.contact_tip_to_work_distance, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.shielding_gas = Slot(uri=DC_MSE.shielding_gas, name="shielding_gas", curie=DC_MSE.curie('shielding_gas'),
                   model_uri=DC_MSE.shielding_gas, domain=None, range=Optional[Union[Union[dict, QualitativeAttribute], list[Union[dict, QualitativeAttribute]]]])

slots.shielding_gas_flow_rate = Slot(uri=DC_MSE.shielding_gas_flow_rate, name="shielding_gas_flow_rate", curie=DC_MSE.curie('shielding_gas_flow_rate'),
                   model_uri=DC_MSE.shielding_gas_flow_rate, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.interpass_temperature = Slot(uri=DC_MSE.interpass_temperature, name="interpass_temperature", curie=DC_MSE.curie('interpass_temperature'),
                   model_uri=DC_MSE.interpass_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.interlayer_dwell_logic = Slot(uri=DC_MSE.interlayer_dwell_logic, name="interlayer_dwell_logic", curie=DC_MSE.curie('interlayer_dwell_logic'),
                   model_uri=DC_MSE.interlayer_dwell_logic, domain=None, range=Optional[Union[str, "DwellLogicEnum"]])

slots.interlayer_dwell_time = Slot(uri=DC_MSE.interlayer_dwell_time, name="interlayer_dwell_time", curie=DC_MSE.curie('interlayer_dwell_time'),
                   model_uri=DC_MSE.interlayer_dwell_time, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.deposition_strategy = Slot(uri=DC_MSE.deposition_strategy, name="deposition_strategy", curie=DC_MSE.curie('deposition_strategy'),
                   model_uri=DC_MSE.deposition_strategy, domain=None, range=Optional[Union[str, "DepositionStrategyEnum"]])

slots.programmed_layer_height = Slot(uri=DC_MSE.programmed_layer_height, name="programmed_layer_height", curie=DC_MSE.curie('programmed_layer_height'),
                   model_uri=DC_MSE.programmed_layer_height, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.number_of_layers = Slot(uri=DC_MSE.number_of_layers, name="number_of_layers", curie=DC_MSE.curie('number_of_layers'),
                   model_uri=DC_MSE.number_of_layers, domain=None, range=Optional[int])

slots.toolpath_program = Slot(uri=DC_MSE.toolpath_program, name="toolpath_program", curie=DC_MSE.curie('toolpath_program'),
                   model_uri=DC_MSE.toolpath_program, domain=None, range=Optional[Union[dict, Document]])

slots.test_standard = Slot(uri=DCTERMS.conformsTo, name="test_standard", curie=DCTERMS.curie('conformsTo'),
                   model_uri=DC_MSE.test_standard, domain=None, range=Optional[Union[Union[dict, Standard], list[Union[dict, Standard]]]])

slots.test_rate_control = Slot(uri=DC_MSE.test_rate_control, name="test_rate_control", curie=DC_MSE.curie('test_rate_control'),
                   model_uri=DC_MSE.test_rate_control, domain=None, range=Optional[Union[str, "TestRateControlEnum"]])

slots.test_rate = Slot(uri=DC_MSE.test_rate, name="test_rate", curie=DC_MSE.curie('test_rate'),
                   model_uri=DC_MSE.test_rate, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.test_temperature = Slot(uri=DC_MSE.test_temperature, name="test_temperature", curie=DC_MSE.curie('test_temperature'),
                   model_uri=DC_MSE.test_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.sampling_rate = Slot(uri=DC_MSE.sampling_rate, name="sampling_rate", curie=DC_MSE.curie('sampling_rate'),
                   model_uri=DC_MSE.sampling_rate, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.machines = Slot(uri=DC_MSE.machines, name="machines", curie=DC_MSE.curie('machines'),
                   model_uri=DC_MSE.machines, domain=None, range=Optional[Union[dict[Union[str, MachineId], Union[dict, Machine]], list[Union[dict, Machine]]]])

slots.tools = Slot(uri=DC_MSE.tools, name="tools", curie=DC_MSE.curie('tools'),
                   model_uri=DC_MSE.tools, domain=None, range=Optional[Union[dict[Union[str, ToolId], Union[dict, Tool]], list[Union[dict, Tool]]]])

slots.materials = Slot(uri=DC_MSE.materials, name="materials", curie=DC_MSE.curie('materials'),
                   model_uri=DC_MSE.materials, domain=None, range=Optional[Union[dict[Union[str, MaterialId], Union[dict, Material]], list[Union[dict, Material]]]])

slots.procedures = Slot(uri=DC_MSE.procedures, name="procedures", curie=DC_MSE.curie('procedures'),
                   model_uri=DC_MSE.procedures, domain=None, range=Optional[Union[dict[Union[str, ProcedureId], Union[dict, Procedure]], list[Union[dict, Procedure]]]])

slots.device_configurations = Slot(uri=DC_MSE.device_configurations, name="device_configurations", curie=DC_MSE.curie('device_configurations'),
                   model_uri=DC_MSE.device_configurations, domain=None, range=Optional[Union[dict[Union[str, DeviceConfigurationId], Union[dict, DeviceConfiguration]], list[Union[dict, DeviceConfiguration]]]])

slots.workpieces = Slot(uri=DC_MSE.workpieces, name="workpieces", curie=DC_MSE.curie('workpieces'),
                   model_uri=DC_MSE.workpieces, domain=None, range=Optional[Union[dict[Union[str, WorkpieceId], Union[dict, Workpiece]], list[Union[dict, Workpiece]]]])

slots.specimens = Slot(uri=DC_MSE.specimens, name="specimens", curie=DC_MSE.curie('specimens'),
                   model_uri=DC_MSE.specimens, domain=None, range=Optional[Union[dict[Union[str, SpecimenId], Union[dict, Specimen]], list[Union[dict, Specimen]]]])

slots.process_steps = Slot(uri=DC_MSE.process_steps, name="process_steps", curie=DC_MSE.curie('process_steps'),
                   model_uri=DC_MSE.process_steps, domain=None, range=Optional[Union[dict[Union[str, ManufacturingProcessId], Union[dict, ManufacturingProcess]], list[Union[dict, ManufacturingProcess]]]])

slots.access_URL = Slot(uri=DCAT.accessURL, name="access_URL", curie=DCAT.curie('accessURL'),
                   model_uri=DC_MSE.access_URL, domain=None, range=Optional[str])

slots.access_rights = Slot(uri=DCTERMS.accessRights, name="access_rights", curie=DCTERMS.curie('accessRights'),
                   model_uri=DC_MSE.access_rights, domain=None, range=Optional[str])

slots.access_service = Slot(uri=DCAT.accessService, name="access_service", curie=DCAT.curie('accessService'),
                   model_uri=DC_MSE.access_service, domain=None, range=Optional[str])

slots.algorithm = Slot(uri=SPDX.algorithm, name="algorithm", curie=SPDX.curie('algorithm'),
                   model_uri=DC_MSE.algorithm, domain=None, range=Optional[str])

slots.applicable_legislation = Slot(uri=DCATAP.applicableLegislation, name="applicable_legislation", curie=DCATAP.curie('applicableLegislation'),
                   model_uri=DC_MSE.applicable_legislation, domain=None, range=Optional[str])

slots.application_profile = Slot(uri=DCTERMS.conformsTo, name="application_profile", curie=DCTERMS.curie('conformsTo'),
                   model_uri=DC_MSE.application_profile, domain=None, range=Optional[str])

slots.availability = Slot(uri=DCATAP.availability, name="availability", curie=DCATAP.curie('availability'),
                   model_uri=DC_MSE.availability, domain=None, range=Optional[str])

slots.bbox = Slot(uri=DCAT.bbox, name="bbox", curie=DCAT.curie('bbox'),
                   model_uri=DC_MSE.bbox, domain=None, range=Optional[str])

slots.beginning = Slot(uri=TIME.hasBeginning, name="beginning", curie=TIME.curie('hasBeginning'),
                   model_uri=DC_MSE.beginning, domain=None, range=Optional[str])

slots.byte_size = Slot(uri=DCAT.byteSize, name="byte_size", curie=DCAT.curie('byteSize'),
                   model_uri=DC_MSE.byte_size, domain=None, range=Optional[str])

slots.carried_out_by = Slot(uri=PROV.wasAssociatedWith, name="carried_out_by", curie=PROV.curie('wasAssociatedWith'),
                   model_uri=DC_MSE.carried_out_by, domain=None, range=Optional[Union[dict[Union[str, AgenticEntityId], Union[dict, AgenticEntity]], list[Union[dict, AgenticEntity]]]])

slots.catalogue = Slot(uri=DCAT.catalog, name="catalogue", curie=DCAT.curie('catalog'),
                   model_uri=DC_MSE.catalogue, domain=None, range=Optional[str])

slots.centroid = Slot(uri=DCAT.centroid, name="centroid", curie=DCAT.curie('centroid'),
                   model_uri=DC_MSE.centroid, domain=None, range=Optional[str])

slots.change_type = Slot(uri=ADMS.status, name="change_type", curie=ADMS.curie('status'),
                   model_uri=DC_MSE.change_type, domain=None, range=Optional[str])

slots.checksum = Slot(uri=SPDX.checksum, name="checksum", curie=SPDX.curie('checksum'),
                   model_uri=DC_MSE.checksum, domain=None, range=Optional[str])

slots.checksum_value = Slot(uri=SPDX.checksumValue, name="checksum_value", curie=SPDX.curie('checksumValue'),
                   model_uri=DC_MSE.checksum_value, domain=None, range=Optional[str])

slots.compression_format = Slot(uri=DCAT.compressFormat, name="compression_format", curie=DCAT.curie('compressFormat'),
                   model_uri=DC_MSE.compression_format, domain=None, range=Optional[str])

slots.conforms_to = Slot(uri=DCTERMS.conformsTo, name="conforms_to", curie=DCTERMS.curie('conformsTo'),
                   model_uri=DC_MSE.conforms_to, domain=None, range=Optional[str])

slots.contact_point = Slot(uri=DCAT.contactPoint, name="contact_point", curie=DCAT.curie('contactPoint'),
                   model_uri=DC_MSE.contact_point, domain=None, range=Optional[str])

slots.creator = Slot(uri=DCTERMS.creator, name="creator", curie=DCTERMS.curie('creator'),
                   model_uri=DC_MSE.creator, domain=None, range=Optional[str])

slots.dataset_distribution = Slot(uri=DCAT.distribution, name="dataset_distribution", curie=DCAT.curie('distribution'),
                   model_uri=DC_MSE.dataset_distribution, domain=None, range=Optional[str])

slots.description = Slot(uri=DCTERMS.description, name="description", curie=DCTERMS.curie('description'),
                   model_uri=DC_MSE.description, domain=None, range=Optional[str])

slots.documentation = Slot(uri=FOAF.page, name="documentation", curie=FOAF.curie('page'),
                   model_uri=DC_MSE.documentation, domain=None, range=Optional[str])

slots.download_URL = Slot(uri=DCAT.downloadURL, name="download_URL", curie=DCAT.curie('downloadURL'),
                   model_uri=DC_MSE.download_URL, domain=None, range=Optional[str])

slots.end = Slot(uri=TIME.hasEnd, name="end", curie=TIME.curie('hasEnd'),
                   model_uri=DC_MSE.end, domain=None, range=Optional[str])

slots.end_date = Slot(uri=DCAT.endDate, name="end_date", curie=DCAT.curie('endDate'),
                   model_uri=DC_MSE.end_date, domain=None, range=Optional[str])

slots.endpoint_URL = Slot(uri=DCAT.endpointURL, name="endpoint_URL", curie=DCAT.curie('endpointURL'),
                   model_uri=DC_MSE.endpoint_URL, domain=None, range=Optional[str])

slots.endpoint_description = Slot(uri=DCAT.endpointDescription, name="endpoint_description", curie=DCAT.curie('endpointDescription'),
                   model_uri=DC_MSE.endpoint_description, domain=None, range=Optional[str])

slots.evaluated_activity = Slot(uri=PROV.wasInformedBy, name="evaluated_activity", curie=PROV.curie('wasInformedBy'),
                   model_uri=DC_MSE.evaluated_activity, domain=None, range=Optional[Union[dict[Union[str, EvaluatedActivityId], Union[dict, EvaluatedActivity]], list[Union[dict, EvaluatedActivity]]]])

slots.evaluated_entity = Slot(uri=PROV.used, name="evaluated_entity", curie=PROV.curie('used'),
                   model_uri=DC_MSE.evaluated_entity, domain=None, range=Optional[Union[dict[Union[str, EvaluatedEntityId], Union[dict, EvaluatedEntity]], list[Union[dict, EvaluatedEntity]]]])

slots.format = Slot(uri=DCTERMS.format, name="format", curie=DCTERMS.curie('format'),
                   model_uri=DC_MSE.format, domain=None, range=Optional[str])

slots.frequency = Slot(uri=DCTERMS.accrualPeriodicity, name="frequency", curie=DCTERMS.curie('accrualPeriodicity'),
                   model_uri=DC_MSE.frequency, domain=None, range=Optional[str])

slots.geographical_coverage = Slot(uri=DCTERMS.spatial, name="geographical_coverage", curie=DCTERMS.curie('spatial'),
                   model_uri=DC_MSE.geographical_coverage, domain=None, range=Optional[str])

slots.geometry = Slot(uri=LOCN.geometry, name="geometry", curie=LOCN.curie('geometry'),
                   model_uri=DC_MSE.geometry, domain=None, range=Optional[str])

slots.had_input_activity = Slot(uri=PROV.wasInformedBy, name="had_input_activity", curie=PROV.curie('wasInformedBy'),
                   model_uri=DC_MSE.had_input_activity, domain=None, range=Optional[Union[dict[Union[str, ActivityId], Union[dict, Activity]], list[Union[dict, Activity]]]])

slots.had_input_entity = Slot(uri=PROV.used, name="had_input_entity", curie=PROV.curie('used'),
                   model_uri=DC_MSE.had_input_entity, domain=None, range=Optional[Union[dict[Union[str, EntityId], Union[dict, Entity]], list[Union[dict, Entity]]]])

slots.had_output_entity = Slot(uri=PROV.generated, name="had_output_entity", curie=PROV.curie('generated'),
                   model_uri=DC_MSE.had_output_entity, domain=None, range=Optional[Union[dict[Union[str, EntityId], Union[dict, Entity]], list[Union[dict, Entity]]]])

slots.had_role = Slot(uri=DCAT.hadRole, name="had_role", curie=DCAT.curie('hadRole'),
                   model_uri=DC_MSE.had_role, domain=None, range=Optional[str])

slots.has_dataset = Slot(uri=DCAT.dataset, name="has_dataset", curie=DCAT.curie('dataset'),
                   model_uri=DC_MSE.has_dataset, domain=None, range=Optional[str])

slots.has_part = Slot(uri=DCTERMS.hasPart, name="has_part", curie=DCTERMS.curie('hasPart'),
                   model_uri=DC_MSE.has_part, domain=None, range=Optional[Union[str, ActivityId]])

slots.has_policy = Slot(uri=ODRL.hasPolicy, name="has_policy", curie=ODRL.curie('hasPolicy'),
                   model_uri=DC_MSE.has_policy, domain=None, range=Optional[str])

slots.has_qualitative_attribute = Slot(uri=DCTERMS.relation, name="has_qualitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DC_MSE.has_qualitative_attribute, domain=None, range=Optional[Union[Union[dict, QualitativeAttribute], list[Union[dict, QualitativeAttribute]]]])

slots.has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DC_MSE.has_quantitative_attribute, domain=None, range=Optional[Union[Union[dict, QuantitativeAttribute], list[Union[dict, QuantitativeAttribute]]]])

slots.has_version = Slot(uri=DCAT.hasVersion, name="has_version", curie=DCAT.curie('hasVersion'),
                   model_uri=DC_MSE.has_version, domain=None, range=Optional[str])

slots.homepage = Slot(uri=FOAF.homepage, name="homepage", curie=FOAF.curie('homepage'),
                   model_uri=DC_MSE.homepage, domain=None, range=Optional[str])

slots.id = Slot(uri=DCATAP_PLUS.id, name="id", curie=DCATAP_PLUS.curie('id'),
                   model_uri=DC_MSE.id, domain=None, range=URIRef)

slots.identifier = Slot(uri=DCTERMS.identifier, name="identifier", curie=DCTERMS.curie('identifier'),
                   model_uri=DC_MSE.identifier, domain=None, range=Optional[str])

slots.in_series = Slot(uri=DCAT.inSeries, name="in_series", curie=DCAT.curie('inSeries'),
                   model_uri=DC_MSE.in_series, domain=None, range=Optional[str])

slots.is_about_activity = Slot(uri=DCTERMS.subject, name="is_about_activity", curie=DCTERMS.curie('subject'),
                   model_uri=DC_MSE.is_about_activity, domain=None, range=Optional[Union[dict[Union[str, EvaluatedActivityId], Union[dict, EvaluatedActivity]], list[Union[dict, EvaluatedActivity]]]])

slots.is_about_entity = Slot(uri=DCTERMS.subject, name="is_about_entity", curie=DCTERMS.curie('subject'),
                   model_uri=DC_MSE.is_about_entity, domain=None, range=Optional[Union[dict[Union[str, EvaluatedEntityId], Union[dict, EvaluatedEntity]], list[Union[dict, EvaluatedEntity]]]])

slots.is_referenced_by = Slot(uri=DCTERMS.isReferencedBy, name="is_referenced_by", curie=DCTERMS.curie('isReferencedBy'),
                   model_uri=DC_MSE.is_referenced_by, domain=None, range=Optional[str])

slots.keyword = Slot(uri=DCAT.keyword, name="keyword", curie=DCAT.curie('keyword'),
                   model_uri=DC_MSE.keyword, domain=None, range=Optional[str])

slots.landing_page = Slot(uri=DCAT.landingPage, name="landing_page", curie=DCAT.curie('landingPage'),
                   model_uri=DC_MSE.landing_page, domain=None, range=Optional[str])

slots.language = Slot(uri=DCTERMS.language, name="language", curie=DCTERMS.curie('language'),
                   model_uri=DC_MSE.language, domain=None, range=Optional[str])

slots.licence = Slot(uri=DCTERMS.license, name="licence", curie=DCTERMS.curie('license'),
                   model_uri=DC_MSE.licence, domain=None, range=Optional[str])

slots.linked_schemas = Slot(uri=DCTERMS.conformsTo, name="linked_schemas", curie=DCTERMS.curie('conformsTo'),
                   model_uri=DC_MSE.linked_schemas, domain=None, range=Optional[str])

slots.listing_date = Slot(uri=DCTERMS.issued, name="listing_date", curie=DCTERMS.curie('issued'),
                   model_uri=DC_MSE.listing_date, domain=None, range=Optional[str])

slots.media_type = Slot(uri=DCAT.mediaType, name="media_type", curie=DCAT.curie('mediaType'),
                   model_uri=DC_MSE.media_type, domain=None, range=Optional[str])

slots.modification_date = Slot(uri=DCTERMS.modified, name="modification_date", curie=DCTERMS.curie('modified'),
                   model_uri=DC_MSE.modification_date, domain=None, range=Optional[str])

slots.name = Slot(uri=FOAF.name, name="name", curie=FOAF.curie('name'),
                   model_uri=DC_MSE.name, domain=None, range=Optional[str])

slots.notation = Slot(uri=SKOS.notation, name="notation", curie=SKOS.curie('notation'),
                   model_uri=DC_MSE.notation, domain=None, range=Optional[str])

slots.occurred_in = Slot(uri=PROV.atLocation, name="occurred_in", curie=PROV.curie('atLocation'),
                   model_uri=DC_MSE.occurred_in, domain=None, range=Optional[Union[dict, Surrounding]])

slots.other_identifier = Slot(uri=ADMS.identifier, name="other_identifier", curie=ADMS.curie('identifier'),
                   model_uri=DC_MSE.other_identifier, domain=None, range=Optional[str])

slots.packaging_format = Slot(uri=DCAT.packageFormat, name="packaging_format", curie=DCAT.curie('packageFormat'),
                   model_uri=DC_MSE.packaging_format, domain=None, range=Optional[str])

slots.part_of = Slot(uri=DCTERMS.isPartOf, name="part_of", curie=DCTERMS.curie('isPartOf'),
                   model_uri=DC_MSE.part_of, domain=None, range=Optional[Union[str, ActivityId]])

slots.preferred_label = Slot(uri=SKOS.prefLabel, name="preferred_label", curie=SKOS.curie('prefLabel'),
                   model_uri=DC_MSE.preferred_label, domain=None, range=Optional[str])

slots.primary_topic = Slot(uri=FOAF.primaryTopic, name="primary_topic", curie=FOAF.curie('primaryTopic'),
                   model_uri=DC_MSE.primary_topic, domain=None, range=Optional[str])

slots.provenance = Slot(uri=DCTERMS.provenance, name="provenance", curie=DCTERMS.curie('provenance'),
                   model_uri=DC_MSE.provenance, domain=None, range=Optional[str])

slots.publisher = Slot(uri=DCTERMS.publisher, name="publisher", curie=DCTERMS.curie('publisher'),
                   model_uri=DC_MSE.publisher, domain=None, range=Optional[str])

slots.qualified_attribution = Slot(uri=PROV.qualifiedAttribution, name="qualified_attribution", curie=PROV.curie('qualifiedAttribution'),
                   model_uri=DC_MSE.qualified_attribution, domain=None, range=Optional[str])

slots.qualified_relation = Slot(uri=DCAT.qualifiedRelation, name="qualified_relation", curie=DCAT.curie('qualifiedRelation'),
                   model_uri=DC_MSE.qualified_relation, domain=None, range=Optional[str])

slots.rdf_type = Slot(uri=RDF.type, name="rdf_type", curie=RDF.curie('type'),
                   model_uri=DC_MSE.rdf_type, domain=None, range=Optional[Union[dict, DefinedTerm]])

slots.realized_plan = Slot(uri=PROV.used, name="realized_plan", curie=PROV.curie('used'),
                   model_uri=DC_MSE.realized_plan, domain=None, range=Optional[Union[dict, Plan]])

slots.record = Slot(uri=DCAT.record, name="record", curie=DCAT.curie('record'),
                   model_uri=DC_MSE.record, domain=None, range=Optional[str])

slots.related_resource = Slot(uri=DCTERMS.relation, name="related_resource", curie=DCTERMS.curie('relation'),
                   model_uri=DC_MSE.related_resource, domain=None, range=Optional[str])

slots.relation = Slot(uri=DCTERMS.relation, name="relation", curie=DCTERMS.curie('relation'),
                   model_uri=DC_MSE.relation, domain=None, range=Optional[str])

slots.release_date = Slot(uri=DCTERMS.issued, name="release_date", curie=DCTERMS.curie('issued'),
                   model_uri=DC_MSE.release_date, domain=None, range=Optional[str])

slots.rights = Slot(uri=DCTERMS.rights, name="rights", curie=DCTERMS.curie('rights'),
                   model_uri=DC_MSE.rights, domain=None, range=Optional[str])

slots.sample = Slot(uri=ADMS.sample, name="sample", curie=ADMS.curie('sample'),
                   model_uri=DC_MSE.sample, domain=None, range=Optional[str])

slots.serves_dataset = Slot(uri=DCAT.servesDataset, name="serves_dataset", curie=DCAT.curie('servesDataset'),
                   model_uri=DC_MSE.serves_dataset, domain=None, range=Optional[str])

slots.service = Slot(uri=DCAT.service, name="service", curie=DCAT.curie('service'),
                   model_uri=DC_MSE.service, domain=None, range=Optional[str])

slots.source = Slot(uri=DCTERMS.source, name="source", curie=DCTERMS.curie('source'),
                   model_uri=DC_MSE.source, domain=None, range=Optional[str])

slots.source_metadata = Slot(uri=DCTERMS.source, name="source_metadata", curie=DCTERMS.curie('source'),
                   model_uri=DC_MSE.source_metadata, domain=None, range=Optional[str])

slots.spatial_resolution = Slot(uri=DCAT.spatialResolutionInMeters, name="spatial_resolution", curie=DCAT.curie('spatialResolutionInMeters'),
                   model_uri=DC_MSE.spatial_resolution, domain=None, range=Optional[str])

slots.start_date = Slot(uri=DCAT.startDate, name="start_date", curie=DCAT.curie('startDate'),
                   model_uri=DC_MSE.start_date, domain=None, range=Optional[str])

slots.status = Slot(uri=ADMS.status, name="status", curie=ADMS.curie('status'),
                   model_uri=DC_MSE.status, domain=None, range=Optional[str])

slots.temporal_coverage = Slot(uri=DCTERMS.temporal, name="temporal_coverage", curie=DCTERMS.curie('temporal'),
                   model_uri=DC_MSE.temporal_coverage, domain=None, range=Optional[str])

slots.temporal_resolution = Slot(uri=DCAT.temporalResolution, name="temporal_resolution", curie=DCAT.curie('temporalResolution'),
                   model_uri=DC_MSE.temporal_resolution, domain=None, range=Optional[str])

slots.theme = Slot(uri=DCAT.theme, name="theme", curie=DCAT.curie('theme'),
                   model_uri=DC_MSE.theme, domain=None, range=Optional[str])

slots.themes = Slot(uri=DCAT.themeTaxonomy, name="themes", curie=DCAT.curie('themeTaxonomy'),
                   model_uri=DC_MSE.themes, domain=None, range=Optional[str])

slots.title = Slot(uri=DCTERMS.title, name="title", curie=DCTERMS.curie('title'),
                   model_uri=DC_MSE.title, domain=None, range=Optional[str])

slots.type = Slot(uri=DCTERMS.type, name="type", curie=DCTERMS.curie('type'),
                   model_uri=DC_MSE.type, domain=None, range=Optional[str])

slots.value = Slot(uri=PROV.value, name="value", curie=PROV.curie('value'),
                   model_uri=DC_MSE.value, domain=None, range=Optional[str])

slots.version = Slot(uri=DCAT.version, name="version", curie=DCAT.curie('version'),
                   model_uri=DC_MSE.version, domain=None, range=Optional[str])

slots.version_notes = Slot(uri=ADMS.versionNotes, name="version_notes", curie=ADMS.curie('versionNotes'),
                   model_uri=DC_MSE.version_notes, domain=None, range=Optional[str])

slots.was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DC_MSE.was_generated_by, domain=None, range=Optional[str])

slots.definedTerm__from_CV = Slot(uri=SCHEMA.inDefinedTermSet, name="definedTerm__from_CV", curie=SCHEMA.curie('inDefinedTermSet'),
                   model_uri=DC_MSE.definedTerm__from_CV, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.quantitativeAttribute__has_quantity_type = Slot(uri=QUDT.hasQuantityKind, name="quantitativeAttribute__has_quantity_type", curie=QUDT.curie('hasQuantityKind'),
                   model_uri=DC_MSE.quantitativeAttribute__has_quantity_type, domain=None, range=Union[str, DefinedTermId])

slots.quantitativeAttribute__unit = Slot(uri=QUDT.unit, name="quantitativeAttribute__unit", curie=QUDT.curie('unit'),
                   model_uri=DC_MSE.quantitativeAttribute__unit, domain=None, range=Optional[Union[str, DefinedTermId]])

slots.ProcessStepMixin_used_machine = Slot(uri=PROV.wasAssociatedWith, name="ProcessStepMixin_used_machine", curie=PROV.curie('wasAssociatedWith'),
                   model_uri=DC_MSE.ProcessStepMixin_used_machine, domain=None, range=Optional[Union[Union[str, MachineId], list[Union[str, MachineId]]]])

slots.ProcessStepMixin_used_tool = Slot(uri=PROV.wasAssociatedWith, name="ProcessStepMixin_used_tool", curie=PROV.curie('wasAssociatedWith'),
                   model_uri=DC_MSE.ProcessStepMixin_used_tool, domain=None, range=Optional[Union[Union[str, ToolId], list[Union[str, ToolId]]]])

slots.TemplateMixin_id = Slot(uri=DCATAP_PLUS.id, name="TemplateMixin_id", curie=DCATAP_PLUS.curie('id'),
                   model_uri=DC_MSE.TemplateMixin_id, domain=None, range=Union[str, TemplateMixinId])

slots.TemplateMixin_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="TemplateMixin_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DC_MSE.TemplateMixin_has_quantitative_attribute, domain=None, range=Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]])

slots.Machine_id = Slot(uri=DCATAP_PLUS.id, name="Machine_id", curie=DCATAP_PLUS.curie('id'),
                   model_uri=DC_MSE.Machine_id, domain=Machine, range=Union[str, MachineId])

slots.Machine_has_part = Slot(uri=DCTERMS.hasPart, name="Machine_has_part", curie=DCTERMS.curie('hasPart'),
                   model_uri=DC_MSE.Machine_has_part, domain=Machine, range=Optional[Union[Union[str, DeviceId], list[Union[str, DeviceId]]]])

slots.Machine_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="Machine_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DC_MSE.Machine_has_quantitative_attribute, domain=Machine, range=Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]])

slots.Tool_id = Slot(uri=DCATAP_PLUS.id, name="Tool_id", curie=DCATAP_PLUS.curie('id'),
                   model_uri=DC_MSE.Tool_id, domain=Tool, range=Union[str, ToolId])

slots.Tool_part_of = Slot(uri=DCTERMS.isPartOf, name="Tool_part_of", curie=DCTERMS.curie('isPartOf'),
                   model_uri=DC_MSE.Tool_part_of, domain=Tool, range=Optional[Union[Union[str, DeviceId], list[Union[str, DeviceId]]]])

slots.Tool_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="Tool_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DC_MSE.Tool_has_quantitative_attribute, domain=Tool, range=Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]])

slots.Procedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="Procedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DC_MSE.Procedure_based_on, domain=Procedure, range=Optional[Union[str, ProcedureId]])

slots.Procedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="Procedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DC_MSE.Procedure_previous_version, domain=Procedure, range=Optional[Union[str, ProcedureId]])

slots.WAAMProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="WAAMProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DC_MSE.WAAMProcedure_based_on, domain=WAAMProcedure, range=Optional[Union[str, WAAMProcedureId]])

slots.TensileTestProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="TensileTestProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DC_MSE.TensileTestProcedure_based_on, domain=TensileTestProcedure, range=Optional[Union[str, TensileTestProcedureId]])

slots.DeviceConfiguration_based_on = Slot(uri=PROV.wasDerivedFrom, name="DeviceConfiguration_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DC_MSE.DeviceConfiguration_based_on, domain=DeviceConfiguration, range=Optional[Union[str, DeviceConfigurationId]])

slots.DeviceConfiguration_previous_version = Slot(uri=PROV.wasRevisionOf, name="DeviceConfiguration_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DC_MSE.DeviceConfiguration_previous_version, domain=DeviceConfiguration, range=Optional[Union[str, DeviceConfigurationId]])

slots.Material_id = Slot(uri=DCATAP_PLUS.id, name="Material_id", curie=DCATAP_PLUS.curie('id'),
                   model_uri=DC_MSE.Material_id, domain=Material, range=Union[str, MaterialId])

slots.Material_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="Material_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DC_MSE.Material_has_quantitative_attribute, domain=Material, range=Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]])

slots.Workpiece_id = Slot(uri=DCATAP_PLUS.id, name="Workpiece_id", curie=DCATAP_PLUS.curie('id'),
                   model_uri=DC_MSE.Workpiece_id, domain=Workpiece, range=Union[str, WorkpieceId])

slots.Workpiece_was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="Workpiece_was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DC_MSE.Workpiece_was_generated_by, domain=Workpiece, range=Optional[Union[str, list[str]]])

slots.Specimen_id = Slot(uri=DCATAP_PLUS.id, name="Specimen_id", curie=DCATAP_PLUS.curie('id'),
                   model_uri=DC_MSE.Specimen_id, domain=Specimen, range=Union[str, SpecimenId])

slots.Specimen_derived_from = Slot(uri=PROV.wasDerivedFrom, name="Specimen_derived_from", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DC_MSE.Specimen_derived_from, domain=Specimen, range=Optional[Union[str, EvaluatedEntityId]])

slots.Specimen_was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="Specimen_was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DC_MSE.Specimen_was_generated_by, domain=Specimen, range=Optional[Union[str, list[str]]])

slots.ManufacturingProcess_id = Slot(uri=DCATAP_PLUS.id, name="ManufacturingProcess_id", curie=DCATAP_PLUS.curie('id'),
                   model_uri=DC_MSE.ManufacturingProcess_id, domain=ManufacturingProcess, range=Union[str, ManufacturingProcessId])

slots.ManufacturingProcess_realized_plan = Slot(uri=PROV.used, name="ManufacturingProcess_realized_plan", curie=PROV.curie('used'),
                   model_uri=DC_MSE.ManufacturingProcess_realized_plan, domain=ManufacturingProcess, range=Optional[Union[dict, "Procedure"]])

slots.ManufacturingProcess_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="ManufacturingProcess_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DC_MSE.ManufacturingProcess_has_quantitative_attribute, domain=ManufacturingProcess, range=Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]])

slots.ManufacturingProcess_used_material = Slot(uri=PROV.used, name="ManufacturingProcess_used_material", curie=PROV.curie('used'),
                   model_uri=DC_MSE.ManufacturingProcess_used_material, domain=ManufacturingProcess, range=Optional[Union[Union[str, MaterialId], list[Union[str, MaterialId]]]])

slots.ManufacturingProcess_used_workpiece = Slot(uri=PROV.used, name="ManufacturingProcess_used_workpiece", curie=PROV.curie('used'),
                   model_uri=DC_MSE.ManufacturingProcess_used_workpiece, domain=ManufacturingProcess, range=Optional[Union[Union[str, EvaluatedEntityId], list[Union[str, EvaluatedEntityId]]]])

slots.ManufacturingProcess_generated_item = Slot(uri=PROV.generated, name="ManufacturingProcess_generated_item", curie=PROV.curie('generated'),
                   model_uri=DC_MSE.ManufacturingProcess_generated_item, domain=ManufacturingProcess, range=Optional[Union[Union[str, EvaluatedEntityId], list[Union[str, EvaluatedEntityId]]]])

slots.WAAMDeposition_realized_plan = Slot(uri=PROV.used, name="WAAMDeposition_realized_plan", curie=PROV.curie('used'),
                   model_uri=DC_MSE.WAAMDeposition_realized_plan, domain=WAAMDeposition, range=Optional[Union[dict, "WAAMProcedure"]])

slots.ProcessMonitoring_evaluated_activity = Slot(uri=PROV.wasInformedBy, name="ProcessMonitoring_evaluated_activity", curie=PROV.curie('wasInformedBy'),
                   model_uri=DC_MSE.ProcessMonitoring_evaluated_activity, domain=ProcessMonitoring, range=Optional[Union[dict[Union[str, ManufacturingProcessId], Union[dict, "ManufacturingProcess"]], list[Union[dict, "ManufacturingProcess"]]]])

slots.Characterization_evaluated_entity = Slot(uri=PROV.used, name="Characterization_evaluated_entity", curie=PROV.curie('used'),
                   model_uri=DC_MSE.Characterization_evaluated_entity, domain=Characterization, range=Optional[Union[dict[Union[str, EvaluatedEntityId], Union[dict, "EvaluatedEntity"]], list[Union[dict, "EvaluatedEntity"]]]])

slots.Characterization_realized_plan = Slot(uri=PROV.used, name="Characterization_realized_plan", curie=PROV.curie('used'),
                   model_uri=DC_MSE.Characterization_realized_plan, domain=Characterization, range=Optional[Union[dict, "Procedure"]])

slots.TensileTest_realized_plan = Slot(uri=PROV.used, name="TensileTest_realized_plan", curie=PROV.curie('used'),
                   model_uri=DC_MSE.TensileTest_realized_plan, domain=TensileTest, range=Optional[Union[dict, "TensileTestProcedure"]])

slots.ProcessMonitoringDataset_was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="ProcessMonitoringDataset_was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DC_MSE.ProcessMonitoringDataset_was_generated_by, domain=ProcessMonitoringDataset, range=Optional[Union[dict[Union[str, ProcessMonitoringId], Union[dict, ProcessMonitoring]], list[Union[dict, ProcessMonitoring]]]])

slots.ProcessMonitoringDataset_is_about_activity = Slot(uri=DCTERMS.subject, name="ProcessMonitoringDataset_is_about_activity", curie=DCTERMS.curie('subject'),
                   model_uri=DC_MSE.ProcessMonitoringDataset_is_about_activity, domain=ProcessMonitoringDataset, range=Optional[Union[dict[Union[str, ManufacturingProcessId], Union[dict, "ManufacturingProcess"]], list[Union[dict, "ManufacturingProcess"]]]])

slots.CharacterizationDataset_was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="CharacterizationDataset_was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DC_MSE.CharacterizationDataset_was_generated_by, domain=CharacterizationDataset, range=Optional[Union[dict[Union[str, CharacterizationId], Union[dict, Characterization]], list[Union[dict, Characterization]]]])

slots.CharacterizationDataset_is_about_entity = Slot(uri=DCTERMS.subject, name="CharacterizationDataset_is_about_entity", curie=DCTERMS.curie('subject'),
                   model_uri=DC_MSE.CharacterizationDataset_is_about_entity, domain=CharacterizationDataset, range=Optional[Union[dict[Union[str, EvaluatedEntityId], Union[dict, "EvaluatedEntity"]], list[Union[dict, "EvaluatedEntity"]]]])

slots.Activity_title = Slot(uri=DCTERMS.title, name="Activity_title", curie=DCTERMS.curie('title'),
                   model_uri=DC_MSE.Activity_title, domain=Activity, range=Optional[Union[str, list[str]]])

slots.Activity_description = Slot(uri=DCTERMS.description, name="Activity_description", curie=DCTERMS.curie('description'),
                   model_uri=DC_MSE.Activity_description, domain=Activity, range=Optional[Union[str, list[str]]])

slots.Activity_has_part = Slot(uri=DCTERMS.hasPart, name="Activity_has_part", curie=DCTERMS.curie('hasPart'),
                   model_uri=DC_MSE.Activity_has_part, domain=Activity, range=Optional[Union[dict[Union[str, ActivityId], Union[dict, "Activity"]], list[Union[dict, "Activity"]]]])

slots.Activity_part_of = Slot(uri=DCTERMS.isPartOf, name="Activity_part_of", curie=DCTERMS.curie('isPartOf'),
                   model_uri=DC_MSE.Activity_part_of, domain=Activity, range=Optional[Union[dict[Union[str, ActivityId], Union[dict, "Activity"]], list[Union[dict, "Activity"]]]])

slots.Activity_other_identifier = Slot(uri=ADMS.identifier, name="Activity_other_identifier", curie=ADMS.curie('identifier'),
                   model_uri=DC_MSE.Activity_other_identifier, domain=Activity, range=Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]])

slots.Activity_has_qualitative_attribute = Slot(uri=DCTERMS.relation, name="Activity_has_qualitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DC_MSE.Activity_has_qualitative_attribute, domain=Activity, range=Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]])

slots.Activity_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="Activity_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DC_MSE.Activity_has_quantitative_attribute, domain=Activity, range=Optional[Union[Union[dict, "QuantitativeAttribute"], list[Union[dict, "QuantitativeAttribute"]]]])

slots.Activity_had_input_entity = Slot(uri=PROV.used, name="Activity_had_input_entity", curie=PROV.curie('used'),
                   model_uri=DC_MSE.Activity_had_input_entity, domain=Activity, range=Optional[Union[dict[Union[str, EntityId], Union[dict, "Entity"]], list[Union[dict, "Entity"]]]])

slots.Activity_had_output_entity = Slot(uri=PROV.generated, name="Activity_had_output_entity", curie=PROV.curie('generated'),
                   model_uri=DC_MSE.Activity_had_output_entity, domain=Activity, range=Optional[Union[dict[Union[str, EntityId], Union[dict, "Entity"]], list[Union[dict, "Entity"]]]])

slots.Activity_had_input_activity = Slot(uri=PROV.wasInformedBy, name="Activity_had_input_activity", curie=PROV.curie('wasInformedBy'),
                   model_uri=DC_MSE.Activity_had_input_activity, domain=Activity, range=Optional[Union[dict[Union[str, ActivityId], Union[dict, "Activity"]], list[Union[dict, "Activity"]]]])

slots.Activity_carried_out_by = Slot(uri=PROV.wasAssociatedWith, name="Activity_carried_out_by", curie=PROV.curie('wasAssociatedWith'),
                   model_uri=DC_MSE.Activity_carried_out_by, domain=Activity, range=Optional[Union[dict[Union[str, AgenticEntityId], Union[dict, "AgenticEntity"]], list[Union[dict, "AgenticEntity"]]]])

slots.Agent_name = Slot(uri=FOAF.name, name="Agent_name", curie=FOAF.curie('name'),
                   model_uri=DC_MSE.Agent_name, domain=Agent, range=Union[str, list[str]])

slots.Agent_type = Slot(uri=DCTERMS.type, name="Agent_type", curie=DCTERMS.curie('type'),
                   model_uri=DC_MSE.Agent_type, domain=Agent, range=Optional[Union[dict, "Concept"]])

slots.AgenticEntity_has_part = Slot(uri=DCTERMS.hasPart, name="AgenticEntity_has_part", curie=DCTERMS.curie('hasPart'),
                   model_uri=DC_MSE.AgenticEntity_has_part, domain=AgenticEntity, range=Optional[Union[dict[Union[str, AgenticEntityId], Union[dict, "AgenticEntity"]], list[Union[dict, "AgenticEntity"]]]])

slots.AgenticEntity_part_of = Slot(uri=DCTERMS.isPartOf, name="AgenticEntity_part_of", curie=DCTERMS.curie('isPartOf'),
                   model_uri=DC_MSE.AgenticEntity_part_of, domain=AgenticEntity, range=Optional[Union[dict[Union[str, AgenticEntityId], Union[dict, "AgenticEntity"]], list[Union[dict, "AgenticEntity"]]]])

slots.AgenticEntity_other_identifier = Slot(uri=ADMS.identifier, name="AgenticEntity_other_identifier", curie=ADMS.curie('identifier'),
                   model_uri=DC_MSE.AgenticEntity_other_identifier, domain=AgenticEntity, range=Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]])

slots.AnalysisDataset_was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="AnalysisDataset_was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DC_MSE.AnalysisDataset_was_generated_by, domain=AnalysisDataset, range=Optional[Union[dict[Union[str, DataAnalysisId], Union[dict, DataAnalysis]], list[Union[dict, DataAnalysis]]]])

slots.AnalysisSourceData_was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="AnalysisSourceData_was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DC_MSE.AnalysisSourceData_was_generated_by, domain=AnalysisSourceData, range=Optional[Union[dict[Union[str, DataGeneratingActivityId], Union[dict, DataGeneratingActivity]], list[Union[dict, DataGeneratingActivity]]]])

slots.Catalogue_applicable_legislation = Slot(uri=DCATAP.applicableLegislation, name="Catalogue_applicable_legislation", curie=DCATAP.curie('applicableLegislation'),
                   model_uri=DC_MSE.Catalogue_applicable_legislation, domain=Catalogue, range=Optional[Union[dict[Union[str, LegalResourceId], Union[dict, "LegalResource"]], list[Union[dict, "LegalResource"]]]])

slots.Catalogue_catalogue = Slot(uri=DCAT.catalog, name="Catalogue_catalogue", curie=DCAT.curie('catalog'),
                   model_uri=DC_MSE.Catalogue_catalogue, domain=Catalogue, range=Optional[Union[Union[dict, "Catalogue"], list[Union[dict, "Catalogue"]]]])

slots.Catalogue_creator = Slot(uri=DCTERMS.creator, name="Catalogue_creator", curie=DCTERMS.curie('creator'),
                   model_uri=DC_MSE.Catalogue_creator, domain=Catalogue, range=Optional[Union[dict, Agent]])

slots.Catalogue_description = Slot(uri=DCTERMS.description, name="Catalogue_description", curie=DCTERMS.curie('description'),
                   model_uri=DC_MSE.Catalogue_description, domain=Catalogue, range=Union[str, list[str]])

slots.Catalogue_geographical_coverage = Slot(uri=DCTERMS.spatial, name="Catalogue_geographical_coverage", curie=DCTERMS.curie('spatial'),
                   model_uri=DC_MSE.Catalogue_geographical_coverage, domain=Catalogue, range=Optional[Union[Union[dict, "Location"], list[Union[dict, "Location"]]]])

slots.Catalogue_has_dataset = Slot(uri=DCAT.dataset, name="Catalogue_has_dataset", curie=DCAT.curie('dataset'),
                   model_uri=DC_MSE.Catalogue_has_dataset, domain=Catalogue, range=Optional[Union[dict[Union[str, DatasetId], Union[dict, "Dataset"]], list[Union[dict, "Dataset"]]]])

slots.Catalogue_has_part = Slot(uri=DCTERMS.hasPart, name="Catalogue_has_part", curie=DCTERMS.curie('hasPart'),
                   model_uri=DC_MSE.Catalogue_has_part, domain=Catalogue, range=Optional[Union[Union[dict, "Catalogue"], list[Union[dict, "Catalogue"]]]])

slots.Catalogue_homepage = Slot(uri=FOAF.homepage, name="Catalogue_homepage", curie=FOAF.curie('homepage'),
                   model_uri=DC_MSE.Catalogue_homepage, domain=Catalogue, range=Optional[Union[dict, "Document"]])

slots.Catalogue_language = Slot(uri=DCTERMS.language, name="Catalogue_language", curie=DCTERMS.curie('language'),
                   model_uri=DC_MSE.Catalogue_language, domain=Catalogue, range=Optional[Union[Union[dict, "LinguisticSystem"], list[Union[dict, "LinguisticSystem"]]]])

slots.Catalogue_licence = Slot(uri=DCTERMS.license, name="Catalogue_licence", curie=DCTERMS.curie('license'),
                   model_uri=DC_MSE.Catalogue_licence, domain=Catalogue, range=Optional[Union[dict, "LicenseDocument"]])

slots.Catalogue_modification_date = Slot(uri=DCTERMS.modified, name="Catalogue_modification_date", curie=DCTERMS.curie('modified'),
                   model_uri=DC_MSE.Catalogue_modification_date, domain=Catalogue, range=Optional[Union[str, XSDDate]])

slots.Catalogue_publisher = Slot(uri=DCTERMS.publisher, name="Catalogue_publisher", curie=DCTERMS.curie('publisher'),
                   model_uri=DC_MSE.Catalogue_publisher, domain=Catalogue, range=Union[dict, Agent])

slots.Catalogue_record = Slot(uri=DCAT.record, name="Catalogue_record", curie=DCAT.curie('record'),
                   model_uri=DC_MSE.Catalogue_record, domain=Catalogue, range=Optional[Union[Union[dict, "CatalogueRecord"], list[Union[dict, "CatalogueRecord"]]]])

slots.Catalogue_release_date = Slot(uri=DCTERMS.issued, name="Catalogue_release_date", curie=DCTERMS.curie('issued'),
                   model_uri=DC_MSE.Catalogue_release_date, domain=Catalogue, range=Optional[Union[str, XSDDate]])

slots.Catalogue_rights = Slot(uri=DCTERMS.rights, name="Catalogue_rights", curie=DCTERMS.curie('rights'),
                   model_uri=DC_MSE.Catalogue_rights, domain=Catalogue, range=Optional[Union[dict, "RightsStatement"]])

slots.Catalogue_service = Slot(uri=DCAT.service, name="Catalogue_service", curie=DCAT.curie('service'),
                   model_uri=DC_MSE.Catalogue_service, domain=Catalogue, range=Optional[Union[Union[dict, "DataService"], list[Union[dict, "DataService"]]]])

slots.Catalogue_temporal_coverage = Slot(uri=DCTERMS.temporal, name="Catalogue_temporal_coverage", curie=DCTERMS.curie('temporal'),
                   model_uri=DC_MSE.Catalogue_temporal_coverage, domain=Catalogue, range=Optional[Union[Union[dict, "PeriodOfTime"], list[Union[dict, "PeriodOfTime"]]]])

slots.Catalogue_themes = Slot(uri=DCAT.themeTaxonomy, name="Catalogue_themes", curie=DCAT.curie('themeTaxonomy'),
                   model_uri=DC_MSE.Catalogue_themes, domain=Catalogue, range=Optional[Union[Union[dict, "ConceptScheme"], list[Union[dict, "ConceptScheme"]]]])

slots.Catalogue_title = Slot(uri=DCTERMS.title, name="Catalogue_title", curie=DCTERMS.curie('title'),
                   model_uri=DC_MSE.Catalogue_title, domain=Catalogue, range=Union[str, list[str]])

slots.CatalogueRecord_application_profile = Slot(uri=DCTERMS.conformsTo, name="CatalogueRecord_application_profile", curie=DCTERMS.curie('conformsTo'),
                   model_uri=DC_MSE.CatalogueRecord_application_profile, domain=CatalogueRecord, range=Optional[Union[Union[dict, "Standard"], list[Union[dict, "Standard"]]]])

slots.CatalogueRecord_change_type = Slot(uri=ADMS.status, name="CatalogueRecord_change_type", curie=ADMS.curie('status'),
                   model_uri=DC_MSE.CatalogueRecord_change_type, domain=CatalogueRecord, range=Optional[Union[dict, "Concept"]])

slots.CatalogueRecord_description = Slot(uri=DCTERMS.description, name="CatalogueRecord_description", curie=DCTERMS.curie('description'),
                   model_uri=DC_MSE.CatalogueRecord_description, domain=CatalogueRecord, range=Optional[Union[str, list[str]]])

slots.CatalogueRecord_language = Slot(uri=DCTERMS.language, name="CatalogueRecord_language", curie=DCTERMS.curie('language'),
                   model_uri=DC_MSE.CatalogueRecord_language, domain=CatalogueRecord, range=Optional[Union[Union[dict, "LinguisticSystem"], list[Union[dict, "LinguisticSystem"]]]])

slots.CatalogueRecord_listing_date = Slot(uri=DCTERMS.issued, name="CatalogueRecord_listing_date", curie=DCTERMS.curie('issued'),
                   model_uri=DC_MSE.CatalogueRecord_listing_date, domain=CatalogueRecord, range=Optional[Union[str, XSDDate]])

slots.CatalogueRecord_modification_date = Slot(uri=DCTERMS.modified, name="CatalogueRecord_modification_date", curie=DCTERMS.curie('modified'),
                   model_uri=DC_MSE.CatalogueRecord_modification_date, domain=CatalogueRecord, range=Union[str, XSDDate])

slots.CatalogueRecord_primary_topic = Slot(uri=FOAF.primaryTopic, name="CatalogueRecord_primary_topic", curie=FOAF.curie('primaryTopic'),
                   model_uri=DC_MSE.CatalogueRecord_primary_topic, domain=CatalogueRecord, range=Union[dict, Catalogue, str, DatasetId, "DatasetSeries", "DataService"])

slots.CatalogueRecord_source_metadata = Slot(uri=DCTERMS.source, name="CatalogueRecord_source_metadata", curie=DCTERMS.curie('source'),
                   model_uri=DC_MSE.CatalogueRecord_source_metadata, domain=CatalogueRecord, range=Optional[Union[dict, "CatalogueRecord"]])

slots.CatalogueRecord_title = Slot(uri=DCTERMS.title, name="CatalogueRecord_title", curie=DCTERMS.curie('title'),
                   model_uri=DC_MSE.CatalogueRecord_title, domain=CatalogueRecord, range=Optional[Union[str, list[str]]])

slots.Checksum_algorithm = Slot(uri=SPDX.algorithm, name="Checksum_algorithm", curie=SPDX.curie('algorithm'),
                   model_uri=DC_MSE.Checksum_algorithm, domain=Checksum, range=Union[dict, "ChecksumAlgorithm"])

slots.Checksum_checksum_value = Slot(uri=SPDX.checksumValue, name="Checksum_checksum_value", curie=SPDX.curie('checksumValue'),
                   model_uri=DC_MSE.Checksum_checksum_value, domain=Checksum, range=Union[str, HexBinary])

slots.ClassifierMixin_type = Slot(uri=DCTERMS.type, name="ClassifierMixin_type", curie=DCTERMS.curie('type'),
                   model_uri=DC_MSE.ClassifierMixin_type, domain=None, range=Optional[Union[dict, "DefinedTerm"]])

slots.Concept_preferred_label = Slot(uri=SKOS.prefLabel, name="Concept_preferred_label", curie=SKOS.curie('prefLabel'),
                   model_uri=DC_MSE.Concept_preferred_label, domain=Concept, range=Union[str, list[str]])

slots.ConceptScheme_title = Slot(uri=DCTERMS.title, name="ConceptScheme_title", curie=DCTERMS.curie('title'),
                   model_uri=DC_MSE.ConceptScheme_title, domain=ConceptScheme, range=Union[str, list[str]])

slots.DataAnalysis_evaluated_entity = Slot(uri=PROV.used, name="DataAnalysis_evaluated_entity", curie=PROV.curie('used'),
                   model_uri=DC_MSE.DataAnalysis_evaluated_entity, domain=DataAnalysis, range=Optional[Union[dict[Union[str, AnalysisSourceDataId], Union[dict, "AnalysisSourceData"]], list[Union[dict, "AnalysisSourceData"]]]])

slots.DataService_access_rights = Slot(uri=DCTERMS.accessRights, name="DataService_access_rights", curie=DCTERMS.curie('accessRights'),
                   model_uri=DC_MSE.DataService_access_rights, domain=DataService, range=Optional[Union[dict, "RightsStatement"]])

slots.DataService_applicable_legislation = Slot(uri=DCATAP.applicableLegislation, name="DataService_applicable_legislation", curie=DCATAP.curie('applicableLegislation'),
                   model_uri=DC_MSE.DataService_applicable_legislation, domain=DataService, range=Optional[Union[dict[Union[str, LegalResourceId], Union[dict, "LegalResource"]], list[Union[dict, "LegalResource"]]]])

slots.DataService_conforms_to = Slot(uri=DCTERMS.conformsTo, name="DataService_conforms_to", curie=DCTERMS.curie('conformsTo'),
                   model_uri=DC_MSE.DataService_conforms_to, domain=DataService, range=Optional[Union[Union[dict, "Standard"], list[Union[dict, "Standard"]]]])

slots.DataService_contact_point = Slot(uri=DCAT.contactPoint, name="DataService_contact_point", curie=DCAT.curie('contactPoint'),
                   model_uri=DC_MSE.DataService_contact_point, domain=DataService, range=Optional[Union[Union[dict, "Kind"], list[Union[dict, "Kind"]]]])

slots.DataService_description = Slot(uri=DCTERMS.description, name="DataService_description", curie=DCTERMS.curie('description'),
                   model_uri=DC_MSE.DataService_description, domain=DataService, range=Optional[Union[str, list[str]]])

slots.DataService_documentation = Slot(uri=FOAF.page, name="DataService_documentation", curie=FOAF.curie('page'),
                   model_uri=DC_MSE.DataService_documentation, domain=DataService, range=Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]])

slots.DataService_endpoint_URL = Slot(uri=DCAT.endpointURL, name="DataService_endpoint_URL", curie=DCAT.curie('endpointURL'),
                   model_uri=DC_MSE.DataService_endpoint_URL, domain=DataService, range=Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]])

slots.DataService_endpoint_description = Slot(uri=DCAT.endpointDescription, name="DataService_endpoint_description", curie=DCAT.curie('endpointDescription'),
                   model_uri=DC_MSE.DataService_endpoint_description, domain=DataService, range=Optional[Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]]])

slots.DataService_format = Slot(uri=DCTERMS.format, name="DataService_format", curie=DCTERMS.curie('format'),
                   model_uri=DC_MSE.DataService_format, domain=DataService, range=Optional[Union[Union[dict, "MediaTypeOrExtent"], list[Union[dict, "MediaTypeOrExtent"]]]])

slots.DataService_keyword = Slot(uri=DCAT.keyword, name="DataService_keyword", curie=DCAT.curie('keyword'),
                   model_uri=DC_MSE.DataService_keyword, domain=DataService, range=Optional[Union[str, list[str]]])

slots.DataService_landing_page = Slot(uri=DCAT.landingPage, name="DataService_landing_page", curie=DCAT.curie('landingPage'),
                   model_uri=DC_MSE.DataService_landing_page, domain=DataService, range=Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]])

slots.DataService_licence = Slot(uri=DCTERMS.license, name="DataService_licence", curie=DCTERMS.curie('license'),
                   model_uri=DC_MSE.DataService_licence, domain=DataService, range=Optional[Union[dict, "LicenseDocument"]])

slots.DataService_publisher = Slot(uri=DCTERMS.publisher, name="DataService_publisher", curie=DCTERMS.curie('publisher'),
                   model_uri=DC_MSE.DataService_publisher, domain=DataService, range=Optional[Union[dict, Agent]])

slots.DataService_serves_dataset = Slot(uri=DCAT.servesDataset, name="DataService_serves_dataset", curie=DCAT.curie('servesDataset'),
                   model_uri=DC_MSE.DataService_serves_dataset, domain=DataService, range=Optional[Union[dict[Union[str, DatasetId], Union[dict, "Dataset"]], list[Union[dict, "Dataset"]]]])

slots.DataService_theme = Slot(uri=DCAT.theme, name="DataService_theme", curie=DCAT.curie('theme'),
                   model_uri=DC_MSE.DataService_theme, domain=DataService, range=Optional[Union[Union[dict, "Concept"], list[Union[dict, "Concept"]]]])

slots.DataService_title = Slot(uri=DCTERMS.title, name="DataService_title", curie=DCTERMS.curie('title'),
                   model_uri=DC_MSE.DataService_title, domain=DataService, range=Union[str, list[str]])

slots.Dataset_access_rights = Slot(uri=DCTERMS.accessRights, name="Dataset_access_rights", curie=DCTERMS.curie('accessRights'),
                   model_uri=DC_MSE.Dataset_access_rights, domain=Dataset, range=Optional[Union[dict, "RightsStatement"]])

slots.Dataset_applicable_legislation = Slot(uri=DCATAP.applicableLegislation, name="Dataset_applicable_legislation", curie=DCATAP.curie('applicableLegislation'),
                   model_uri=DC_MSE.Dataset_applicable_legislation, domain=Dataset, range=Optional[Union[dict[Union[str, LegalResourceId], Union[dict, "LegalResource"]], list[Union[dict, "LegalResource"]]]])

slots.Dataset_conforms_to = Slot(uri=DCTERMS.conformsTo, name="Dataset_conforms_to", curie=DCTERMS.curie('conformsTo'),
                   model_uri=DC_MSE.Dataset_conforms_to, domain=Dataset, range=Optional[Union[Union[dict, "Standard"], list[Union[dict, "Standard"]]]])

slots.Dataset_contact_point = Slot(uri=DCAT.contactPoint, name="Dataset_contact_point", curie=DCAT.curie('contactPoint'),
                   model_uri=DC_MSE.Dataset_contact_point, domain=Dataset, range=Optional[Union[Union[dict, "Kind"], list[Union[dict, "Kind"]]]])

slots.Dataset_creator = Slot(uri=DCTERMS.creator, name="Dataset_creator", curie=DCTERMS.curie('creator'),
                   model_uri=DC_MSE.Dataset_creator, domain=Dataset, range=Optional[Union[Union[dict, Agent], list[Union[dict, Agent]]]])

slots.Dataset_dataset_distribution = Slot(uri=DCAT.distribution, name="Dataset_dataset_distribution", curie=DCAT.curie('distribution'),
                   model_uri=DC_MSE.Dataset_dataset_distribution, domain=Dataset, range=Optional[Union[Union[dict, "Distribution"], list[Union[dict, "Distribution"]]]])

slots.Dataset_description = Slot(uri=DCTERMS.description, name="Dataset_description", curie=DCTERMS.curie('description'),
                   model_uri=DC_MSE.Dataset_description, domain=Dataset, range=Union[str, list[str]])

slots.Dataset_documentation = Slot(uri=FOAF.page, name="Dataset_documentation", curie=FOAF.curie('page'),
                   model_uri=DC_MSE.Dataset_documentation, domain=Dataset, range=Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]])

slots.Dataset_frequency = Slot(uri=DCTERMS.accrualPeriodicity, name="Dataset_frequency", curie=DCTERMS.curie('accrualPeriodicity'),
                   model_uri=DC_MSE.Dataset_frequency, domain=Dataset, range=Optional[Union[dict, "Frequency"]])

slots.Dataset_geographical_coverage = Slot(uri=DCTERMS.spatial, name="Dataset_geographical_coverage", curie=DCTERMS.curie('spatial'),
                   model_uri=DC_MSE.Dataset_geographical_coverage, domain=Dataset, range=Optional[Union[Union[dict, "Location"], list[Union[dict, "Location"]]]])

slots.Dataset_has_version = Slot(uri=DCAT.hasVersion, name="Dataset_has_version", curie=DCAT.curie('hasVersion'),
                   model_uri=DC_MSE.Dataset_has_version, domain=Dataset, range=Optional[Union[dict[Union[str, DatasetId], Union[dict, "Dataset"]], list[Union[dict, "Dataset"]]]])

slots.Dataset_identifier = Slot(uri=DCTERMS.identifier, name="Dataset_identifier", curie=DCTERMS.curie('identifier'),
                   model_uri=DC_MSE.Dataset_identifier, domain=Dataset, range=Optional[Union[str, list[str]]])

slots.Dataset_in_series = Slot(uri=DCAT.inSeries, name="Dataset_in_series", curie=DCAT.curie('inSeries'),
                   model_uri=DC_MSE.Dataset_in_series, domain=Dataset, range=Optional[Union[Union[dict, "DatasetSeries"], list[Union[dict, "DatasetSeries"]]]])

slots.Dataset_is_referenced_by = Slot(uri=DCTERMS.isReferencedBy, name="Dataset_is_referenced_by", curie=DCTERMS.curie('isReferencedBy'),
                   model_uri=DC_MSE.Dataset_is_referenced_by, domain=Dataset, range=Optional[Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]]])

slots.Dataset_keyword = Slot(uri=DCAT.keyword, name="Dataset_keyword", curie=DCAT.curie('keyword'),
                   model_uri=DC_MSE.Dataset_keyword, domain=Dataset, range=Optional[Union[str, list[str]]])

slots.Dataset_landing_page = Slot(uri=DCAT.landingPage, name="Dataset_landing_page", curie=DCAT.curie('landingPage'),
                   model_uri=DC_MSE.Dataset_landing_page, domain=Dataset, range=Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]])

slots.Dataset_language = Slot(uri=DCTERMS.language, name="Dataset_language", curie=DCTERMS.curie('language'),
                   model_uri=DC_MSE.Dataset_language, domain=Dataset, range=Optional[Union[Union[dict, "LinguisticSystem"], list[Union[dict, "LinguisticSystem"]]]])

slots.Dataset_modification_date = Slot(uri=DCTERMS.modified, name="Dataset_modification_date", curie=DCTERMS.curie('modified'),
                   model_uri=DC_MSE.Dataset_modification_date, domain=Dataset, range=Optional[Union[str, XSDDate]])

slots.Dataset_other_identifier = Slot(uri=ADMS.identifier, name="Dataset_other_identifier", curie=ADMS.curie('identifier'),
                   model_uri=DC_MSE.Dataset_other_identifier, domain=Dataset, range=Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]])

slots.Dataset_provenance = Slot(uri=DCTERMS.provenance, name="Dataset_provenance", curie=DCTERMS.curie('provenance'),
                   model_uri=DC_MSE.Dataset_provenance, domain=Dataset, range=Optional[Union[Union[dict, "ProvenanceStatement"], list[Union[dict, "ProvenanceStatement"]]]])

slots.Dataset_publisher = Slot(uri=DCTERMS.publisher, name="Dataset_publisher", curie=DCTERMS.curie('publisher'),
                   model_uri=DC_MSE.Dataset_publisher, domain=Dataset, range=Optional[Union[dict, Agent]])

slots.Dataset_qualified_attribution = Slot(uri=PROV.qualifiedAttribution, name="Dataset_qualified_attribution", curie=PROV.curie('qualifiedAttribution'),
                   model_uri=DC_MSE.Dataset_qualified_attribution, domain=Dataset, range=Optional[Union[Union[dict, "Attribution"], list[Union[dict, "Attribution"]]]])

slots.Dataset_qualified_relation = Slot(uri=DCAT.qualifiedRelation, name="Dataset_qualified_relation", curie=DCAT.curie('qualifiedRelation'),
                   model_uri=DC_MSE.Dataset_qualified_relation, domain=Dataset, range=Optional[Union[Union[dict, "Relationship"], list[Union[dict, "Relationship"]]]])

slots.Dataset_related_resource = Slot(uri=DCTERMS.relation, name="Dataset_related_resource", curie=DCTERMS.curie('relation'),
                   model_uri=DC_MSE.Dataset_related_resource, domain=Dataset, range=Optional[Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]]])

slots.Dataset_release_date = Slot(uri=DCTERMS.issued, name="Dataset_release_date", curie=DCTERMS.curie('issued'),
                   model_uri=DC_MSE.Dataset_release_date, domain=Dataset, range=Optional[Union[str, XSDDate]])

slots.Dataset_sample = Slot(uri=ADMS.sample, name="Dataset_sample", curie=ADMS.curie('sample'),
                   model_uri=DC_MSE.Dataset_sample, domain=Dataset, range=Optional[Union[Union[dict, "Distribution"], list[Union[dict, "Distribution"]]]])

slots.Dataset_source = Slot(uri=DCTERMS.source, name="Dataset_source", curie=DCTERMS.curie('source'),
                   model_uri=DC_MSE.Dataset_source, domain=Dataset, range=Optional[Union[dict[Union[str, DatasetId], Union[dict, "Dataset"]], list[Union[dict, "Dataset"]]]])

slots.Dataset_spatial_resolution = Slot(uri=DCAT.spatialResolutionInMeters, name="Dataset_spatial_resolution", curie=DCAT.curie('spatialResolutionInMeters'),
                   model_uri=DC_MSE.Dataset_spatial_resolution, domain=Dataset, range=Optional[Decimal])

slots.Dataset_temporal_coverage = Slot(uri=DCTERMS.temporal, name="Dataset_temporal_coverage", curie=DCTERMS.curie('temporal'),
                   model_uri=DC_MSE.Dataset_temporal_coverage, domain=Dataset, range=Optional[Union[Union[dict, "PeriodOfTime"], list[Union[dict, "PeriodOfTime"]]]])

slots.Dataset_temporal_resolution = Slot(uri=DCAT.temporalResolution, name="Dataset_temporal_resolution", curie=DCAT.curie('temporalResolution'),
                   model_uri=DC_MSE.Dataset_temporal_resolution, domain=Dataset, range=Optional[Union[str, Duration]])

slots.Dataset_theme = Slot(uri=DCAT.theme, name="Dataset_theme", curie=DCAT.curie('theme'),
                   model_uri=DC_MSE.Dataset_theme, domain=Dataset, range=Optional[Union[Union[dict, "Concept"], list[Union[dict, "Concept"]]]])

slots.Dataset_title = Slot(uri=DCTERMS.title, name="Dataset_title", curie=DCTERMS.curie('title'),
                   model_uri=DC_MSE.Dataset_title, domain=Dataset, range=Union[str, list[str]])

slots.Dataset_type = Slot(uri=DCTERMS.type, name="Dataset_type", curie=DCTERMS.curie('type'),
                   model_uri=DC_MSE.Dataset_type, domain=Dataset, range=Optional[Union[Union[dict, "Concept"], list[Union[dict, "Concept"]]]])

slots.Dataset_version = Slot(uri=DCAT.version, name="Dataset_version", curie=DCAT.curie('version'),
                   model_uri=DC_MSE.Dataset_version, domain=Dataset, range=Optional[str])

slots.Dataset_version_notes = Slot(uri=ADMS.versionNotes, name="Dataset_version_notes", curie=ADMS.curie('versionNotes'),
                   model_uri=DC_MSE.Dataset_version_notes, domain=Dataset, range=Optional[Union[str, list[str]]])

slots.Dataset_was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="Dataset_was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DC_MSE.Dataset_was_generated_by, domain=Dataset, range=Union[dict[Union[str, DataGeneratingActivityId], Union[dict, DataGeneratingActivity]], list[Union[dict, DataGeneratingActivity]]])

slots.DatasetSeries_applicable_legislation = Slot(uri=DCATAP.applicableLegislation, name="DatasetSeries_applicable_legislation", curie=DCATAP.curie('applicableLegislation'),
                   model_uri=DC_MSE.DatasetSeries_applicable_legislation, domain=DatasetSeries, range=Optional[Union[dict[Union[str, LegalResourceId], Union[dict, "LegalResource"]], list[Union[dict, "LegalResource"]]]])

slots.DatasetSeries_contact_point = Slot(uri=DCAT.contactPoint, name="DatasetSeries_contact_point", curie=DCAT.curie('contactPoint'),
                   model_uri=DC_MSE.DatasetSeries_contact_point, domain=DatasetSeries, range=Optional[Union[Union[dict, "Kind"], list[Union[dict, "Kind"]]]])

slots.DatasetSeries_description = Slot(uri=DCTERMS.description, name="DatasetSeries_description", curie=DCTERMS.curie('description'),
                   model_uri=DC_MSE.DatasetSeries_description, domain=DatasetSeries, range=Union[str, list[str]])

slots.DatasetSeries_frequency = Slot(uri=DCTERMS.accrualPeriodicity, name="DatasetSeries_frequency", curie=DCTERMS.curie('accrualPeriodicity'),
                   model_uri=DC_MSE.DatasetSeries_frequency, domain=DatasetSeries, range=Optional[Union[dict, "Frequency"]])

slots.DatasetSeries_geographical_coverage = Slot(uri=DCTERMS.spatial, name="DatasetSeries_geographical_coverage", curie=DCTERMS.curie('spatial'),
                   model_uri=DC_MSE.DatasetSeries_geographical_coverage, domain=DatasetSeries, range=Optional[Union[Union[dict, "Location"], list[Union[dict, "Location"]]]])

slots.DatasetSeries_modification_date = Slot(uri=DCTERMS.modified, name="DatasetSeries_modification_date", curie=DCTERMS.curie('modified'),
                   model_uri=DC_MSE.DatasetSeries_modification_date, domain=DatasetSeries, range=Optional[Union[str, XSDDate]])

slots.DatasetSeries_publisher = Slot(uri=DCTERMS.publisher, name="DatasetSeries_publisher", curie=DCTERMS.curie('publisher'),
                   model_uri=DC_MSE.DatasetSeries_publisher, domain=DatasetSeries, range=Optional[Union[dict, Agent]])

slots.DatasetSeries_release_date = Slot(uri=DCTERMS.issued, name="DatasetSeries_release_date", curie=DCTERMS.curie('issued'),
                   model_uri=DC_MSE.DatasetSeries_release_date, domain=DatasetSeries, range=Optional[Union[str, XSDDate]])

slots.DatasetSeries_temporal_coverage = Slot(uri=DCTERMS.temporal, name="DatasetSeries_temporal_coverage", curie=DCTERMS.curie('temporal'),
                   model_uri=DC_MSE.DatasetSeries_temporal_coverage, domain=DatasetSeries, range=Optional[Union[Union[dict, "PeriodOfTime"], list[Union[dict, "PeriodOfTime"]]]])

slots.DatasetSeries_title = Slot(uri=DCTERMS.title, name="DatasetSeries_title", curie=DCTERMS.curie('title'),
                   model_uri=DC_MSE.DatasetSeries_title, domain=DatasetSeries, range=Union[str, list[str]])

slots.DefinedTerm_title = Slot(uri=SCHEMA.name, name="DefinedTerm_title", curie=SCHEMA.curie('name'),
                   model_uri=DC_MSE.DefinedTerm_title, domain=DefinedTerm, range=Optional[str])

slots.Device_has_part = Slot(uri=DCTERMS.hasPart, name="Device_has_part", curie=DCTERMS.curie('hasPart'),
                   model_uri=DC_MSE.Device_has_part, domain=Device, range=Optional[Union[dict[Union[str, DeviceId], Union[dict, "Device"]], list[Union[dict, "Device"]]]])

slots.Device_other_identifier = Slot(uri=ADMS.identifier, name="Device_other_identifier", curie=ADMS.curie('identifier'),
                   model_uri=DC_MSE.Device_other_identifier, domain=Device, range=Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]])

slots.Distribution_access_URL = Slot(uri=DCAT.accessURL, name="Distribution_access_URL", curie=DCAT.curie('accessURL'),
                   model_uri=DC_MSE.Distribution_access_URL, domain=Distribution, range=Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]])

slots.Distribution_access_service = Slot(uri=DCAT.accessService, name="Distribution_access_service", curie=DCAT.curie('accessService'),
                   model_uri=DC_MSE.Distribution_access_service, domain=Distribution, range=Optional[Union[Union[dict, DataService], list[Union[dict, DataService]]]])

slots.Distribution_applicable_legislation = Slot(uri=DCATAP.applicableLegislation, name="Distribution_applicable_legislation", curie=DCATAP.curie('applicableLegislation'),
                   model_uri=DC_MSE.Distribution_applicable_legislation, domain=Distribution, range=Optional[Union[dict[Union[str, LegalResourceId], Union[dict, "LegalResource"]], list[Union[dict, "LegalResource"]]]])

slots.Distribution_availability = Slot(uri=DCATAP.availability, name="Distribution_availability", curie=DCATAP.curie('availability'),
                   model_uri=DC_MSE.Distribution_availability, domain=Distribution, range=Optional[Union[dict, "Concept"]])

slots.Distribution_byte_size = Slot(uri=DCAT.byteSize, name="Distribution_byte_size", curie=DCAT.curie('byteSize'),
                   model_uri=DC_MSE.Distribution_byte_size, domain=Distribution, range=Optional[Union[int, NonNegativeInteger]])

slots.Distribution_checksum = Slot(uri=SPDX.checksum, name="Distribution_checksum", curie=SPDX.curie('checksum'),
                   model_uri=DC_MSE.Distribution_checksum, domain=Distribution, range=Optional[Union[dict, Checksum]])

slots.Distribution_compression_format = Slot(uri=DCAT.compressFormat, name="Distribution_compression_format", curie=DCAT.curie('compressFormat'),
                   model_uri=DC_MSE.Distribution_compression_format, domain=Distribution, range=Optional[Union[dict, "MediaType"]])

slots.Distribution_description = Slot(uri=DCTERMS.description, name="Distribution_description", curie=DCTERMS.curie('description'),
                   model_uri=DC_MSE.Distribution_description, domain=Distribution, range=Optional[Union[str, list[str]]])

slots.Distribution_documentation = Slot(uri=FOAF.page, name="Distribution_documentation", curie=FOAF.curie('page'),
                   model_uri=DC_MSE.Distribution_documentation, domain=Distribution, range=Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]])

slots.Distribution_download_URL = Slot(uri=DCAT.downloadURL, name="Distribution_download_URL", curie=DCAT.curie('downloadURL'),
                   model_uri=DC_MSE.Distribution_download_URL, domain=Distribution, range=Optional[Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]]])

slots.Distribution_format = Slot(uri=DCTERMS.format, name="Distribution_format", curie=DCTERMS.curie('format'),
                   model_uri=DC_MSE.Distribution_format, domain=Distribution, range=Optional[Union[dict, "MediaTypeOrExtent"]])

slots.Distribution_has_policy = Slot(uri=ODRL.hasPolicy, name="Distribution_has_policy", curie=ODRL.curie('hasPolicy'),
                   model_uri=DC_MSE.Distribution_has_policy, domain=Distribution, range=Optional[Union[dict, "Policy"]])

slots.Distribution_language = Slot(uri=DCTERMS.language, name="Distribution_language", curie=DCTERMS.curie('language'),
                   model_uri=DC_MSE.Distribution_language, domain=Distribution, range=Optional[Union[Union[dict, "LinguisticSystem"], list[Union[dict, "LinguisticSystem"]]]])

slots.Distribution_licence = Slot(uri=DCTERMS.license, name="Distribution_licence", curie=DCTERMS.curie('license'),
                   model_uri=DC_MSE.Distribution_licence, domain=Distribution, range=Optional[Union[dict, "LicenseDocument"]])

slots.Distribution_linked_schemas = Slot(uri=DCTERMS.conformsTo, name="Distribution_linked_schemas", curie=DCTERMS.curie('conformsTo'),
                   model_uri=DC_MSE.Distribution_linked_schemas, domain=Distribution, range=Optional[Union[Union[dict, "Standard"], list[Union[dict, "Standard"]]]])

slots.Distribution_media_type = Slot(uri=DCAT.mediaType, name="Distribution_media_type", curie=DCAT.curie('mediaType'),
                   model_uri=DC_MSE.Distribution_media_type, domain=Distribution, range=Optional[Union[dict, "MediaType"]])

slots.Distribution_modification_date = Slot(uri=DCTERMS.modified, name="Distribution_modification_date", curie=DCTERMS.curie('modified'),
                   model_uri=DC_MSE.Distribution_modification_date, domain=Distribution, range=Optional[Union[str, XSDDate]])

slots.Distribution_packaging_format = Slot(uri=DCAT.packageFormat, name="Distribution_packaging_format", curie=DCAT.curie('packageFormat'),
                   model_uri=DC_MSE.Distribution_packaging_format, domain=Distribution, range=Optional[Union[dict, "MediaType"]])

slots.Distribution_release_date = Slot(uri=DCTERMS.issued, name="Distribution_release_date", curie=DCTERMS.curie('issued'),
                   model_uri=DC_MSE.Distribution_release_date, domain=Distribution, range=Optional[Union[str, XSDDate]])

slots.Distribution_rights = Slot(uri=DCTERMS.rights, name="Distribution_rights", curie=DCTERMS.curie('rights'),
                   model_uri=DC_MSE.Distribution_rights, domain=Distribution, range=Optional[Union[dict, "RightsStatement"]])

slots.Distribution_spatial_resolution = Slot(uri=DCAT.spatialResolutionInMeters, name="Distribution_spatial_resolution", curie=DCAT.curie('spatialResolutionInMeters'),
                   model_uri=DC_MSE.Distribution_spatial_resolution, domain=Distribution, range=Optional[Decimal])

slots.Distribution_status = Slot(uri=ADMS.status, name="Distribution_status", curie=ADMS.curie('status'),
                   model_uri=DC_MSE.Distribution_status, domain=Distribution, range=Optional[Union[dict, "Concept"]])

slots.Distribution_temporal_resolution = Slot(uri=DCAT.temporalResolution, name="Distribution_temporal_resolution", curie=DCAT.curie('temporalResolution'),
                   model_uri=DC_MSE.Distribution_temporal_resolution, domain=Distribution, range=Optional[Union[str, Duration]])

slots.Distribution_title = Slot(uri=DCTERMS.title, name="Distribution_title", curie=DCTERMS.curie('title'),
                   model_uri=DC_MSE.Distribution_title, domain=Distribution, range=Optional[Union[str, list[str]]])

slots.Entity_title = Slot(uri=DCTERMS.title, name="Entity_title", curie=DCTERMS.curie('title'),
                   model_uri=DC_MSE.Entity_title, domain=Entity, range=Optional[Union[str, list[str]]])

slots.Entity_description = Slot(uri=DCTERMS.description, name="Entity_description", curie=DCTERMS.curie('description'),
                   model_uri=DC_MSE.Entity_description, domain=Entity, range=Optional[str])

slots.Entity_other_identifier = Slot(uri=ADMS.identifier, name="Entity_other_identifier", curie=ADMS.curie('identifier'),
                   model_uri=DC_MSE.Entity_other_identifier, domain=Entity, range=Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]])

slots.Entity_has_part = Slot(uri=DCTERMS.hasPart, name="Entity_has_part", curie=DCTERMS.curie('hasPart'),
                   model_uri=DC_MSE.Entity_has_part, domain=Entity, range=Optional[Union[dict[Union[str, EntityId], Union[dict, "Entity"]], list[Union[dict, "Entity"]]]])

slots.Entity_part_of = Slot(uri=DCTERMS.isPartOf, name="Entity_part_of", curie=DCTERMS.curie('isPartOf'),
                   model_uri=DC_MSE.Entity_part_of, domain=Entity, range=Optional[Union[dict[Union[str, EntityId], Union[dict, "Entity"]], list[Union[dict, "Entity"]]]])

slots.EvaluatedActivity_other_identifier = Slot(uri=ADMS.identifier, name="EvaluatedActivity_other_identifier", curie=ADMS.curie('identifier'),
                   model_uri=DC_MSE.EvaluatedActivity_other_identifier, domain=EvaluatedActivity, range=Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]])

slots.EvaluatedEntity_title = Slot(uri=DCTERMS.title, name="EvaluatedEntity_title", curie=DCTERMS.curie('title'),
                   model_uri=DC_MSE.EvaluatedEntity_title, domain=EvaluatedEntity, range=Optional[Union[str, list[str]]])

slots.EvaluatedEntity_description = Slot(uri=DCTERMS.description, name="EvaluatedEntity_description", curie=DCTERMS.curie('description'),
                   model_uri=DC_MSE.EvaluatedEntity_description, domain=EvaluatedEntity, range=Optional[str])

slots.EvaluatedEntity_was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="EvaluatedEntity_was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DC_MSE.EvaluatedEntity_was_generated_by, domain=EvaluatedEntity, range=Optional[Union[dict[Union[str, ActivityId], Union[dict, Activity]], list[Union[dict, Activity]]]])

slots.EvaluatedEntity_other_identifier = Slot(uri=ADMS.identifier, name="EvaluatedEntity_other_identifier", curie=ADMS.curie('identifier'),
                   model_uri=DC_MSE.EvaluatedEntity_other_identifier, domain=EvaluatedEntity, range=Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]])

slots.Identifier_notation = Slot(uri=SKOS.notation, name="Identifier_notation", curie=SKOS.curie('notation'),
                   model_uri=DC_MSE.Identifier_notation, domain=Identifier, range=str)

slots.LicenseDocument_type = Slot(uri=DCTERMS.type, name="LicenseDocument_type", curie=DCTERMS.curie('type'),
                   model_uri=DC_MSE.LicenseDocument_type, domain=LicenseDocument, range=Optional[Union[Union[dict, Concept], list[Union[dict, Concept]]]])

slots.Location_bbox = Slot(uri=DCAT.bbox, name="Location_bbox", curie=DCAT.curie('bbox'),
                   model_uri=DC_MSE.Location_bbox, domain=Location, range=Optional[str])

slots.Location_centroid = Slot(uri=DCAT.centroid, name="Location_centroid", curie=DCAT.curie('centroid'),
                   model_uri=DC_MSE.Location_centroid, domain=Location, range=Optional[str])

slots.Location_geometry = Slot(uri=LOCN.geometry, name="Location_geometry", curie=LOCN.curie('geometry'),
                   model_uri=DC_MSE.Location_geometry, domain=Location, range=Optional[Union[dict, "Geometry"]])

slots.PeriodOfTime_beginning = Slot(uri=TIME.hasBeginning, name="PeriodOfTime_beginning", curie=TIME.curie('hasBeginning'),
                   model_uri=DC_MSE.PeriodOfTime_beginning, domain=PeriodOfTime, range=Optional[Union[dict, "TimeInstant"]])

slots.PeriodOfTime_end = Slot(uri=TIME.hasEnd, name="PeriodOfTime_end", curie=TIME.curie('hasEnd'),
                   model_uri=DC_MSE.PeriodOfTime_end, domain=PeriodOfTime, range=Optional[Union[dict, "TimeInstant"]])

slots.PeriodOfTime_end_date = Slot(uri=DCAT.endDate, name="PeriodOfTime_end_date", curie=DCAT.curie('endDate'),
                   model_uri=DC_MSE.PeriodOfTime_end_date, domain=PeriodOfTime, range=Optional[Union[str, XSDDate]])

slots.PeriodOfTime_start_date = Slot(uri=DCAT.startDate, name="PeriodOfTime_start_date", curie=DCAT.curie('startDate'),
                   model_uri=DC_MSE.PeriodOfTime_start_date, domain=PeriodOfTime, range=Optional[Union[str, XSDDate]])

slots.QualitativeAttribute_value = Slot(uri=PROV.value, name="QualitativeAttribute_value", curie=PROV.curie('value'),
                   model_uri=DC_MSE.QualitativeAttribute_value, domain=QualitativeAttribute, range=str)

slots.QuantitativeAttribute_value = Slot(uri=PROV.value, name="QuantitativeAttribute_value", curie=PROV.curie('value'),
                   model_uri=DC_MSE.QuantitativeAttribute_value, domain=QuantitativeAttribute, range=float)

slots.Relationship_had_role = Slot(uri=DCAT.hadRole, name="Relationship_had_role", curie=DCAT.curie('hadRole'),
                   model_uri=DC_MSE.Relationship_had_role, domain=Relationship, range=Union[Union[dict, "Role"], list[Union[dict, "Role"]]])

slots.Relationship_relation = Slot(uri=DCTERMS.relation, name="Relationship_relation", curie=DCTERMS.curie('relation'),
                   model_uri=DC_MSE.Relationship_relation, domain=Relationship, range=Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]])

slots.Software_has_part = Slot(uri=DCTERMS.hasPart, name="Software_has_part", curie=DCTERMS.curie('hasPart'),
                   model_uri=DC_MSE.Software_has_part, domain=Software, range=Optional[Union[dict[Union[str, SoftwareId], Union[dict, "Software"]], list[Union[dict, "Software"]]]])

slots.Software_other_identifier = Slot(uri=ADMS.identifier, name="Software_other_identifier", curie=ADMS.curie('identifier'),
                   model_uri=DC_MSE.Software_other_identifier, domain=Software, range=Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]])
