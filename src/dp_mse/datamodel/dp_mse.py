# Auto generated from dp_mse.yaml by pythongen.py version: 0.0.1
# Schema: dp_MSE
#
# id: https://w3id.org/HendrikBorgelt/dp_MSE
# description: A DCAT-AP+ profile for data from materials science and engineering, with a focus on process chains of additive manufacturing. It describes how a dataset was created: the manufacturing, monitoring, characterization or simulation step that produced it; the machine, tools and configuration used; the procedure followed, as a reusable template with run-specific changes; and the workpiece, specimen or material it is about. Measured values are the data; the profile names which properties a dataset contains.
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
version = "0.1.0"

# Namespaces
AFE = CurieNamespace('AFE', 'http://purl.allotrope.org/ontologies/equipment#AFE_')
BFO = CurieNamespace('BFO', 'http://purl.obolibrary.org/obo/BFO_')
IAO = CurieNamespace('IAO', 'http://purl.obolibrary.org/obo/IAO_')
NCIT = CurieNamespace('NCIT', 'http://purl.obolibrary.org/obo/NCIT_')
OBI = CurieNamespace('OBI', 'http://purl.obolibrary.org/obo/OBI_')
SIO = CurieNamespace('SIO', 'http://semanticscience.org/resource/SIO_')
ADMS = CurieNamespace('adms', 'http://www.w3.org/ns/adms#')
ASMO = CurieNamespace('asmo', 'http://purls.helmholtz-metadaten.de/asmo/')
DCAT = CurieNamespace('dcat', 'http://www.w3.org/ns/dcat#')
DCATAP = CurieNamespace('dcatap', 'http://data.europa.eu/r5r/')
DCATAP_PLUS = CurieNamespace('dcatap_plus', 'https://w3id.org/nfdi-de/dcat-ap-plus/')
DCTERMS = CurieNamespace('dcterms', 'http://purl.org/dc/terms/')
DP_MSE = CurieNamespace('dp_mse', 'https://w3id.org/HendrikBorgelt/dp_MSE/')
DP_MSE_VOCAB = CurieNamespace('dp_mse_vocab', 'https://w3id.org/HendrikBorgelt/dp_MSE/vocab/')
ELI = CurieNamespace('eli', 'http://data.europa.eu/eli/ontology#')
EPOS = CurieNamespace('epos', 'https://www.epos-eu.org/epos-dcat-ap#')
EX = CurieNamespace('ex', 'http://example.org/')
FOAF = CurieNamespace('foaf', 'http://xmlns.com/foaf/0.1/')
HTO = CurieNamespace('hto', 'https://w3id.org/pmd/hto/')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
LOCN = CurieNamespace('locn', 'http://www.w3.org/ns/locn#')
M4I = CurieNamespace('m4i', 'http://w3id.org/nfdi4ing/metadata4ing#')
MECH = CurieNamespace('mech', 'https://w3id.org/pmd/mech/')
OBO = CurieNamespace('obo', 'http://purl.obolibrary.org/obo/')
ODRL = CurieNamespace('odrl', 'http://www.w3.org/ns/odrl/2/')
PMD = CurieNamespace('pmd', 'https://w3id.org/pmd/co/')
PROV = CurieNamespace('prov', 'http://www.w3.org/ns/prov#')
QUANTITYKIND = CurieNamespace('quantitykind', 'http://qudt.org/vocab/quantitykind/')
QUDT = CurieNamespace('qudt', 'http://qudt.org/schema/qudt/')
RDF = CurieNamespace('rdf', 'http://www.w3.org/1999/02/22-rdf-syntax-ns#')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
SCHEMA = CurieNamespace('schema', 'http://schema.org/')
SKOS = CurieNamespace('skos', 'http://www.w3.org/2004/02/skos/core#')
SPDX = CurieNamespace('spdx', 'http://spdx.org/rdf/terms#')
TIME = CurieNamespace('time', 'http://www.w3.org/2006/time#')
TTO = CurieNamespace('tto', 'https://w3id.org/pmd/tto/')
UNIT = CurieNamespace('unit', 'http://qudt.org/vocab/unit/')
VCARD = CurieNamespace('vcard', 'http://www.w3.org/2006/vcard/ns#')
VTO = CurieNamespace('vto', 'https://w3id.org/pmd/vto/')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = DP_MSE


# Types
class Duration(String):
    """ The datatype that represents durations of time. """
    type_class_uri = XSD["duration"]
    type_class_curie = "xsd:duration"
    type_name = "duration"
    type_model_uri = DP_MSE.Duration


class HexBinary(String):
    """ The datatype that represents arbitrary hex-encoded binary data. """
    type_class_uri = XSD["hexBinary"]
    type_class_curie = "xsd:hexBinary"
    type_name = "hexBinary"
    type_model_uri = DP_MSE.HexBinary


class NonNegativeInteger(Integer):
    """ The datatype that represents non-negative integers. """
    type_class_uri = XSD["nonNegativeInteger"]
    type_class_curie = "xsd:nonNegativeInteger"
    type_name = "nonNegativeInteger"
    type_model_uri = DP_MSE.NonNegativeInteger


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


class ServiceMonitoringId(DataGeneratingActivityId):
    pass


class CharacterizationId(DataGeneratingActivityId):
    pass


class TensileTestId(CharacterizationId):
    pass


class SimulationId(DataGeneratingActivityId):
    pass


class DataAnalysisId(DataGeneratingActivityId):
    pass


class DatasetId(URIorCURIE):
    pass


class ProcessMonitoringDatasetId(DatasetId):
    pass


class CharacterizationDatasetId(DatasetId):
    pass


class SimulationDatasetId(DatasetId):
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


class IntegratedSensorId(DeviceId):
    pass


class CuttingToolId(ToolId):
    pass


class EntityId(URIorCURIE):
    pass


class MaterialId(EntityId):
    pass


class LubricantId(MaterialId):
    pass


class EvaluatedActivityId(ActivityId):
    pass


class ManufacturingProcessId(EvaluatedActivityId):
    pass


class DEDDepositionId(ManufacturingProcessId):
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


class DeviceConfigurationId(URIorCURIE):
    pass


class ExperimentalDesignId(URIorCURIE):
    pass


class DEDProcedureId(ProcedureId):
    pass


class WAAMProcedureId(DEDProcedureId):
    pass


class LaserDEDProcedureId(DEDProcedureId):
    pass


class ElectronBeamDEDProcedureId(DEDProcedureId):
    pass


class MaterialExtrusionProcedureId(ProcedureId):
    pass


class PBFProcedureId(ProcedureId):
    pass


class FoamProductionProcedureId(ProcedureId):
    pass


class CoExtrusionProcedureId(ProcedureId):
    pass


class HotFormingProcedureId(ProcedureId):
    pass


class MachiningProcedureId(ProcedureId):
    pass


class GrindingProcedureId(ProcedureId):
    pass


class CentrifugalCastingProcedureId(ProcedureId):
    pass


class PowderMetallurgyProcedureId(ProcedureId):
    pass


class SurfaceTreatmentProcedureId(ProcedureId):
    pass


class FeedstockPreparationProcedureId(ProcedureId):
    pass


class SpecimenPreparationProcedureId(ProcedureId):
    pass


class HeatTreatmentProcedureId(ProcedureId):
    pass


class DebindingSinteringProcedureId(HeatTreatmentProcedureId):
    pass


class SensorConfigurationId(DeviceConfigurationId):
    pass


class TensileTestProcedureId(ProcedureId):
    pass


class TribologicalTestProcedureId(ProcedureId):
    pass


class HardnessTestProcedureId(ProcedureId):
    pass


class FatigueTestProcedureId(ProcedureId):
    pass


class MicroscopyProcedureId(ProcedureId):
    pass


class DiffractionProcedureId(ProcedureId):
    pass


class ComputedTomographyProcedureId(ProcedureId):
    pass


class CompositionAnalysisProcedureId(ProcedureId):
    pass


class HoleDrillingProcedureId(ProcedureId):
    pass


class RingCoreMillingProcedureId(ProcedureId):
    pass


class ModelCalibrationId(ProcedureId):
    pass


class SimulationProcedureId(ProcedureId):
    pass


class SystemIdentificationId(ModelCalibrationId):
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

    class_class_uri: ClassVar[URIRef] = DP_MSE["ProcessStepMixin"]
    class_class_curie: ClassVar[str] = "dp_mse:ProcessStepMixin"
    class_name: ClassVar[str] = "ProcessStepMixin"
    class_model_uri: ClassVar[URIRef] = DP_MSE.ProcessStepMixin

    started_at_time: Optional[Union[str, XSDDateTime]] = None
    ended_at_time: Optional[Union[str, XSDDateTime]] = None
    precedes: Optional[Union[Union[str, ActivityId], list[Union[str, ActivityId]]]] = empty_list()
    used_machine: Optional[Union[Union[str, MachineId], list[Union[str, MachineId]]]] = empty_list()
    used_tool: Optional[Union[Union[str, ToolId], list[Union[str, ToolId]]]] = empty_list()
    uses_configuration: Optional[Union[dict[Union[str, DeviceConfigurationId], Union[dict, "DeviceConfiguration"]], list[Union[dict, "DeviceConfiguration"]]]] = empty_dict()
    machine_condition: Optional[str] = None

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

        if self.machine_condition is not None and not isinstance(self.machine_condition, str):
            self.machine_condition = str(self.machine_condition)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TemplateMixin(YAMLRoot):
    """
    Makes a plan reusable: it gets an IRI, a version and a status, and it can be based_on another template. Templates
    live in the registry. A run always carries its own plan or configuration node that is based_on a template and
    states only the settings that differ (none, if nothing changed).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["TemplateMixin"]
    class_class_curie: ClassVar[str] = "dp_mse:TemplateMixin"
    class_name: ClassVar[str] = "TemplateMixin"
    class_model_uri: ClassVar[URIRef] = DP_MSE.TemplateMixin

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

    class_class_uri: ClassVar[URIRef] = DP_MSE["EquipmentMixin"]
    class_class_curie: ClassVar[str] = "dp_mse:EquipmentMixin"
    class_name: ClassVar[str] = "EquipmentMixin"
    class_model_uri: ClassVar[URIRef] = DP_MSE.EquipmentMixin

    manufacturer: Optional[str] = None
    model_name: Optional[str] = None
    serial_number: Optional[str] = None
    located_in: Optional[Union[dict, "Surrounding"]] = None
    capable_of: Optional[Union[dict[Union[str, DefinedTermId], Union[dict, "DefinedTerm"]], list[Union[dict, "DefinedTerm"]]]] = empty_dict()
    standard_configuration: Optional[Union[str, DeviceConfigurationId]] = None
    record_type: Optional[str] = None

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

        self.record_type = str(self.class_name)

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
class LocationInPart(YAMLRoot):
    """
    Where in the workpiece a specimen or measurement was taken. The coordinate frame (build direction, travel
    direction) is defined per workpiece; see the design note.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["LocationInPart"]
    class_class_curie: ClassVar[str] = "dp_mse:LocationInPart"
    class_name: ClassVar[str] = "LocationInPart"
    class_model_uri: ClassVar[URIRef] = DP_MSE.LocationInPart

    region_label: Optional[str] = None
    height_above_substrate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    position_along_path: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    description: Optional[str] = None
    distance_from_side: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    layer_range: Optional[str] = None
    zone_class: Optional[Union[str, "ZoneClassEnum"]] = None
    material_zone_label: Optional[str] = None
    microstructural_zone: Optional[Union[str, "MicrostructuralZoneEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.region_label is not None and not isinstance(self.region_label, str):
            self.region_label = str(self.region_label)

        self._normalize_inlined_as_list(slot_name="height_above_substrate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="position_along_path", slot_type=Quantity, key_name="value", keyed=False)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        self._normalize_inlined_as_list(slot_name="distance_from_side", slot_type=Quantity, key_name="value", keyed=False)

        if self.layer_range is not None and not isinstance(self.layer_range, str):
            self.layer_range = str(self.layer_range)

        if self.zone_class is not None and not isinstance(self.zone_class, ZoneClassEnum):
            self.zone_class = ZoneClassEnum(self.zone_class)

        if self.material_zone_label is not None and not isinstance(self.material_zone_label, str):
            self.material_zone_label = str(self.material_zone_label)

        if self.microstructural_zone is not None and not isinstance(self.microstructural_zone, MicrostructuralZoneEnum):
            self.microstructural_zone = MicrostructuralZoneEnum(self.microstructural_zone)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Registry(YAMLRoot):
    """
    Container for the shared records: machine pool, tool list, material lots, standard procedures, standard
    configurations, and the workpieces and process steps that datasets refer to. Not a dcat:Dataset (no generating
    activity); serialised as plain RDF.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["Registry"]
    class_class_curie: ClassVar[str] = "dp_mse:Registry"
    class_name: ClassVar[str] = "Registry"
    class_model_uri: ClassVar[URIRef] = DP_MSE.Registry

    machines: Optional[Union[dict[Union[str, MachineId], Union[dict, "Machine"]], list[Union[dict, "Machine"]]]] = empty_dict()
    tools: Optional[Union[dict[Union[str, ToolId], Union[dict, "Tool"]], list[Union[dict, "Tool"]]]] = empty_dict()
    materials: Optional[Union[dict[Union[str, MaterialId], Union[dict, "Material"]], list[Union[dict, "Material"]]]] = empty_dict()
    procedures: Optional[Union[dict[Union[str, ProcedureId], Union[dict, "Procedure"]], list[Union[dict, "Procedure"]]]] = empty_dict()
    device_configurations: Optional[Union[dict[Union[str, DeviceConfigurationId], Union[dict, "DeviceConfiguration"]], list[Union[dict, "DeviceConfiguration"]]]] = empty_dict()
    workpieces: Optional[Union[dict[Union[str, WorkpieceId], Union[dict, "Workpiece"]], list[Union[dict, "Workpiece"]]]] = empty_dict()
    specimens: Optional[Union[dict[Union[str, SpecimenId], Union[dict, "Specimen"]], list[Union[dict, "Specimen"]]]] = empty_dict()
    process_steps: Optional[Union[dict[Union[str, ManufacturingProcessId], Union[dict, "ManufacturingProcess"]], list[Union[dict, "ManufacturingProcess"]]]] = empty_dict()
    experimental_designs: Optional[Union[dict[Union[str, ExperimentalDesignId], Union[dict, "ExperimentalDesign"]], list[Union[dict, "ExperimentalDesign"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="machines", slot_type=Machine, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="tools", slot_type=Tool, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="materials", slot_type=Material, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="procedures", slot_type=Procedure, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="device_configurations", slot_type=DeviceConfiguration, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="workpieces", slot_type=Workpiece, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="specimens", slot_type=Specimen, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="process_steps", slot_type=ManufacturingProcess, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="experimental_designs", slot_type=ExperimentalDesign, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Derivation(YAMLRoot):
    """
    Inlined record of how a derived value was obtained.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["Derivation"]
    class_class_curie: ClassVar[str] = "dp_mse:Derivation"
    class_name: ClassVar[str] = "Derivation"
    class_model_uri: ClassVar[URIRef] = DP_MSE.Derivation

    derivation_method: Optional[Union[dict, "DefinedTerm"]] = None
    validation_reference: Optional[str] = None
    derivation_input: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    assumed_constant: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    dataset_fusion: Optional[Union[dict, "DatasetFusion"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.derivation_method is not None and not isinstance(self.derivation_method, DefinedTerm):
            self.derivation_method = DefinedTerm(**as_dict(self.derivation_method))

        if self.validation_reference is not None and not isinstance(self.validation_reference, str):
            self.validation_reference = str(self.validation_reference)

        self._normalize_inlined_as_list(slot_name="derivation_input", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="assumed_constant", slot_type=Quantity, key_name="value", keyed=False)

        if self.dataset_fusion is not None and not isinstance(self.dataset_fusion, DatasetFusion):
            self.dataset_fusion = DatasetFusion(**as_dict(self.dataset_fusion))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ChemicalComposition(YAMLRoot):
    """
    One element and its fraction, with basis, qualifier and source. A list of these describes a composition.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["ChemicalComposition"]
    class_class_curie: ClassVar[str] = "dp_mse:ChemicalComposition"
    class_name: ClassVar[str] = "ChemicalComposition"
    class_model_uri: ClassVar[URIRef] = DP_MSE.ChemicalComposition

    element: Optional[Union[str, "ChemicalElementEnum"]] = None
    fraction: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    composition_basis: Optional[Union[str, "CompositionBasisEnum"]] = None
    fraction_qualifier: Optional[Union[str, "FractionQualifierEnum"]] = None
    composition_source: Optional[Union[str, "CompositionSourceEnum"]] = None
    compound_formula: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.element is not None and not isinstance(self.element, ChemicalElementEnum):
            self.element = ChemicalElementEnum(self.element)

        self._normalize_inlined_as_list(slot_name="fraction", slot_type=Quantity, key_name="value", keyed=False)

        if self.composition_basis is not None and not isinstance(self.composition_basis, CompositionBasisEnum):
            self.composition_basis = CompositionBasisEnum(self.composition_basis)

        if self.fraction_qualifier is not None and not isinstance(self.fraction_qualifier, FractionQualifierEnum):
            self.fraction_qualifier = FractionQualifierEnum(self.fraction_qualifier)

        if self.composition_source is not None and not isinstance(self.composition_source, CompositionSourceEnum):
            self.composition_source = CompositionSourceEnum(self.composition_source)

        if self.compound_formula is not None and not isinstance(self.compound_formula, str):
            self.compound_formula = str(self.compound_formula)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ProcessEvent(YAMLRoot):
    """
    An event, intervention or data-quality annotation during an activity, with time and/or layer and position.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["ProcessEvent"]
    class_class_curie: ClassVar[str] = "dp_mse:ProcessEvent"
    class_name: ClassVar[str] = "ProcessEvent"
    class_model_uri: ClassVar[URIRef] = DP_MSE.ProcessEvent

    event_type: Optional[Union[str, "EventTypeEnum"]] = None
    event_time: Optional[Union[str, XSDDateTime]] = None
    at_layer: Optional[int] = None
    at_position: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    affected_setting: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.event_type is not None and not isinstance(self.event_type, EventTypeEnum):
            self.event_type = EventTypeEnum(self.event_type)

        if self.event_time is not None and not isinstance(self.event_time, XSDDateTime):
            self.event_time = XSDDateTime(self.event_time)

        if self.at_layer is not None and not isinstance(self.at_layer, int):
            self.at_layer = int(self.at_layer)

        self._normalize_inlined_as_list(slot_name="at_position", slot_type=Quantity, key_name="value", keyed=False)

        if self.affected_setting is not None and not isinstance(self.affected_setting, str):
            self.affected_setting = str(self.affected_setting)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CellularArchitecture(YAMLRoot):
    """
    The designed cellular architecture of a lattice workpiece or design (inlined); all values are nominal (value role
    nominal or specified).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["CellularArchitecture"]
    class_class_curie: ClassVar[str] = "dp_mse:CellularArchitecture"
    class_name: ClassVar[str] = "CellularArchitecture"
    class_model_uri: ClassVar[URIRef] = DP_MSE.CellularArchitecture

    unit_cell_type: Optional[Union[str, "UnitCellTypeEnum"]] = None
    unit_cell_size: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    design_volume_fraction: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    nominal_strut_thickness: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    nominal_pore_size: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    cell_tessellation: Optional[Union[str, "TessellationEnum"]] = None
    skin_thickness: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    relative_density_gradient: Optional[Union[dict, "Document"]] = None
    architecture_design_software: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.unit_cell_type is not None and not isinstance(self.unit_cell_type, UnitCellTypeEnum):
            self.unit_cell_type = UnitCellTypeEnum(self.unit_cell_type)

        self._normalize_inlined_as_list(slot_name="unit_cell_size", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="design_volume_fraction", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="nominal_strut_thickness", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="nominal_pore_size", slot_type=Quantity, key_name="value", keyed=False)

        if self.cell_tessellation is not None and not isinstance(self.cell_tessellation, TessellationEnum):
            self.cell_tessellation = TessellationEnum(self.cell_tessellation)

        self._normalize_inlined_as_list(slot_name="skin_thickness", slot_type=Quantity, key_name="value", keyed=False)

        if self.relative_density_gradient is not None and not isinstance(self.relative_density_gradient, Document):
            self.relative_density_gradient = Document(**as_dict(self.relative_density_gradient))

        if self.architecture_design_software is not None and not isinstance(self.architecture_design_software, str):
            self.architecture_design_software = str(self.architecture_design_software)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class JoiningZone(YAMLRoot):
    """
    The joining zone of a hybrid workpiece as a region of its own, inlined in the Workpiece.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["JoiningZone"]
    class_class_curie: ClassVar[str] = "dp_mse:JoiningZone"
    class_name: ClassVar[str] = "JoiningZone"
    class_model_uri: ClassVar[URIRef] = DP_MSE.JoiningZone

    joined_materials: Optional[Union[Union[str, MaterialId], list[Union[str, MaterialId]]]] = empty_list()
    joining_method: Optional[Union[str, "JoiningMethodEnum"]] = None
    bond_type: Optional[Union[str, "BondTypeEnum"]] = None
    zone_location: Optional[Union[dict, LocationInPart]] = None
    functional_region_materials: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if not isinstance(self.joined_materials, list):
            self.joined_materials = [self.joined_materials] if self.joined_materials is not None else []
        self.joined_materials = [v if isinstance(v, MaterialId) else MaterialId(v) for v in self.joined_materials]

        if self.joining_method is not None and not isinstance(self.joining_method, JoiningMethodEnum):
            self.joining_method = JoiningMethodEnum(self.joining_method)

        if self.bond_type is not None and not isinstance(self.bond_type, BondTypeEnum):
            self.bond_type = BondTypeEnum(self.bond_type)

        if self.zone_location is not None and not isinstance(self.zone_location, LocationInPart):
            self.zone_location = LocationInPart(**as_dict(self.zone_location))

        if self.functional_region_materials is not None and not isinstance(self.functional_region_materials, str):
            self.functional_region_materials = str(self.functional_region_materials)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class WorkpieceFrame(YAMLRoot):
    """
    Inlined coordinate frame of a workpiece.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["WorkpieceFrame"]
    class_class_curie: ClassVar[str] = "dp_mse:WorkpieceFrame"
    class_name: ClassVar[str] = "WorkpieceFrame"
    class_model_uri: ClassVar[URIRef] = DP_MSE.WorkpieceFrame

    build_direction: Optional[Union[str, "AxisEnum"]] = None
    travel_direction: Optional[Union[str, "AxisEnum"]] = None
    step_over_direction: Optional[Union[str, "AxisEnum"]] = None
    frame_origin: Optional[str] = None
    frame_definition_method: Optional[Union[str, "FrameMethodEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.build_direction is not None and not isinstance(self.build_direction, AxisEnum):
            self.build_direction = AxisEnum(self.build_direction)

        if self.travel_direction is not None and not isinstance(self.travel_direction, AxisEnum):
            self.travel_direction = AxisEnum(self.travel_direction)

        if self.step_over_direction is not None and not isinstance(self.step_over_direction, AxisEnum):
            self.step_over_direction = AxisEnum(self.step_over_direction)

        if self.frame_origin is not None and not isinstance(self.frame_origin, str):
            self.frame_origin = str(self.frame_origin)

        if self.frame_definition_method is not None and not isinstance(self.frame_definition_method, FrameMethodEnum):
            self.frame_definition_method = FrameMethodEnum(self.frame_definition_method)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CalibrationMixin(YAMLRoot):
    """
    Calibration record of a device configuration (sensor, powder feeder, scanner).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["CalibrationMixin"]
    class_class_curie: ClassVar[str] = "dp_mse:CalibrationMixin"
    class_name: ClassVar[str] = "CalibrationMixin"
    class_model_uri: ClassVar[URIRef] = DP_MSE.CalibrationMixin

    calibration_date: Optional[Union[str, XSDDateTime]] = None
    calibration_method: Optional[str] = None
    calibration_reference: Optional[Union[dict, "Document"]] = None
    calibration_accuracy: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    topography_calibration: Optional[Union[dict, "TopographyCalibration"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.calibration_date is not None and not isinstance(self.calibration_date, XSDDateTime):
            self.calibration_date = XSDDateTime(self.calibration_date)

        if self.calibration_method is not None and not isinstance(self.calibration_method, str):
            self.calibration_method = str(self.calibration_method)

        if self.calibration_reference is not None and not isinstance(self.calibration_reference, Document):
            self.calibration_reference = Document(**as_dict(self.calibration_reference))

        self._normalize_inlined_as_list(slot_name="calibration_accuracy", slot_type=Quantity, key_name="value", keyed=False)

        if self.topography_calibration is not None and not isinstance(self.topography_calibration, TopographyCalibration):
            self.topography_calibration = TopographyCalibration(**as_dict(self.topography_calibration))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TopographyCalibration(YAMLRoot):
    """
    Inlined calibration record of an areal surface-topography instrument, held by CalibrationMixin. Date, method and
    certificate reuse the CalibrationMixin terms.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["TopographyCalibration"]
    class_class_curie: ClassVar[str] = "dp_mse:TopographyCalibration"
    class_name: ClassVar[str] = "TopographyCalibration"
    class_model_uri: ClassVar[URIRef] = DP_MSE.TopographyCalibration

    material_measure: Optional[str] = None
    metrological_characteristics: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.material_measure is not None and not isinstance(self.material_measure, str):
            self.material_measure = str(self.material_measure)

        self._normalize_inlined_as_list(slot_name="metrological_characteristics", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DatasetFusion(YAMLRoot):
    """
    Inlined record of how a measured dataset was fused from several measurements, held by Derivation. The method
    itself reuses derivation_method.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["DatasetFusion"]
    class_class_curie: ClassVar[str] = "dp_mse:DatasetFusion"
    class_name: ClassVar[str] = "DatasetFusion"
    class_model_uri: ClassVar[URIRef] = DP_MSE.DatasetFusion

    source_datasets: Optional[Union[Union[str, DatasetId], list[Union[str, DatasetId]]]] = empty_list()
    fusion_kind: Optional[str] = None
    registration_procedure: Optional[str] = None
    registration_residual: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    overlap_rule: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if not isinstance(self.source_datasets, list):
            self.source_datasets = [self.source_datasets] if self.source_datasets is not None else []
        self.source_datasets = [v if isinstance(v, DatasetId) else DatasetId(v) for v in self.source_datasets]

        if self.fusion_kind is not None and not isinstance(self.fusion_kind, str):
            self.fusion_kind = str(self.fusion_kind)

        if self.registration_procedure is not None and not isinstance(self.registration_procedure, str):
            self.registration_procedure = str(self.registration_procedure)

        self._normalize_inlined_as_list(slot_name="registration_residual", slot_type=Quantity, key_name="value", keyed=False)

        if self.overlap_rule is not None and not isinstance(self.overlap_rule, str):
            self.overlap_rule = str(self.overlap_rule)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DesignFactor(YAMLRoot):
    """
    One varied setting of an experimental design, with its levels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["DesignFactor"]
    class_class_curie: ClassVar[str] = "dp_mse:DesignFactor"
    class_name: ClassVar[str] = "DesignFactor"
    class_model_uri: ClassVar[URIRef] = DP_MSE.DesignFactor

    factor_setting: Optional[str] = None
    factor_levels: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    factor_level_labels: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.factor_setting is not None and not isinstance(self.factor_setting, str):
            self.factor_setting = str(self.factor_setting)

        self._normalize_inlined_as_list(slot_name="factor_levels", slot_type=Quantity, key_name="value", keyed=False)

        if not isinstance(self.factor_level_labels, list):
            self.factor_level_labels = [self.factor_level_labels] if self.factor_level_labels is not None else []
        self.factor_level_labels = [v if isinstance(v, str) else str(v) for v in self.factor_level_labels]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DepositionPathSettingsMixin(YAMLRoot):
    """
    Motion, path and build-strategy settings of a deposition plan.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["DepositionPathSettingsMixin"]
    class_class_curie: ClassVar[str] = "dp_mse:DepositionPathSettingsMixin"
    class_name: ClassVar[str] = "DepositionPathSettingsMixin"
    class_model_uri: ClassVar[URIRef] = DP_MSE.DepositionPathSettingsMixin

    travel_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    toolpath_program: Optional[Union[dict, "Document"]] = None
    deposition_strategy: Optional[Union[str, "DepositionStrategyEnum"]] = None
    layer_rotation_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    start_point_rule: Optional[str] = None
    oscillation_amplitude: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    oscillation_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    hatch_distance: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    track_overlap: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    programmed_layer_height: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    slicing_method: Optional[Union[dict, "DefinedTerm"]] = None
    number_of_layers: Optional[int] = None
    torch_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    deposition_orientation: Optional[Union[str, "DepositionOrientationEnum"]] = None
    target_geometry: Optional[Union[dict, "Document"]] = None
    bead_sequence: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="travel_speed", slot_type=Quantity, key_name="value", keyed=False)

        if self.toolpath_program is not None and not isinstance(self.toolpath_program, Document):
            self.toolpath_program = Document(**as_dict(self.toolpath_program))

        if self.deposition_strategy is not None and not isinstance(self.deposition_strategy, DepositionStrategyEnum):
            self.deposition_strategy = DepositionStrategyEnum(self.deposition_strategy)

        self._normalize_inlined_as_list(slot_name="layer_rotation_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.start_point_rule is not None and not isinstance(self.start_point_rule, str):
            self.start_point_rule = str(self.start_point_rule)

        self._normalize_inlined_as_list(slot_name="oscillation_amplitude", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="oscillation_frequency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="hatch_distance", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="track_overlap", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="programmed_layer_height", slot_type=Quantity, key_name="value", keyed=False)

        if self.slicing_method is not None and not isinstance(self.slicing_method, DefinedTerm):
            self.slicing_method = DefinedTerm(**as_dict(self.slicing_method))

        if self.number_of_layers is not None and not isinstance(self.number_of_layers, int):
            self.number_of_layers = int(self.number_of_layers)

        self._normalize_inlined_as_list(slot_name="torch_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.deposition_orientation is not None and not isinstance(self.deposition_orientation, DepositionOrientationEnum):
            self.deposition_orientation = DepositionOrientationEnum(self.deposition_orientation)

        if self.target_geometry is not None and not isinstance(self.target_geometry, Document):
            self.target_geometry = Document(**as_dict(self.target_geometry))

        if self.bead_sequence is not None and not isinstance(self.bead_sequence, str):
            self.bead_sequence = str(self.bead_sequence)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MultiMaterialDesignMixin(YAMLRoot):
    """
    Design of functionally graded and multi-material builds.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["MultiMaterialDesignMixin"]
    class_class_curie: ClassVar[str] = "dp_mse:MultiMaterialDesignMixin"
    class_name: ClassVar[str] = "MultiMaterialDesignMixin"
    class_model_uri: ClassVar[URIRef] = DP_MSE.MultiMaterialDesignMixin

    gradient_direction: Optional[Union[str, "GradientDirectionEnum"]] = None
    gradient_profile: Optional[Union[str, "GradientProfileEnum"]] = None
    composition_step: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    layers_per_composition: Optional[int] = None
    interlayer_material: Optional[Union[str, MaterialId]] = None
    designed_composition_profile: Optional[Union[dict, "Document"]] = None
    gradient_representation: Optional[Union[str, "GradientRepresentationEnum"]] = None
    gradation_law: Optional[Union[str, "GradationLawEnum"]] = None
    gradation_exponent: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    designed_distribution_file: Optional[Union[dict, "Document"]] = None
    gradient_design_basis: Optional[Union[dict, Derivation]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.gradient_direction is not None and not isinstance(self.gradient_direction, GradientDirectionEnum):
            self.gradient_direction = GradientDirectionEnum(self.gradient_direction)

        if self.gradient_profile is not None and not isinstance(self.gradient_profile, GradientProfileEnum):
            self.gradient_profile = GradientProfileEnum(self.gradient_profile)

        self._normalize_inlined_as_list(slot_name="composition_step", slot_type=Quantity, key_name="value", keyed=False)

        if self.layers_per_composition is not None and not isinstance(self.layers_per_composition, int):
            self.layers_per_composition = int(self.layers_per_composition)

        if self.interlayer_material is not None and not isinstance(self.interlayer_material, MaterialId):
            self.interlayer_material = MaterialId(self.interlayer_material)

        if self.designed_composition_profile is not None and not isinstance(self.designed_composition_profile, Document):
            self.designed_composition_profile = Document(**as_dict(self.designed_composition_profile))

        if self.gradient_representation is not None and not isinstance(self.gradient_representation, GradientRepresentationEnum):
            self.gradient_representation = GradientRepresentationEnum(self.gradient_representation)

        if self.gradation_law is not None and not isinstance(self.gradation_law, GradationLawEnum):
            self.gradation_law = GradationLawEnum(self.gradation_law)

        self._normalize_inlined_as_list(slot_name="gradation_exponent", slot_type=Quantity, key_name="value", keyed=False)

        if self.designed_distribution_file is not None and not isinstance(self.designed_distribution_file, Document):
            self.designed_distribution_file = Document(**as_dict(self.designed_distribution_file))

        if self.gradient_design_basis is not None and not isinstance(self.gradient_design_basis, Derivation):
            self.gradient_design_basis = Derivation(**as_dict(self.gradient_design_basis))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LayerBlock(YAMLRoot):
    """
    A range of layers with the settings that differ from its procedure. It may carry any slot of the DED setting
    mixins; only overrides are stated.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["LayerBlock"]
    class_class_curie: ClassVar[str] = "dp_mse:LayerBlock"
    class_name: ClassVar[str] = "LayerBlock"
    class_model_uri: ClassVar[URIRef] = DP_MSE.LayerBlock

    first_layer: Optional[int] = None
    last_layer: Optional[int] = None
    material_feeds: Optional[Union[Union[dict, "MaterialFeed"], list[Union[dict, "MaterialFeed"]]]] = empty_list()
    travel_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    toolpath_program: Optional[Union[dict, "Document"]] = None
    deposition_strategy: Optional[Union[str, "DepositionStrategyEnum"]] = None
    layer_rotation_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    start_point_rule: Optional[str] = None
    oscillation_amplitude: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    oscillation_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    hatch_distance: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    track_overlap: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    programmed_layer_height: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    slicing_method: Optional[Union[dict, "DefinedTerm"]] = None
    number_of_layers: Optional[int] = None
    torch_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    deposition_orientation: Optional[Union[str, "DepositionOrientationEnum"]] = None
    target_geometry: Optional[Union[dict, "Document"]] = None
    bead_sequence: Optional[str] = None
    shielding_gas: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    shielding_gas_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    gas_purity: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    gas_postflow_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    oxygen_limit: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    moisture_limit: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    build_environment: Optional[Union[str, "BuildEnvironmentEnum"]] = None
    additional_shielding: Optional[str] = None
    gas_supply_pressure: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    interpass_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    interlayer_dwell_logic: Optional[Union[str, "DwellLogicEnum"]] = None
    interlayer_dwell_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    preheat_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    coolant_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    substrate_insulation: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    arc_process_variant: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    synergic_program: Optional[str] = None
    arc_current: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    arc_voltage: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    arc_length_correction: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    pulse_peak_current: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    pulse_base_current: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    pulse_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    pulse_peak_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    waveform_file: Optional[Union[dict, "Document"]] = None
    polarity: Optional[Union[str, "PolarityEnum"]] = None
    contact_tip_to_work_distance: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    tungsten_electrode: Optional[str] = None
    arc_length: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    plasma_gas: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    plasma_gas_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    laser_power: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    laser_spot_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    spot_definition: Optional[Union[Union[str, "SpotDefinitionEnum"], list[Union[str, "SpotDefinitionEnum"]]]] = empty_list()
    focus_offset: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_intensity_profile: Optional[Union[str, "BeamProfileEnum"]] = None
    laser_pulse_energy: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    laser_pulse_duration: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    laser_pulse_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    accelerating_voltage: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_current: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_spot_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_deflection_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    chamber_pressure: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    wire_feed_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    wire_feed_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    wire_feed_direction: Optional[Union[str, "WireFeedDirectionEnum"]] = None
    wire_tip_position: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    powder_feed_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    powder_feeder_setpoint: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    feeder_calibration: Optional[Union[str, DeviceConfigurationId]] = None
    carrier_gas: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    carrier_gas_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    secondary_gas_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    optics_protection_gas_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    working_distance: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    powder_focus_offset: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    powder_spot_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.first_layer is not None and not isinstance(self.first_layer, int):
            self.first_layer = int(self.first_layer)

        if self.last_layer is not None and not isinstance(self.last_layer, int):
            self.last_layer = int(self.last_layer)

        if not isinstance(self.material_feeds, list):
            self.material_feeds = [self.material_feeds] if self.material_feeds is not None else []
        self.material_feeds = [v if isinstance(v, MaterialFeed) else MaterialFeed(**as_dict(v)) for v in self.material_feeds]

        self._normalize_inlined_as_list(slot_name="travel_speed", slot_type=Quantity, key_name="value", keyed=False)

        if self.toolpath_program is not None and not isinstance(self.toolpath_program, Document):
            self.toolpath_program = Document(**as_dict(self.toolpath_program))

        if self.deposition_strategy is not None and not isinstance(self.deposition_strategy, DepositionStrategyEnum):
            self.deposition_strategy = DepositionStrategyEnum(self.deposition_strategy)

        self._normalize_inlined_as_list(slot_name="layer_rotation_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.start_point_rule is not None and not isinstance(self.start_point_rule, str):
            self.start_point_rule = str(self.start_point_rule)

        self._normalize_inlined_as_list(slot_name="oscillation_amplitude", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="oscillation_frequency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="hatch_distance", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="track_overlap", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="programmed_layer_height", slot_type=Quantity, key_name="value", keyed=False)

        if self.slicing_method is not None and not isinstance(self.slicing_method, DefinedTerm):
            self.slicing_method = DefinedTerm(**as_dict(self.slicing_method))

        if self.number_of_layers is not None and not isinstance(self.number_of_layers, int):
            self.number_of_layers = int(self.number_of_layers)

        self._normalize_inlined_as_list(slot_name="torch_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.deposition_orientation is not None and not isinstance(self.deposition_orientation, DepositionOrientationEnum):
            self.deposition_orientation = DepositionOrientationEnum(self.deposition_orientation)

        if self.target_geometry is not None and not isinstance(self.target_geometry, Document):
            self.target_geometry = Document(**as_dict(self.target_geometry))

        if self.bead_sequence is not None and not isinstance(self.bead_sequence, str):
            self.bead_sequence = str(self.bead_sequence)

        self._normalize_inlined_as_list(slot_name="shielding_gas", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="shielding_gas_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="gas_purity", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="gas_postflow_time", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="oxygen_limit", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="moisture_limit", slot_type=Quantity, key_name="value", keyed=False)

        if self.build_environment is not None and not isinstance(self.build_environment, BuildEnvironmentEnum):
            self.build_environment = BuildEnvironmentEnum(self.build_environment)

        if self.additional_shielding is not None and not isinstance(self.additional_shielding, str):
            self.additional_shielding = str(self.additional_shielding)

        self._normalize_inlined_as_list(slot_name="gas_supply_pressure", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="interpass_temperature", slot_type=Quantity, key_name="value", keyed=False)

        if self.interlayer_dwell_logic is not None and not isinstance(self.interlayer_dwell_logic, DwellLogicEnum):
            self.interlayer_dwell_logic = DwellLogicEnum(self.interlayer_dwell_logic)

        self._normalize_inlined_as_list(slot_name="interlayer_dwell_time", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="preheat_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="coolant_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="substrate_insulation", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="arc_process_variant", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        if self.synergic_program is not None and not isinstance(self.synergic_program, str):
            self.synergic_program = str(self.synergic_program)

        self._normalize_inlined_as_list(slot_name="arc_current", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="arc_voltage", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="arc_length_correction", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="pulse_peak_current", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="pulse_base_current", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="pulse_frequency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="pulse_peak_time", slot_type=Quantity, key_name="value", keyed=False)

        if self.waveform_file is not None and not isinstance(self.waveform_file, Document):
            self.waveform_file = Document(**as_dict(self.waveform_file))

        if self.polarity is not None and not isinstance(self.polarity, PolarityEnum):
            self.polarity = PolarityEnum(self.polarity)

        self._normalize_inlined_as_list(slot_name="contact_tip_to_work_distance", slot_type=Quantity, key_name="value", keyed=False)

        if self.tungsten_electrode is not None and not isinstance(self.tungsten_electrode, str):
            self.tungsten_electrode = str(self.tungsten_electrode)

        self._normalize_inlined_as_list(slot_name="arc_length", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="plasma_gas", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="plasma_gas_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="laser_power", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="laser_spot_diameter", slot_type=Quantity, key_name="value", keyed=False)

        if not isinstance(self.spot_definition, list):
            self.spot_definition = [self.spot_definition] if self.spot_definition is not None else []
        self.spot_definition = [v if isinstance(v, SpotDefinitionEnum) else SpotDefinitionEnum(v) for v in self.spot_definition]

        self._normalize_inlined_as_list(slot_name="focus_offset", slot_type=Quantity, key_name="value", keyed=False)

        if self.beam_intensity_profile is not None and not isinstance(self.beam_intensity_profile, BeamProfileEnum):
            self.beam_intensity_profile = BeamProfileEnum(self.beam_intensity_profile)

        self._normalize_inlined_as_list(slot_name="laser_pulse_energy", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="laser_pulse_duration", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="laser_pulse_frequency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="accelerating_voltage", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="beam_current", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="beam_spot_diameter", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="beam_deflection_frequency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="chamber_pressure", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="wire_feed_speed", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="wire_feed_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.wire_feed_direction is not None and not isinstance(self.wire_feed_direction, WireFeedDirectionEnum):
            self.wire_feed_direction = WireFeedDirectionEnum(self.wire_feed_direction)

        self._normalize_inlined_as_list(slot_name="wire_tip_position", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="powder_feed_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="powder_feeder_setpoint", slot_type=Quantity, key_name="value", keyed=False)

        if self.feeder_calibration is not None and not isinstance(self.feeder_calibration, DeviceConfigurationId):
            self.feeder_calibration = DeviceConfigurationId(self.feeder_calibration)

        self._normalize_inlined_as_list(slot_name="carrier_gas", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="carrier_gas_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="secondary_gas_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="optics_protection_gas_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="working_distance", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="powder_focus_offset", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="powder_spot_diameter", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MaterialFeed(YAMLRoot):
    """
    One feedstock stream — which material lot, through which feeder, at which rate, with which designed share. Solves
    multi-wire and multi-hopper set-ups.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["MaterialFeed"]
    class_class_curie: ClassVar[str] = "dp_mse:MaterialFeed"
    class_name: ClassVar[str] = "MaterialFeed"
    class_model_uri: ClassVar[URIRef] = DP_MSE.MaterialFeed

    fed_material: Optional[Union[str, MaterialId]] = None
    feeding_device: Optional[Union[str, DeviceId]] = None
    feed_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    feeder_setpoint: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    designed_fraction: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    feed_role: Optional[Union[str, "FeedRoleEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.fed_material is not None and not isinstance(self.fed_material, MaterialId):
            self.fed_material = MaterialId(self.fed_material)

        if self.feeding_device is not None and not isinstance(self.feeding_device, DeviceId):
            self.feeding_device = DeviceId(self.feeding_device)

        self._normalize_inlined_as_list(slot_name="feed_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="feeder_setpoint", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="designed_fraction", slot_type=Quantity, key_name="value", keyed=False)

        if self.feed_role is not None and not isinstance(self.feed_role, FeedRoleEnum):
            self.feed_role = FeedRoleEnum(self.feed_role)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ArcSourceSettingsMixin(YAMLRoot):
    """
    Arc settings.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["ArcSourceSettingsMixin"]
    class_class_curie: ClassVar[str] = "dp_mse:ArcSourceSettingsMixin"
    class_name: ClassVar[str] = "ArcSourceSettingsMixin"
    class_model_uri: ClassVar[URIRef] = DP_MSE.ArcSourceSettingsMixin

    arc_process_variant: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    synergic_program: Optional[str] = None
    arc_current: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    arc_voltage: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    arc_length_correction: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    pulse_peak_current: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    pulse_base_current: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    pulse_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    pulse_peak_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    waveform_file: Optional[Union[dict, "Document"]] = None
    polarity: Optional[Union[str, "PolarityEnum"]] = None
    contact_tip_to_work_distance: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    tungsten_electrode: Optional[str] = None
    arc_length: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    plasma_gas: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    plasma_gas_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="arc_process_variant", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        if self.synergic_program is not None and not isinstance(self.synergic_program, str):
            self.synergic_program = str(self.synergic_program)

        self._normalize_inlined_as_list(slot_name="arc_current", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="arc_voltage", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="arc_length_correction", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="pulse_peak_current", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="pulse_base_current", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="pulse_frequency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="pulse_peak_time", slot_type=Quantity, key_name="value", keyed=False)

        if self.waveform_file is not None and not isinstance(self.waveform_file, Document):
            self.waveform_file = Document(**as_dict(self.waveform_file))

        if self.polarity is not None and not isinstance(self.polarity, PolarityEnum):
            self.polarity = PolarityEnum(self.polarity)

        self._normalize_inlined_as_list(slot_name="contact_tip_to_work_distance", slot_type=Quantity, key_name="value", keyed=False)

        if self.tungsten_electrode is not None and not isinstance(self.tungsten_electrode, str):
            self.tungsten_electrode = str(self.tungsten_electrode)

        self._normalize_inlined_as_list(slot_name="arc_length", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="plasma_gas", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="plasma_gas_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LaserSourceSettingsMixin(YAMLRoot):
    """
    Laser settings. Source and optics hardware are equipment facts (equipment term file).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["LaserSourceSettingsMixin"]
    class_class_curie: ClassVar[str] = "dp_mse:LaserSourceSettingsMixin"
    class_name: ClassVar[str] = "LaserSourceSettingsMixin"
    class_model_uri: ClassVar[URIRef] = DP_MSE.LaserSourceSettingsMixin

    laser_power: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    laser_spot_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    spot_definition: Optional[Union[Union[str, "SpotDefinitionEnum"], list[Union[str, "SpotDefinitionEnum"]]]] = empty_list()
    focus_offset: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_intensity_profile: Optional[Union[str, "BeamProfileEnum"]] = None
    laser_pulse_energy: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    laser_pulse_duration: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    laser_pulse_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="laser_power", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="laser_spot_diameter", slot_type=Quantity, key_name="value", keyed=False)

        if not isinstance(self.spot_definition, list):
            self.spot_definition = [self.spot_definition] if self.spot_definition is not None else []
        self.spot_definition = [v if isinstance(v, SpotDefinitionEnum) else SpotDefinitionEnum(v) for v in self.spot_definition]

        self._normalize_inlined_as_list(slot_name="focus_offset", slot_type=Quantity, key_name="value", keyed=False)

        if self.beam_intensity_profile is not None and not isinstance(self.beam_intensity_profile, BeamProfileEnum):
            self.beam_intensity_profile = BeamProfileEnum(self.beam_intensity_profile)

        self._normalize_inlined_as_list(slot_name="laser_pulse_energy", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="laser_pulse_duration", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="laser_pulse_frequency", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ElectronBeamSettingsMixin(YAMLRoot):
    """
    Electron-beam settings.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["ElectronBeamSettingsMixin"]
    class_class_curie: ClassVar[str] = "dp_mse:ElectronBeamSettingsMixin"
    class_name: ClassVar[str] = "ElectronBeamSettingsMixin"
    class_model_uri: ClassVar[URIRef] = DP_MSE.ElectronBeamSettingsMixin

    accelerating_voltage: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_current: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_spot_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_deflection_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    chamber_pressure: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="accelerating_voltage", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="beam_current", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="beam_spot_diameter", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="beam_deflection_frequency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="chamber_pressure", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HybridBuildSchedule(YAMLRoot):
    """
    Inlined record of how deposition and machining steps alternate in one build. The machining paths reuse
    toolpath_program; the order of the steps is the precedes relation of the process steps.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["HybridBuildSchedule"]
    class_class_curie: ClassVar[str] = "dp_mse:HybridBuildSchedule"
    class_name: ClassVar[str] = "HybridBuildSchedule"
    class_model_uri: ClassVar[URIRef] = DP_MSE.HybridBuildSchedule

    machining_interval_layers: Optional[int] = None
    slice_thickness_after_machining: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    machining_allowance: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    removed_stock: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    head_spindle_offset: Optional[str] = None
    toolpath_program: Optional[Union[dict, "Document"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.machining_interval_layers is not None and not isinstance(self.machining_interval_layers, int):
            self.machining_interval_layers = int(self.machining_interval_layers)

        self._normalize_inlined_as_list(slot_name="slice_thickness_after_machining", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="machining_allowance", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="removed_stock", slot_type=Quantity, key_name="value", keyed=False)

        if self.head_spindle_offset is not None and not isinstance(self.head_spindle_offset, str):
            self.head_spindle_offset = str(self.head_spindle_offset)

        if self.toolpath_program is not None and not isinstance(self.toolpath_program, Document):
            self.toolpath_program = Document(**as_dict(self.toolpath_program))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PowderBedSettingsMixin(YAMLRoot):
    """
    Settings that exist only in powder bed processes — recoating, platform temperature, scan-field geometry, layer
    preheating, gas flow.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["PowderBedSettingsMixin"]
    class_class_curie: ClassVar[str] = "dp_mse:PowderBedSettingsMixin"
    class_name: ClassVar[str] = "PowderBedSettingsMixin"
    class_model_uri: ClassVar[URIRef] = DP_MSE.PowderBedSettingsMixin

    recoater_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    powder_dosing_factor: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    recoating_passes: Optional[int] = None
    build_platform_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    scan_field_size: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    initial_scan_rotation: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    contour_count: Optional[int] = None
    layer_preheat_stages: Optional[Union[Union[dict, "ExposureParameterSet"], list[Union[dict, "ExposureParameterSet"]]]] = empty_list()
    gas_flow_velocity: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="recoater_speed", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="powder_dosing_factor", slot_type=Quantity, key_name="value", keyed=False)

        if self.recoating_passes is not None and not isinstance(self.recoating_passes, int):
            self.recoating_passes = int(self.recoating_passes)

        self._normalize_inlined_as_list(slot_name="build_platform_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="scan_field_size", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="initial_scan_rotation", slot_type=Quantity, key_name="value", keyed=False)

        if self.contour_count is not None and not isinstance(self.contour_count, int):
            self.contour_count = int(self.contour_count)

        if not isinstance(self.layer_preheat_stages, list):
            self.layer_preheat_stages = [self.layer_preheat_stages] if self.layer_preheat_stages is not None else []
        self.layer_preheat_stages = [v if isinstance(v, ExposureParameterSet) else ExposureParameterSet(**as_dict(v)) for v in self.layer_preheat_stages]

        self._normalize_inlined_as_list(slot_name="gas_flow_velocity", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ExposureParameterSet(YAMLRoot):
    """
    The beam settings for one region kind of the part. Besides region_kind it carries only overrides of the beam and
    path slots (laser_power, travel_speed, hatch_distance, laser_spot_diameter, beam_current, focus_offset).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["ExposureParameterSet"]
    class_class_curie: ClassVar[str] = "dp_mse:ExposureParameterSet"
    class_name: ClassVar[str] = "ExposureParameterSet"
    class_model_uri: ClassVar[URIRef] = DP_MSE.ExposureParameterSet

    region_kind: Optional[Union[str, "RegionKindEnum"]] = None
    laser_power: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    laser_spot_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    spot_definition: Optional[Union[Union[str, "SpotDefinitionEnum"], list[Union[str, "SpotDefinitionEnum"]]]] = empty_list()
    focus_offset: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_intensity_profile: Optional[Union[str, "BeamProfileEnum"]] = None
    laser_pulse_energy: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    laser_pulse_duration: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    laser_pulse_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    accelerating_voltage: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_current: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_spot_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_deflection_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    chamber_pressure: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    travel_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    toolpath_program: Optional[Union[dict, "Document"]] = None
    deposition_strategy: Optional[Union[str, "DepositionStrategyEnum"]] = None
    layer_rotation_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    start_point_rule: Optional[str] = None
    oscillation_amplitude: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    oscillation_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    hatch_distance: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    track_overlap: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    programmed_layer_height: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    slicing_method: Optional[Union[dict, "DefinedTerm"]] = None
    number_of_layers: Optional[int] = None
    torch_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    deposition_orientation: Optional[Union[str, "DepositionOrientationEnum"]] = None
    target_geometry: Optional[Union[dict, "Document"]] = None
    bead_sequence: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.region_kind is not None and not isinstance(self.region_kind, RegionKindEnum):
            self.region_kind = RegionKindEnum(self.region_kind)

        self._normalize_inlined_as_list(slot_name="laser_power", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="laser_spot_diameter", slot_type=Quantity, key_name="value", keyed=False)

        if not isinstance(self.spot_definition, list):
            self.spot_definition = [self.spot_definition] if self.spot_definition is not None else []
        self.spot_definition = [v if isinstance(v, SpotDefinitionEnum) else SpotDefinitionEnum(v) for v in self.spot_definition]

        self._normalize_inlined_as_list(slot_name="focus_offset", slot_type=Quantity, key_name="value", keyed=False)

        if self.beam_intensity_profile is not None and not isinstance(self.beam_intensity_profile, BeamProfileEnum):
            self.beam_intensity_profile = BeamProfileEnum(self.beam_intensity_profile)

        self._normalize_inlined_as_list(slot_name="laser_pulse_energy", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="laser_pulse_duration", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="laser_pulse_frequency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="accelerating_voltage", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="beam_current", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="beam_spot_diameter", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="beam_deflection_frequency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="chamber_pressure", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="travel_speed", slot_type=Quantity, key_name="value", keyed=False)

        if self.toolpath_program is not None and not isinstance(self.toolpath_program, Document):
            self.toolpath_program = Document(**as_dict(self.toolpath_program))

        if self.deposition_strategy is not None and not isinstance(self.deposition_strategy, DepositionStrategyEnum):
            self.deposition_strategy = DepositionStrategyEnum(self.deposition_strategy)

        self._normalize_inlined_as_list(slot_name="layer_rotation_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.start_point_rule is not None and not isinstance(self.start_point_rule, str):
            self.start_point_rule = str(self.start_point_rule)

        self._normalize_inlined_as_list(slot_name="oscillation_amplitude", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="oscillation_frequency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="hatch_distance", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="track_overlap", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="programmed_layer_height", slot_type=Quantity, key_name="value", keyed=False)

        if self.slicing_method is not None and not isinstance(self.slicing_method, DefinedTerm):
            self.slicing_method = DefinedTerm(**as_dict(self.slicing_method))

        if self.number_of_layers is not None and not isinstance(self.number_of_layers, int):
            self.number_of_layers = int(self.number_of_layers)

        self._normalize_inlined_as_list(slot_name="torch_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.deposition_orientation is not None and not isinstance(self.deposition_orientation, DepositionOrientationEnum):
            self.deposition_orientation = DepositionOrientationEnum(self.deposition_orientation)

        if self.target_geometry is not None and not isinstance(self.target_geometry, Document):
            self.target_geometry = Document(**as_dict(self.target_geometry))

        if self.bead_sequence is not None and not isinstance(self.bead_sequence, str):
            self.bead_sequence = str(self.bead_sequence)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SupportSpecification(YAMLRoot):
    """
    Support structures between platform and part or under overhangs.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["SupportSpecification"]
    class_class_curie: ClassVar[str] = "dp_mse:SupportSpecification"
    class_name: ClassVar[str] = "SupportSpecification"
    class_model_uri: ClassVar[URIRef] = DP_MSE.SupportSpecification

    support_type: Optional[Union[str, "SupportTypeEnum"]] = None
    support_height: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    support_spacing: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    support_contact_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    support_removal_method: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.support_type is not None and not isinstance(self.support_type, SupportTypeEnum):
            self.support_type = SupportTypeEnum(self.support_type)

        self._normalize_inlined_as_list(slot_name="support_height", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="support_spacing", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="support_contact_diameter", slot_type=Quantity, key_name="value", keyed=False)

        if self.support_removal_method is not None and not isinstance(self.support_removal_method, str):
            self.support_removal_method = str(self.support_removal_method)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AtmosphereSettingsMixin(YAMLRoot):
    """
    Shielding gas, gas flows, purity and atmosphere limits of a deposition plan.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["AtmosphereSettingsMixin"]
    class_class_curie: ClassVar[str] = "dp_mse:AtmosphereSettingsMixin"
    class_name: ClassVar[str] = "AtmosphereSettingsMixin"
    class_model_uri: ClassVar[URIRef] = DP_MSE.AtmosphereSettingsMixin

    shielding_gas: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    shielding_gas_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    gas_purity: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    gas_postflow_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    oxygen_limit: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    moisture_limit: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    build_environment: Optional[Union[str, "BuildEnvironmentEnum"]] = None
    additional_shielding: Optional[str] = None
    gas_supply_pressure: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="shielding_gas", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="shielding_gas_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="gas_purity", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="gas_postflow_time", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="oxygen_limit", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="moisture_limit", slot_type=Quantity, key_name="value", keyed=False)

        if self.build_environment is not None and not isinstance(self.build_environment, BuildEnvironmentEnum):
            self.build_environment = BuildEnvironmentEnum(self.build_environment)

        if self.additional_shielding is not None and not isinstance(self.additional_shielding, str):
            self.additional_shielding = str(self.additional_shielding)

        self._normalize_inlined_as_list(slot_name="gas_supply_pressure", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ThermalManagementSettingsMixin(YAMLRoot):
    """
    Interpass control, dwell, preheat and cooling settings of a deposition plan.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["ThermalManagementSettingsMixin"]
    class_class_curie: ClassVar[str] = "dp_mse:ThermalManagementSettingsMixin"
    class_name: ClassVar[str] = "ThermalManagementSettingsMixin"
    class_model_uri: ClassVar[URIRef] = DP_MSE.ThermalManagementSettingsMixin

    interpass_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    interlayer_dwell_logic: Optional[Union[str, "DwellLogicEnum"]] = None
    interlayer_dwell_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    preheat_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    coolant_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    substrate_insulation: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="interpass_temperature", slot_type=Quantity, key_name="value", keyed=False)

        if self.interlayer_dwell_logic is not None and not isinstance(self.interlayer_dwell_logic, DwellLogicEnum):
            self.interlayer_dwell_logic = DwellLogicEnum(self.interlayer_dwell_logic)

        self._normalize_inlined_as_list(slot_name="interlayer_dwell_time", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="preheat_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="coolant_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="substrate_insulation", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class WireFeedSettingsMixin(YAMLRoot):
    """
    Wire-feed settings for arc, laser-wire and electron-beam wire processes.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["WireFeedSettingsMixin"]
    class_class_curie: ClassVar[str] = "dp_mse:WireFeedSettingsMixin"
    class_name: ClassVar[str] = "WireFeedSettingsMixin"
    class_model_uri: ClassVar[URIRef] = DP_MSE.WireFeedSettingsMixin

    wire_feed_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    wire_feed_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    wire_feed_direction: Optional[Union[str, "WireFeedDirectionEnum"]] = None
    wire_tip_position: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="wire_feed_speed", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="wire_feed_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.wire_feed_direction is not None and not isinstance(self.wire_feed_direction, WireFeedDirectionEnum):
            self.wire_feed_direction = WireFeedDirectionEnum(self.wire_feed_direction)

        self._normalize_inlined_as_list(slot_name="wire_tip_position", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PowderFeedSettingsMixin(YAMLRoot):
    """
    Powder-feed and nozzle-gas settings for laser powder DED.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["PowderFeedSettingsMixin"]
    class_class_curie: ClassVar[str] = "dp_mse:PowderFeedSettingsMixin"
    class_name: ClassVar[str] = "PowderFeedSettingsMixin"
    class_model_uri: ClassVar[URIRef] = DP_MSE.PowderFeedSettingsMixin

    powder_feed_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    powder_feeder_setpoint: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    feeder_calibration: Optional[Union[str, DeviceConfigurationId]] = None
    carrier_gas: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    carrier_gas_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    secondary_gas_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    optics_protection_gas_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    working_distance: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    powder_focus_offset: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    powder_spot_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="powder_feed_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="powder_feeder_setpoint", slot_type=Quantity, key_name="value", keyed=False)

        if self.feeder_calibration is not None and not isinstance(self.feeder_calibration, DeviceConfigurationId):
            self.feeder_calibration = DeviceConfigurationId(self.feeder_calibration)

        self._normalize_inlined_as_list(slot_name="carrier_gas", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="carrier_gas_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="secondary_gas_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="optics_protection_gas_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="working_distance", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="powder_focus_offset", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="powder_spot_diameter", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GrindingWheel(YAMLRoot):
    """
    Inlined specification of a grinding wheel, as given by the wheel designation.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["GrindingWheel"]
    class_class_curie: ClassVar[str] = "dp_mse:GrindingWheel"
    class_name: ClassVar[str] = "GrindingWheel"
    class_model_uri: ClassVar[URIRef] = DP_MSE.GrindingWheel

    abrasive_type: Optional[str] = None
    grain_size_designation: Optional[str] = None
    grain_concentration: Optional[str] = None
    wheel_bond: Optional[str] = None
    wheel_shape: Optional[str] = None
    wheel_dimensions: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.abrasive_type is not None and not isinstance(self.abrasive_type, str):
            self.abrasive_type = str(self.abrasive_type)

        if self.grain_size_designation is not None and not isinstance(self.grain_size_designation, str):
            self.grain_size_designation = str(self.grain_size_designation)

        if self.grain_concentration is not None and not isinstance(self.grain_concentration, str):
            self.grain_concentration = str(self.grain_concentration)

        if self.wheel_bond is not None and not isinstance(self.wheel_bond, str):
            self.wheel_bond = str(self.wheel_bond)

        if self.wheel_shape is not None and not isinstance(self.wheel_shape, str):
            self.wheel_shape = str(self.wheel_shape)

        if self.wheel_dimensions is not None and not isinstance(self.wheel_dimensions, str):
            self.wheel_dimensions = str(self.wheel_dimensions)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DressingSpecification(YAMLRoot):
    """
    Inlined record of how the wheel was trued and dressed.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["DressingSpecification"]
    class_class_curie: ClassVar[str] = "dp_mse:DressingSpecification"
    class_name: ClassVar[str] = "DressingSpecification"
    class_model_uri: ClassVar[URIRef] = DP_MSE.DressingSpecification

    dressing_tool: Optional[str] = None
    dressing_depth: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    dressing_feed_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    dressing_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    dressing_interval: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.dressing_tool is not None and not isinstance(self.dressing_tool, str):
            self.dressing_tool = str(self.dressing_tool)

        self._normalize_inlined_as_list(slot_name="dressing_depth", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="dressing_feed_speed", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="dressing_speed", slot_type=Quantity, key_name="value", keyed=False)

        if self.dressing_interval is not None and not isinstance(self.dressing_interval, str):
            self.dressing_interval = str(self.dressing_interval)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CaseHardeningSpecification(YAMLRoot):
    """
    Specification of a case-hardening treatment inlined in a HeatTreatmentProcedure; the time–temperature schedule
    stays in the heat-treatment segments.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["CaseHardeningSpecification"]
    class_class_curie: ClassVar[str] = "dp_mse:CaseHardeningSpecification"
    class_name: ClassVar[str] = "CaseHardeningSpecification"
    class_model_uri: ClassVar[URIRef] = DP_MSE.CaseHardeningSpecification

    case_hardening_variant: Optional[Union[str, "CaseHardeningVariantEnum"]] = None
    case_hardening_depth: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    case_depth_threshold_hardness: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    target_surface_hardness: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.case_hardening_variant is not None and not isinstance(self.case_hardening_variant, CaseHardeningVariantEnum):
            self.case_hardening_variant = CaseHardeningVariantEnum(self.case_hardening_variant)

        self._normalize_inlined_as_list(slot_name="case_hardening_depth", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="case_depth_threshold_hardness", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="target_surface_hardness", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HeatTreatmentSegment(YAMLRoot):
    """
    One segment of a heat-treatment recipe.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["HeatTreatmentSegment"]
    class_class_curie: ClassVar[str] = "dp_mse:HeatTreatmentSegment"
    class_name: ClassVar[str] = "HeatTreatmentSegment"
    class_model_uri: ClassVar[URIRef] = DP_MSE.HeatTreatmentSegment

    segment_kind: Optional[Union[str, "SegmentKindEnum"]] = None
    target_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    temperature_change_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    holding_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    cooling_medium: Optional[Union[str, "CoolingMediumEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.segment_kind is not None and not isinstance(self.segment_kind, SegmentKindEnum):
            self.segment_kind = SegmentKindEnum(self.segment_kind)

        self._normalize_inlined_as_list(slot_name="target_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="temperature_change_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="holding_time", slot_type=Quantity, key_name="value", keyed=False)

        if self.cooling_medium is not None and not isinstance(self.cooling_medium, CoolingMediumEnum):
            self.cooling_medium = CoolingMediumEnum(self.cooling_medium)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MachineLog(YAMLRoot):
    """
    The record a machine writes itself during a run (chamber pressure, temperatures, beam or laser state, phase
    durations, recoater and powder-dosing sensors), kept as exported and with the list of its variables. Inlined in a
    ProcessMonitoring.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["MachineLog"]
    class_class_curie: ClassVar[str] = "dp_mse:MachineLog"
    class_name: ClassVar[str] = "MachineLog"
    class_model_uri: ClassVar[URIRef] = DP_MSE.MachineLog

    log_source: Optional[str] = None
    logged_variable: Optional[Union[str, list[str]]] = empty_list()
    log_index: Optional[str] = None
    log_file: Optional[Union[dict, "Document"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.log_source is not None and not isinstance(self.log_source, str):
            self.log_source = str(self.log_source)

        if not isinstance(self.logged_variable, list):
            self.logged_variable = [self.logged_variable] if self.logged_variable is not None else []
        self.logged_variable = [v if isinstance(v, str) else str(v) for v in self.logged_variable]

        if self.log_index is not None and not isinstance(self.log_index, str):
            self.log_index = str(self.log_index)

        if self.log_file is not None and not isinstance(self.log_file, Document):
            self.log_file = Document(**as_dict(self.log_file))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StatisticalMonitoring(YAMLRoot):
    """
    Evaluation of monitored signals against a control region learnt from reference runs, raising alarms during the
    run. Inlined in a ProcessMonitoring; the alarms are derived results.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["StatisticalMonitoring"]
    class_class_curie: ClassVar[str] = "dp_mse:StatisticalMonitoring"
    class_name: ClassVar[str] = "StatisticalMonitoring"
    class_model_uri: ClassVar[URIRef] = DP_MSE.StatisticalMonitoring

    monitored_signals: Optional[Union[str, list[str]]] = empty_list()
    monitoring_method: Optional[Union[dict, "DefinedTerm"]] = None
    reference_runs: Optional[Union[Union[str, DatasetId], list[Union[str, DatasetId]]]] = empty_list()
    control_limit: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    raised_alarms: Optional[Union[Union[dict, ProcessEvent], list[Union[dict, ProcessEvent]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if not isinstance(self.monitored_signals, list):
            self.monitored_signals = [self.monitored_signals] if self.monitored_signals is not None else []
        self.monitored_signals = [v if isinstance(v, str) else str(v) for v in self.monitored_signals]

        if self.monitoring_method is not None and not isinstance(self.monitoring_method, DefinedTerm):
            self.monitoring_method = DefinedTerm(**as_dict(self.monitoring_method))

        if not isinstance(self.reference_runs, list):
            self.reference_runs = [self.reference_runs] if self.reference_runs is not None else []
        self.reference_runs = [v if isinstance(v, DatasetId) else DatasetId(v) for v in self.reference_runs]

        self._normalize_inlined_as_list(slot_name="control_limit", slot_type=Quantity, key_name="value", keyed=False)

        if not isinstance(self.raised_alarms, list):
            self.raised_alarms = [self.raised_alarms] if self.raised_alarms is not None else []
        self.raised_alarms = [v if isinstance(v, ProcessEvent) else ProcessEvent(**as_dict(v)) for v in self.raised_alarms]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FringeProjectionSettings(YAMLRoot):
    """
    Inlined settings of a fringe-projection (structured-light) measurement, held by the sensor configuration. Working
    distance, filter band and exposure reuse SensorConfiguration terms.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["FringeProjectionSettings"]
    class_class_curie: ClassVar[str] = "dp_mse:FringeProjectionSettings"
    class_name: ClassVar[str] = "FringeProjectionSettings"
    class_model_uri: ClassVar[URIRef] = DP_MSE.FringeProjectionSettings

    projection_wavelength: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    fringe_sequence: Optional[str] = None
    camera_lens_type: Optional[str] = None
    triangulation_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    protective_window: Optional[str] = None
    verification_measurement: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="projection_wavelength", slot_type=Quantity, key_name="value", keyed=False)

        if self.fringe_sequence is not None and not isinstance(self.fringe_sequence, str):
            self.fringe_sequence = str(self.fringe_sequence)

        if self.camera_lens_type is not None and not isinstance(self.camera_lens_type, str):
            self.camera_lens_type = str(self.camera_lens_type)

        self._normalize_inlined_as_list(slot_name="triangulation_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.protective_window is not None and not isinstance(self.protective_window, str):
            self.protective_window = str(self.protective_window)

        if self.verification_measurement is not None and not isinstance(self.verification_measurement, str):
            self.verification_measurement = str(self.verification_measurement)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TensileTestSettingsMixin(YAMLRoot):
    """
    The named tensile-test settings (catalogue TC2); used by TensileTestProcedure.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["TensileTestSettingsMixin"]
    class_class_curie: ClassVar[str] = "dp_mse:TensileTestSettingsMixin"
    class_name: ClassVar[str] = "TensileTestSettingsMixin"
    class_model_uri: ClassVar[URIRef] = DP_MSE.TensileTestSettingsMixin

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
class LoadStage(YAMLRoot):
    """
    One stage of a test schedule, the test counterpart of a layer block.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["LoadStage"]
    class_class_curie: ClassVar[str] = "dp_mse:LoadStage"
    class_name: ClassVar[str] = "LoadStage"
    class_model_uri: ClassVar[URIRef] = DP_MSE.LoadStage

    is_running_in: Optional[Union[bool, Bool]] = None
    stage_load: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    stage_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    stage_duration: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    evaluation_window: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.is_running_in is not None and not isinstance(self.is_running_in, Bool):
            self.is_running_in = Bool(self.is_running_in)

        self._normalize_inlined_as_list(slot_name="stage_load", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="stage_speed", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="stage_duration", slot_type=Quantity, key_name="value", keyed=False)

        if self.evaluation_window is not None and not isinstance(self.evaluation_window, str):
            self.evaluation_window = str(self.evaluation_window)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TestAssembly(YAMLRoot):
    """
    Assembly of parts tested together in a component rig; only one part may be the specimen.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["TestAssembly"]
    class_class_curie: ClassVar[str] = "dp_mse:TestAssembly"
    class_name: ClassVar[str] = "TestAssembly"
    class_model_uri: ClassVar[URIRef] = DP_MSE.TestAssembly

    test_part: Optional[Union[str, WorkpieceId]] = None
    standard_parts: Optional[Union[str, list[str]]] = empty_list()
    part_modifications: Optional[str] = None
    mounting_position: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.test_part is not None and not isinstance(self.test_part, WorkpieceId):
            self.test_part = WorkpieceId(self.test_part)

        if not isinstance(self.standard_parts, list):
            self.standard_parts = [self.standard_parts] if self.standard_parts is not None else []
        self.standard_parts = [v if isinstance(v, str) else str(v) for v in self.standard_parts]

        if self.part_modifications is not None and not isinstance(self.part_modifications, str):
            self.part_modifications = str(self.part_modifications)

        if self.mounting_position is not None and not isinstance(self.mounting_position, str):
            self.mounting_position = str(self.mounting_position)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HotMeasurementConditions(YAMLRoot):
    """
    Inlined record of a measurement on a hot workpiece. The temperature source reuses thermographic_camera and
    emissivity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["HotMeasurementConditions"]
    class_class_curie: ClassVar[str] = "dp_mse:HotMeasurementConditions"
    class_name: ClassVar[str] = "HotMeasurementConditions"
    class_model_uri: ClassVar[URIRef] = DP_MSE.HotMeasurementConditions

    workpiece_temperature_at_measurement: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    time_after_previous_step: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    refractive_index_field_handling: Optional[str] = None
    shrinkage_correction: Optional[str] = None
    emissivity: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="workpiece_temperature_at_measurement", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="time_after_previous_step", slot_type=Quantity, key_name="value", keyed=False)

        if self.refractive_index_field_handling is not None and not isinstance(self.refractive_index_field_handling, str):
            self.refractive_index_field_handling = str(self.refractive_index_field_handling)

        if self.shrinkage_correction is not None and not isinstance(self.shrinkage_correction, str):
            self.shrinkage_correction = str(self.shrinkage_correction)

        self._normalize_inlined_as_list(slot_name="emissivity", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ResidualStressResult(YAMLRoot):
    """
    Inlined record attached to a residual-stress value. It states what the value is an average of; the phase and
    reflection reuse measured_reflection.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["ResidualStressResult"]
    class_class_curie: ClassVar[str] = "dp_mse:ResidualStressResult"
    class_name: ClassVar[str] = "ResidualStressResult"
    class_model_uri: ClassVar[URIRef] = DP_MSE.ResidualStressResult

    stress_kind: Optional[Union[str, "ResidualStressKindEnum"]] = None
    stress_component: Optional[str] = None
    information_depth: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    information_depth_definition: Optional[str] = None
    layer_removal_correction: Optional[str] = None
    prior_load_cycles: Optional[int] = None
    prior_stress_amplitude: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    measured_reflection: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.stress_kind is not None and not isinstance(self.stress_kind, ResidualStressKindEnum):
            self.stress_kind = ResidualStressKindEnum(self.stress_kind)

        if self.stress_component is not None and not isinstance(self.stress_component, str):
            self.stress_component = str(self.stress_component)

        self._normalize_inlined_as_list(slot_name="information_depth", slot_type=Quantity, key_name="value", keyed=False)

        if self.information_depth_definition is not None and not isinstance(self.information_depth_definition, str):
            self.information_depth_definition = str(self.information_depth_definition)

        if self.layer_removal_correction is not None and not isinstance(self.layer_removal_correction, str):
            self.layer_removal_correction = str(self.layer_removal_correction)

        if self.prior_load_cycles is not None and not isinstance(self.prior_load_cycles, int):
            self.prior_load_cycles = int(self.prior_load_cycles)

        self._normalize_inlined_as_list(slot_name="prior_stress_amplitude", slot_type=Quantity, key_name="value", keyed=False)

        if self.measured_reflection is not None and not isinstance(self.measured_reflection, str):
            self.measured_reflection = str(self.measured_reflection)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class EnergyDispersiveDiffractionSettings(YAMLRoot):
    """
    Inlined settings of an energy-dispersive diffraction measurement in a DiffractionProcedure. Tube current and
    counting time reuse the DiffractionProcedure terms.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["EnergyDispersiveDiffractionSettings"]
    class_class_curie: ClassVar[str] = "dp_mse:EnergyDispersiveDiffractionSettings"
    class_name: ClassVar[str] = "EnergyDispersiveDiffractionSettings"
    class_model_uri: ClassVar[URIRef] = DP_MSE.EnergyDispersiveDiffractionSettings

    fixed_diffraction_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_optics: Optional[str] = None
    energy_detector: Optional[str] = None
    detector_dead_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    energy_calibration: Optional[str] = None
    evaluated_reflections: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="fixed_diffraction_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.beam_optics is not None and not isinstance(self.beam_optics, str):
            self.beam_optics = str(self.beam_optics)

        if self.energy_detector is not None and not isinstance(self.energy_detector, str):
            self.energy_detector = str(self.energy_detector)

        self._normalize_inlined_as_list(slot_name="detector_dead_time", slot_type=Quantity, key_name="value", keyed=False)

        if self.energy_calibration is not None and not isinstance(self.energy_calibration, str):
            self.energy_calibration = str(self.energy_calibration)

        if not isinstance(self.evaluated_reflections, list):
            self.evaluated_reflections = [self.evaluated_reflections] if self.evaluated_reflections is not None else []
        self.evaluated_reflections = [v if isinstance(v, str) else str(v) for v in self.evaluated_reflections]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RateSegment(YAMLRoot):
    """
    One segment of a test-rate schedule, with the point at which it starts.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["RateSegment"]
    class_class_curie: ClassVar[str] = "dp_mse:RateSegment"
    class_name: ClassVar[str] = "RateSegment"
    class_model_uri: ClassVar[URIRef] = DP_MSE.RateSegment

    switching_point: Optional[str] = None
    test_rate_control: Optional[Union[str, "TestRateControlEnum"]] = None
    test_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.switching_point is not None and not isinstance(self.switching_point, str):
            self.switching_point = str(self.switching_point)

        if self.test_rate_control is not None and not isinstance(self.test_rate_control, TestRateControlEnum):
            self.test_rate_control = TestRateControlEnum(self.test_rate_control)

        self._normalize_inlined_as_list(slot_name="test_rate", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SimulationCoupling(YAMLRoot):
    """
    Inlined record of one link in a chain of models, held by the receiving SimulationProcedure.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DP_MSE["SimulationCoupling"]
    class_class_curie: ClassVar[str] = "dp_mse:SimulationCoupling"
    class_name: ClassVar[str] = "SimulationCoupling"
    class_model_uri: ClassVar[URIRef] = DP_MSE.SimulationCoupling

    upstream_result: Optional[Union[str, DatasetId]] = None
    transferred_quantity: Optional[Union[dict[Union[str, DefinedTermId], Union[dict, "DefinedTerm"]], list[Union[dict, "DefinedTerm"]]]] = empty_dict()
    transfer_method: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.upstream_result is not None and not isinstance(self.upstream_result, DatasetId):
            self.upstream_result = DatasetId(self.upstream_result)

        self._normalize_inlined_as_list(slot_name="transferred_quantity", slot_type=DefinedTerm, key_name="id", keyed=True)

        if self.transfer_method is not None and not isinstance(self.transfer_method, str):
            self.transfer_method = str(self.transfer_method)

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Activity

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Agent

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.AgenticEntity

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Catalogue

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.CatalogueRecord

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Checksum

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.ClassifierMixin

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.DataGeneratingActivity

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.ProcessMonitoring

    id: Union[str, ProcessMonitoringId] = None
    investigated_property: Optional[Union[dict[Union[str, DefinedTermId], Union[dict, "DefinedTerm"]], list[Union[dict, "DefinedTerm"]]]] = empty_dict()
    spatial_registration_method: Optional[str] = None
    time_synchronisation: Optional[str] = None
    data_quality_annotations: Optional[Union[Union[dict, ProcessEvent], list[Union[dict, ProcessEvent]]]] = empty_list()
    machine_logs: Optional[Union[Union[dict, MachineLog], list[Union[dict, MachineLog]]]] = empty_list()
    statistical_monitoring: Optional[Union[Union[dict, StatisticalMonitoring], list[Union[dict, StatisticalMonitoring]]]] = empty_list()
    evaluated_activity: Optional[Union[dict[Union[str, ManufacturingProcessId], Union[dict, "ManufacturingProcess"]], list[Union[dict, "ManufacturingProcess"]]]] = empty_dict()
    realized_plan: Optional[Union[dict, "Procedure"]] = None
    has_quantitative_attribute: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    started_at_time: Optional[Union[str, XSDDateTime]] = None
    ended_at_time: Optional[Union[str, XSDDateTime]] = None
    precedes: Optional[Union[Union[str, ActivityId], list[Union[str, ActivityId]]]] = empty_list()
    used_machine: Optional[Union[Union[str, MachineId], list[Union[str, MachineId]]]] = empty_list()
    used_tool: Optional[Union[Union[str, ToolId], list[Union[str, ToolId]]]] = empty_list()
    uses_configuration: Optional[Union[dict[Union[str, DeviceConfigurationId], Union[dict, "DeviceConfiguration"]], list[Union[dict, "DeviceConfiguration"]]]] = empty_dict()
    machine_condition: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ProcessMonitoringId):
            self.id = ProcessMonitoringId(self.id)

        self._normalize_inlined_as_list(slot_name="investigated_property", slot_type=DefinedTerm, key_name="id", keyed=True)

        if self.spatial_registration_method is not None and not isinstance(self.spatial_registration_method, str):
            self.spatial_registration_method = str(self.spatial_registration_method)

        if self.time_synchronisation is not None and not isinstance(self.time_synchronisation, str):
            self.time_synchronisation = str(self.time_synchronisation)

        if not isinstance(self.data_quality_annotations, list):
            self.data_quality_annotations = [self.data_quality_annotations] if self.data_quality_annotations is not None else []
        self.data_quality_annotations = [v if isinstance(v, ProcessEvent) else ProcessEvent(**as_dict(v)) for v in self.data_quality_annotations]

        if not isinstance(self.machine_logs, list):
            self.machine_logs = [self.machine_logs] if self.machine_logs is not None else []
        self.machine_logs = [v if isinstance(v, MachineLog) else MachineLog(**as_dict(v)) for v in self.machine_logs]

        if not isinstance(self.statistical_monitoring, list):
            self.statistical_monitoring = [self.statistical_monitoring] if self.statistical_monitoring is not None else []
        self.statistical_monitoring = [v if isinstance(v, StatisticalMonitoring) else StatisticalMonitoring(**as_dict(v)) for v in self.statistical_monitoring]

        self._normalize_inlined_as_list(slot_name="evaluated_activity", slot_type=ManufacturingProcess, key_name="id", keyed=True)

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

        if self.machine_condition is not None and not isinstance(self.machine_condition, str):
            self.machine_condition = str(self.machine_condition)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ServiceMonitoring(DataGeneratingActivity):
    """
    Recording of signals while a part is in use, by a sensor integrated into it or attached to it (structural health
    monitoring). The part is the input entity; its integrated sensor links the record to the manufacturing data.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Activity"]
    class_class_curie: ClassVar[str] = "prov:Activity"
    class_name: ClassVar[str] = "ServiceMonitoring"
    class_model_uri: ClassVar[URIRef] = DP_MSE.ServiceMonitoring

    id: Union[str, ServiceMonitoringId] = None
    service_conditions: Optional[str] = None
    evaluated_entity: Optional[Union[dict[Union[str, WorkpieceId], Union[dict, "Workpiece"]], list[Union[dict, "Workpiece"]]]] = empty_dict()
    realized_plan: Optional[Union[dict, "Procedure"]] = None
    has_quantitative_attribute: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    started_at_time: Optional[Union[str, XSDDateTime]] = None
    ended_at_time: Optional[Union[str, XSDDateTime]] = None
    precedes: Optional[Union[Union[str, ActivityId], list[Union[str, ActivityId]]]] = empty_list()
    used_machine: Optional[Union[Union[str, MachineId], list[Union[str, MachineId]]]] = empty_list()
    used_tool: Optional[Union[Union[str, ToolId], list[Union[str, ToolId]]]] = empty_list()
    uses_configuration: Optional[Union[dict[Union[str, DeviceConfigurationId], Union[dict, "DeviceConfiguration"]], list[Union[dict, "DeviceConfiguration"]]]] = empty_dict()
    machine_condition: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ServiceMonitoringId):
            self.id = ServiceMonitoringId(self.id)

        if self.service_conditions is not None and not isinstance(self.service_conditions, str):
            self.service_conditions = str(self.service_conditions)

        self._normalize_inlined_as_list(slot_name="evaluated_entity", slot_type=Workpiece, key_name="id", keyed=True)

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

        if self.machine_condition is not None and not isinstance(self.machine_condition, str):
            self.machine_condition = str(self.machine_condition)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Characterization(DataGeneratingActivity):
    """
    A test or measurement on a workpiece or specimen. It carries what all techniques share (laboratory, number of
    specimens, validity, laboratory temperature, analysis software); the technique-specific settings go into its
    realized Procedure.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Activity"]
    class_class_curie: ClassVar[str] = "prov:Activity"
    class_name: ClassVar[str] = "Characterization"
    class_model_uri: ClassVar[URIRef] = DP_MSE.Characterization

    id: Union[str, CharacterizationId] = None
    record_type: Optional[str] = None
    investigated_property: Optional[Union[dict[Union[str, DefinedTermId], Union[dict, "DefinedTerm"]], list[Union[dict, "DefinedTerm"]]]] = empty_dict()
    laboratory: Optional[Union[dict, Agent]] = None
    number_of_specimens: Optional[int] = None
    test_validity: Optional[Union[str, "TestValidityEnum"]] = None
    laboratory_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    analysis_software: Optional[str] = None
    hot_measurement_conditions: Optional[Union[dict, HotMeasurementConditions]] = None
    residual_stress_results: Optional[Union[Union[dict, ResidualStressResult], list[Union[dict, ResidualStressResult]]]] = empty_list()
    evaluated_entity: Optional[Union[dict[Union[str, EvaluatedEntityId], Union[dict, "EvaluatedEntity"]], list[Union[dict, "EvaluatedEntity"]]]] = empty_dict()
    realized_plan: Optional[Union[dict, "Procedure"]] = None
    has_quantitative_attribute: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    started_at_time: Optional[Union[str, XSDDateTime]] = None
    ended_at_time: Optional[Union[str, XSDDateTime]] = None
    precedes: Optional[Union[Union[str, ActivityId], list[Union[str, ActivityId]]]] = empty_list()
    used_machine: Optional[Union[Union[str, MachineId], list[Union[str, MachineId]]]] = empty_list()
    used_tool: Optional[Union[Union[str, ToolId], list[Union[str, ToolId]]]] = empty_list()
    uses_configuration: Optional[Union[dict[Union[str, DeviceConfigurationId], Union[dict, "DeviceConfiguration"]], list[Union[dict, "DeviceConfiguration"]]]] = empty_dict()
    machine_condition: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CharacterizationId):
            self.id = CharacterizationId(self.id)

        self.record_type = str(self.class_name)

        self._normalize_inlined_as_list(slot_name="investigated_property", slot_type=DefinedTerm, key_name="id", keyed=True)

        if self.laboratory is not None and not isinstance(self.laboratory, Agent):
            self.laboratory = Agent(**as_dict(self.laboratory))

        if self.number_of_specimens is not None and not isinstance(self.number_of_specimens, int):
            self.number_of_specimens = int(self.number_of_specimens)

        if self.test_validity is not None and not isinstance(self.test_validity, TestValidityEnum):
            self.test_validity = TestValidityEnum(self.test_validity)

        self._normalize_inlined_as_list(slot_name="laboratory_temperature", slot_type=Quantity, key_name="value", keyed=False)

        if self.analysis_software is not None and not isinstance(self.analysis_software, str):
            self.analysis_software = str(self.analysis_software)

        if self.hot_measurement_conditions is not None and not isinstance(self.hot_measurement_conditions, HotMeasurementConditions):
            self.hot_measurement_conditions = HotMeasurementConditions(**as_dict(self.hot_measurement_conditions))

        if not isinstance(self.residual_stress_results, list):
            self.residual_stress_results = [self.residual_stress_results] if self.residual_stress_results is not None else []
        self.residual_stress_results = [v if isinstance(v, ResidualStressResult) else ResidualStressResult(**as_dict(v)) for v in self.residual_stress_results]

        self._normalize_inlined_as_list(slot_name="evaluated_entity", slot_type=EvaluatedEntity, key_name="id", keyed=True)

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

        if self.machine_condition is not None and not isinstance(self.machine_condition, str):
            self.machine_condition = str(self.machine_condition)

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.TensileTest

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
class Simulation(DataGeneratingActivity):
    """
    A simulation run that produces data about a manufacturing process, a workpiece or a material. It realizes a
    SimulationProcedure and is carried out by software.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Activity"]
    class_class_curie: ClassVar[str] = "prov:Activity"
    class_name: ClassVar[str] = "Simulation"
    class_model_uri: ClassVar[URIRef] = DP_MSE.Simulation

    id: Union[str, SimulationId] = None
    record_type: Optional[str] = None
    investigated_property: Optional[Union[dict[Union[str, DefinedTermId], Union[dict, "DefinedTerm"]], list[Union[dict, "DefinedTerm"]]]] = empty_dict()
    realized_plan: Optional[Union[dict, "SimulationProcedure"]] = None
    has_quantitative_attribute: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    started_at_time: Optional[Union[str, XSDDateTime]] = None
    ended_at_time: Optional[Union[str, XSDDateTime]] = None
    precedes: Optional[Union[Union[str, ActivityId], list[Union[str, ActivityId]]]] = empty_list()
    used_machine: Optional[Union[Union[str, MachineId], list[Union[str, MachineId]]]] = empty_list()
    used_tool: Optional[Union[Union[str, ToolId], list[Union[str, ToolId]]]] = empty_list()
    uses_configuration: Optional[Union[dict[Union[str, DeviceConfigurationId], Union[dict, "DeviceConfiguration"]], list[Union[dict, "DeviceConfiguration"]]]] = empty_dict()
    machine_condition: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SimulationId):
            self.id = SimulationId(self.id)

        self.record_type = str(self.class_name)

        self._normalize_inlined_as_list(slot_name="investigated_property", slot_type=DefinedTerm, key_name="id", keyed=True)

        if self.realized_plan is not None and not isinstance(self.realized_plan, SimulationProcedure):
            self.realized_plan = SimulationProcedure(**as_dict(self.realized_plan))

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

        if self.machine_condition is not None and not isinstance(self.machine_condition, str):
            self.machine_condition = str(self.machine_condition)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DataAnalysis(DataGeneratingActivity):
    """
    An Activity that evaluates the data produced by another Activity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Activity"]
    class_class_curie: ClassVar[str] = "prov:Activity"
    class_name: ClassVar[str] = "DataAnalysis"
    class_model_uri: ClassVar[URIRef] = DP_MSE.DataAnalysis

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.DataService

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Dataset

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.ProcessMonitoringDataset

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.CharacterizationDataset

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
class SimulationDataset(Dataset):
    """
    A dcat:Dataset produced by a Simulation, about the manufacturing process, workpiece or material that was simulated.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCAT["Dataset"]
    class_class_curie: ClassVar[str] = "dcat:Dataset"
    class_name: ClassVar[str] = "SimulationDataset"
    class_model_uri: ClassVar[URIRef] = DP_MSE.SimulationDataset

    id: Union[str, SimulationDatasetId] = None
    description: Union[str, list[str]] = None
    title: Union[str, list[str]] = None
    was_generated_by: Optional[Union[dict[Union[str, SimulationId], Union[dict, Simulation]], list[Union[dict, Simulation]]]] = empty_dict()
    is_about_activity: Optional[Union[dict[Union[str, ManufacturingProcessId], Union[dict, "ManufacturingProcess"]], list[Union[dict, "ManufacturingProcess"]]]] = empty_dict()
    is_about_entity: Optional[Union[dict[Union[str, EvaluatedEntityId], Union[dict, "EvaluatedEntity"]], list[Union[dict, "EvaluatedEntity"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SimulationDatasetId):
            self.id = SimulationDatasetId(self.id)

        self._normalize_inlined_as_list(slot_name="was_generated_by", slot_type=Simulation, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="is_about_activity", slot_type=ManufacturingProcess, key_name="id", keyed=True)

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.AnalysisDataset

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.DatasetSeries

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.DefinedTerm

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Device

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Machine

    id: Union[str, MachineId] = None
    firmware_version: Optional[str] = None
    has_part: Optional[Union[Union[str, DeviceId], list[Union[str, DeviceId]]]] = empty_list()
    has_quantitative_attribute: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    type: Optional[Union[dict, DefinedTerm]] = None
    manufacturer: Optional[str] = None
    model_name: Optional[str] = None
    serial_number: Optional[str] = None
    located_in: Optional[Union[dict, "Surrounding"]] = None
    capable_of: Optional[Union[dict[Union[str, DefinedTermId], Union[dict, DefinedTerm]], list[Union[dict, DefinedTerm]]]] = empty_dict()
    standard_configuration: Optional[Union[str, DeviceConfigurationId]] = None
    record_type: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MachineId):
            self.id = MachineId(self.id)

        if self.firmware_version is not None and not isinstance(self.firmware_version, str):
            self.firmware_version = str(self.firmware_version)

        if not isinstance(self.has_part, list):
            self.has_part = [self.has_part] if self.has_part is not None else []
        self.has_part = [v if isinstance(v, DeviceId) else DeviceId(v) for v in self.has_part]

        self._normalize_inlined_as_list(slot_name="has_quantitative_attribute", slot_type=Quantity, key_name="value", keyed=False)

        if self.type is not None and not isinstance(self.type, DefinedTerm):
            self.type = DefinedTerm(**as_dict(self.type))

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

        self.record_type = str(self.class_name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Tool(Device):
    """
    An entry in the tool list (torch, nozzle, processing head, contact tip, indenter, extensometer, grips). Can be
    mounted on a machine (part_of).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Agent"]
    class_class_curie: ClassVar[str] = "prov:Agent"
    class_name: ClassVar[str] = "Tool"
    class_model_uri: ClassVar[URIRef] = DP_MSE.Tool

    id: Union[str, ToolId] = None
    is_consumable: Optional[Union[bool, Bool]] = None
    part_of: Optional[Union[Union[str, DeviceId], list[Union[str, DeviceId]]]] = empty_list()
    has_quantitative_attribute: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    type: Optional[Union[dict, DefinedTerm]] = None
    manufacturer: Optional[str] = None
    model_name: Optional[str] = None
    serial_number: Optional[str] = None
    located_in: Optional[Union[dict, "Surrounding"]] = None
    capable_of: Optional[Union[dict[Union[str, DefinedTermId], Union[dict, DefinedTerm]], list[Union[dict, DefinedTerm]]]] = empty_dict()
    standard_configuration: Optional[Union[str, DeviceConfigurationId]] = None
    record_type: Optional[str] = None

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

        if self.type is not None and not isinstance(self.type, DefinedTerm):
            self.type = DefinedTerm(**as_dict(self.type))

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

        self.record_type = str(self.class_name)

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
class IntegratedSensor(Device):
    """
    A sensor placed into a part during its manufacture (cast in, inserted during an AM build) that stays part of it.
    Integration changes the sensor, so the calibration after integration is the one that holds for its data.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Agent"]
    class_class_curie: ClassVar[str] = "prov:Agent"
    class_name: ClassVar[str] = "IntegratedSensor"
    class_model_uri: ClassVar[URIRef] = DP_MSE.IntegratedSensor

    id: Union[str, IntegratedSensorId] = None
    integration_route: Optional[Union[dict, DefinedTerm]] = None
    integrated_during: Optional[Union[str, ActivityId]] = None
    sensor_location: Optional[Union[dict, LocationInPart]] = None
    insulation_and_connection: Optional[str] = None
    characteristics_before_integration: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    characteristics_after_integration: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    settling_cycles: Optional[int] = None
    type: Optional[Union[dict, DefinedTerm]] = None
    has_quantitative_attribute: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    calibration_date: Optional[Union[str, XSDDateTime]] = None
    calibration_method: Optional[str] = None
    calibration_reference: Optional[Union[dict, "Document"]] = None
    calibration_accuracy: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    topography_calibration: Optional[Union[dict, TopographyCalibration]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, IntegratedSensorId):
            self.id = IntegratedSensorId(self.id)

        if self.integration_route is not None and not isinstance(self.integration_route, DefinedTerm):
            self.integration_route = DefinedTerm(**as_dict(self.integration_route))

        if self.integrated_during is not None and not isinstance(self.integrated_during, ActivityId):
            self.integrated_during = ActivityId(self.integrated_during)

        if self.sensor_location is not None and not isinstance(self.sensor_location, LocationInPart):
            self.sensor_location = LocationInPart(**as_dict(self.sensor_location))

        if self.insulation_and_connection is not None and not isinstance(self.insulation_and_connection, str):
            self.insulation_and_connection = str(self.insulation_and_connection)

        self._normalize_inlined_as_list(slot_name="characteristics_before_integration", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="characteristics_after_integration", slot_type=Quantity, key_name="value", keyed=False)

        if self.settling_cycles is not None and not isinstance(self.settling_cycles, int):
            self.settling_cycles = int(self.settling_cycles)

        if self.type is not None and not isinstance(self.type, DefinedTerm):
            self.type = DefinedTerm(**as_dict(self.type))

        self._normalize_inlined_as_list(slot_name="has_quantitative_attribute", slot_type=Quantity, key_name="value", keyed=False)

        if self.calibration_date is not None and not isinstance(self.calibration_date, XSDDateTime):
            self.calibration_date = XSDDateTime(self.calibration_date)

        if self.calibration_method is not None and not isinstance(self.calibration_method, str):
            self.calibration_method = str(self.calibration_method)

        if self.calibration_reference is not None and not isinstance(self.calibration_reference, Document):
            self.calibration_reference = Document(**as_dict(self.calibration_reference))

        self._normalize_inlined_as_list(slot_name="calibration_accuracy", slot_type=Quantity, key_name="value", keyed=False)

        if self.topography_calibration is not None and not isinstance(self.topography_calibration, TopographyCalibration):
            self.topography_calibration = TopographyCalibration(**as_dict(self.topography_calibration))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CuttingTool(Tool):
    """
    A cutting tool in the tool list. It is a consumable (is_consumable); its use history belongs to each step or test
    that uses it. Referenced by cutting_tool.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Agent"]
    class_class_curie: ClassVar[str] = "prov:Agent"
    class_name: ClassVar[str] = "CuttingTool"
    class_model_uri: ClassVar[URIRef] = DP_MSE.CuttingTool

    id: Union[str, CuttingToolId] = None
    tool_kind: Optional[str] = None
    tool_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    number_of_cutting_edges: Optional[int] = None
    cutting_material: Optional[str] = None
    tool_coating: Optional[str] = None
    measured_edge_radius: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    tool_geometry_model: Optional[Union[dict, "Document"]] = None
    tool_state_at_start: Optional[str] = None
    tool_exchange_rule: Optional[str] = None
    tool_bending_stiffness: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    is_consumable: Optional[Union[bool, Bool]] = True

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CuttingToolId):
            self.id = CuttingToolId(self.id)

        if self.tool_kind is not None and not isinstance(self.tool_kind, str):
            self.tool_kind = str(self.tool_kind)

        self._normalize_inlined_as_list(slot_name="tool_diameter", slot_type=Quantity, key_name="value", keyed=False)

        if self.number_of_cutting_edges is not None and not isinstance(self.number_of_cutting_edges, int):
            self.number_of_cutting_edges = int(self.number_of_cutting_edges)

        if self.cutting_material is not None and not isinstance(self.cutting_material, str):
            self.cutting_material = str(self.cutting_material)

        if self.tool_coating is not None and not isinstance(self.tool_coating, str):
            self.tool_coating = str(self.tool_coating)

        self._normalize_inlined_as_list(slot_name="measured_edge_radius", slot_type=Quantity, key_name="value", keyed=False)

        if self.tool_geometry_model is not None and not isinstance(self.tool_geometry_model, Document):
            self.tool_geometry_model = Document(**as_dict(self.tool_geometry_model))

        if self.tool_state_at_start is not None and not isinstance(self.tool_state_at_start, str):
            self.tool_state_at_start = str(self.tool_state_at_start)

        if self.tool_exchange_rule is not None and not isinstance(self.tool_exchange_rule, str):
            self.tool_exchange_rule = str(self.tool_exchange_rule)

        self._normalize_inlined_as_list(slot_name="tool_bending_stiffness", slot_type=Quantity, key_name="value", keyed=False)

        if self.is_consumable is not None and not isinstance(self.is_consumable, Bool):
            self.is_consumable = Bool(self.is_consumable)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class Distribution(YAMLRoot):
    """
    See [DCAT-AP specs:Distribution](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Distribution)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCAT["Distribution"]
    class_class_curie: ClassVar[str] = "dcat:Distribution"
    class_name: ClassVar[str] = "Distribution"
    class_model_uri: ClassVar[URIRef] = DP_MSE.Distribution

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Entity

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
    A material input, described at lot level (wire lot, powder lot, substrate plate, strip or insert). The form goes
    into feedstock_form, the certificate values into chemical_composition and the attributes.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Entity"]
    class_class_curie: ClassVar[str] = "prov:Entity"
    class_name: ClassVar[str] = "Material"
    class_model_uri: ClassVar[URIRef] = DP_MSE.Material

    id: Union[str, MaterialId] = None
    material_designation: Optional[str] = None
    lot_number: Optional[str] = None
    supplier: Optional[str] = None
    certificate: Optional[Union[dict, "Document"]] = None
    feedstock_form: Optional[Union[str, "FeedstockFormEnum"]] = None
    wire_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    chemical_composition: Optional[Union[Union[dict, ChemicalComposition], list[Union[dict, ChemicalComposition]]]] = empty_list()
    delivery_condition: Optional[str] = None
    particle_size_range: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    particle_size_d50: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    particle_size_method: Optional[Union[str, "ParticleSizeMethodEnum"]] = None
    particle_morphology: Optional[Union[str, "ParticleMorphologyEnum"]] = None
    production_route: Optional[Union[str, "ProductionRouteEnum"]] = None
    reuse_count: Optional[int] = None
    virgin_fraction: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    record_type: Optional[str] = None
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

        if self.feedstock_form is not None and not isinstance(self.feedstock_form, FeedstockFormEnum):
            self.feedstock_form = FeedstockFormEnum(self.feedstock_form)

        self._normalize_inlined_as_list(slot_name="wire_diameter", slot_type=Quantity, key_name="value", keyed=False)

        if not isinstance(self.chemical_composition, list):
            self.chemical_composition = [self.chemical_composition] if self.chemical_composition is not None else []
        self.chemical_composition = [v if isinstance(v, ChemicalComposition) else ChemicalComposition(**as_dict(v)) for v in self.chemical_composition]

        if self.delivery_condition is not None and not isinstance(self.delivery_condition, str):
            self.delivery_condition = str(self.delivery_condition)

        self._normalize_inlined_as_list(slot_name="particle_size_range", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="particle_size_d50", slot_type=Quantity, key_name="value", keyed=False)

        if self.particle_size_method is not None and not isinstance(self.particle_size_method, ParticleSizeMethodEnum):
            self.particle_size_method = ParticleSizeMethodEnum(self.particle_size_method)

        if self.particle_morphology is not None and not isinstance(self.particle_morphology, ParticleMorphologyEnum):
            self.particle_morphology = ParticleMorphologyEnum(self.particle_morphology)

        if self.production_route is not None and not isinstance(self.production_route, ProductionRouteEnum):
            self.production_route = ProductionRouteEnum(self.production_route)

        if self.reuse_count is not None and not isinstance(self.reuse_count, int):
            self.reuse_count = int(self.reuse_count)

        self._normalize_inlined_as_list(slot_name="virgin_fraction", slot_type=Quantity, key_name="value", keyed=False)

        self.record_type = str(self.class_name)

        self._normalize_inlined_as_list(slot_name="has_quantitative_attribute", slot_type=Quantity, key_name="value", keyed=False)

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
class Lubricant(Material):
    """
    A material in the lubricant role, used as an input of a test or of a machining step. Lot number reuses lot_number.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Entity"]
    class_class_curie: ClassVar[str] = "prov:Entity"
    class_name: ClassVar[str] = "Lubricant"
    class_model_uri: ClassVar[URIRef] = DP_MSE.Lubricant

    id: Union[str, LubricantId] = None
    lubricant_designation: Optional[str] = None
    viscosity_grade: Optional[str] = None
    base_oil: Optional[Union[str, "BaseOilEnum"]] = None
    kinematic_viscosity: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    lubricant_density: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, LubricantId):
            self.id = LubricantId(self.id)

        if self.lubricant_designation is not None and not isinstance(self.lubricant_designation, str):
            self.lubricant_designation = str(self.lubricant_designation)

        if self.viscosity_grade is not None and not isinstance(self.viscosity_grade, str):
            self.viscosity_grade = str(self.viscosity_grade)

        if self.base_oil is not None and not isinstance(self.base_oil, BaseOilEnum):
            self.base_oil = BaseOilEnum(self.base_oil)

        self._normalize_inlined_as_list(slot_name="kinematic_viscosity", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="lubricant_density", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class EvaluatedActivity(Activity):
    """
    An activity or process that is being evaluated in a DataGeneratingActivity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Activity"]
    class_class_curie: ClassVar[str] = "prov:Activity"
    class_name: ClassVar[str] = "EvaluatedActivity"
    class_model_uri: ClassVar[URIRef] = DP_MSE.EvaluatedActivity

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
    Any production or preparation step (deposition, machining, heat treatment, specimen cutting, feedstock
    preparation). The kind goes into rdf_type/type; the settings into the realized Procedure.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Activity"]
    class_class_curie: ClassVar[str] = "prov:Activity"
    class_name: ClassVar[str] = "ManufacturingProcess"
    class_model_uri: ClassVar[URIRef] = DP_MSE.ManufacturingProcess

    id: Union[str, ManufacturingProcessId] = None
    record_type: Optional[str] = None
    used_material: Optional[Union[Union[str, MaterialId], list[Union[str, MaterialId]]]] = empty_list()
    used_workpiece: Optional[Union[Union[str, EvaluatedEntityId], list[Union[str, EvaluatedEntityId]]]] = empty_list()
    generated_item: Optional[Union[Union[str, EvaluatedEntityId], list[Union[str, EvaluatedEntityId]]]] = empty_list()
    realized_plan: Optional[Union[dict, "Procedure"]] = None
    part_of_design: Optional[Union[str, ExperimentalDesignId]] = None
    design_point: Optional[str] = None
    has_quantitative_attribute: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    started_at_time: Optional[Union[str, XSDDateTime]] = None
    ended_at_time: Optional[Union[str, XSDDateTime]] = None
    precedes: Optional[Union[Union[str, ActivityId], list[Union[str, ActivityId]]]] = empty_list()
    used_machine: Optional[Union[Union[str, MachineId], list[Union[str, MachineId]]]] = empty_list()
    used_tool: Optional[Union[Union[str, ToolId], list[Union[str, ToolId]]]] = empty_list()
    uses_configuration: Optional[Union[dict[Union[str, DeviceConfigurationId], Union[dict, "DeviceConfiguration"]], list[Union[dict, "DeviceConfiguration"]]]] = empty_dict()
    machine_condition: Optional[str] = None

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

        if self.part_of_design is not None and not isinstance(self.part_of_design, ExperimentalDesignId):
            self.part_of_design = ExperimentalDesignId(self.part_of_design)

        if self.design_point is not None and not isinstance(self.design_point, str):
            self.design_point = str(self.design_point)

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

        if self.machine_condition is not None and not isinstance(self.machine_condition, str):
            self.machine_condition = str(self.machine_condition)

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
class DEDDeposition(ManufacturingProcess):
    """
    A deposition run of a directed energy deposition process (arc, laser or electron beam; wire or powder). Its
    realized_plan is an inlined DEDProcedure, or one of its subclasses, that is based_on a template. Formerly
    WAAMDeposition.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Activity"]
    class_class_curie: ClassVar[str] = "prov:Activity"
    class_name: ClassVar[str] = "DEDDeposition"
    class_model_uri: ClassVar[URIRef] = DP_MSE.DEDDeposition

    id: Union[str, DEDDepositionId] = None
    build_job_layout: Optional[Union[str, "BuildJobLayoutEnum"]] = None
    deposition_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    total_build_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    process_events: Optional[Union[Union[dict, ProcessEvent], list[Union[dict, ProcessEvent]]]] = empty_list()
    deposition_efficiency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    ambient_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    ambient_humidity: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    realized_plan: Optional[Union[dict, "DEDProcedure"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DEDDepositionId):
            self.id = DEDDepositionId(self.id)

        if self.build_job_layout is not None and not isinstance(self.build_job_layout, BuildJobLayoutEnum):
            self.build_job_layout = BuildJobLayoutEnum(self.build_job_layout)

        self._normalize_inlined_as_list(slot_name="deposition_time", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="total_build_time", slot_type=Quantity, key_name="value", keyed=False)

        if not isinstance(self.process_events, list):
            self.process_events = [self.process_events] if self.process_events is not None else []
        self.process_events = [v if isinstance(v, ProcessEvent) else ProcessEvent(**as_dict(v)) for v in self.process_events]

        self._normalize_inlined_as_list(slot_name="deposition_efficiency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="ambient_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="ambient_humidity", slot_type=Quantity, key_name="value", keyed=False)

        if self.realized_plan is not None and not isinstance(self.realized_plan, DEDProcedure):
            self.realized_plan = DEDProcedure(**as_dict(self.realized_plan))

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.EvaluatedEntity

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Workpiece

    id: Union[str, WorkpieceId] = None
    derived_from: Optional[Union[str, EvaluatedEntityId]] = None
    made_of: Optional[Union[Union[str, MaterialId], list[Union[str, MaterialId]]]] = empty_list()
    integrated_sensor: Optional[Union[dict, IntegratedSensor]] = None
    workpiece_frame: Optional[Union[dict, WorkpieceFrame]] = None
    build_orientation_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    build_plate_position: Optional[str] = None
    condition_designation: Optional[Union[dict, DefinedTerm]] = None
    material_origin: Optional[Union[str, "MaterialOriginEnum"]] = None
    joining_zones: Optional[Union[Union[dict, JoiningZone], list[Union[dict, JoiningZone]]]] = empty_list()
    cellular_architecture: Optional[Union[dict, CellularArchitecture]] = None
    was_generated_by: Optional[Union[str, list[str]]] = empty_list()
    has_quantitative_attribute: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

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

        if self.integrated_sensor is not None and not isinstance(self.integrated_sensor, IntegratedSensor):
            self.integrated_sensor = IntegratedSensor(**as_dict(self.integrated_sensor))

        if self.workpiece_frame is not None and not isinstance(self.workpiece_frame, WorkpieceFrame):
            self.workpiece_frame = WorkpieceFrame(**as_dict(self.workpiece_frame))

        self._normalize_inlined_as_list(slot_name="build_orientation_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.build_plate_position is not None and not isinstance(self.build_plate_position, str):
            self.build_plate_position = str(self.build_plate_position)

        if self.condition_designation is not None and not isinstance(self.condition_designation, DefinedTerm):
            self.condition_designation = DefinedTerm(**as_dict(self.condition_designation))

        if self.material_origin is not None and not isinstance(self.material_origin, MaterialOriginEnum):
            self.material_origin = MaterialOriginEnum(self.material_origin)

        if not isinstance(self.joining_zones, list):
            self.joining_zones = [self.joining_zones] if self.joining_zones is not None else []
        self.joining_zones = [v if isinstance(v, JoiningZone) else JoiningZone(**as_dict(v)) for v in self.joining_zones]

        if self.cellular_architecture is not None and not isinstance(self.cellular_architecture, CellularArchitecture):
            self.cellular_architecture = CellularArchitecture(**as_dict(self.cellular_architecture))

        if not isinstance(self.was_generated_by, list):
            self.was_generated_by = [self.was_generated_by] if self.was_generated_by is not None else []
        self.was_generated_by = [v if isinstance(v, str) else str(v) for v in self.was_generated_by]

        self._normalize_inlined_as_list(slot_name="has_quantitative_attribute", slot_type=Quantity, key_name="value", keyed=False)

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Specimen

    id: Union[str, SpecimenId] = None
    derived_from: Optional[Union[str, EvaluatedEntityId]] = None
    extraction_location: Optional[Union[dict, LocationInPart]] = None
    specimen_orientation: Optional[Union[str, "SpecimenOrientationEnum"]] = None
    surface_condition: Optional[Union[str, "SurfaceConditionEnum"]] = None
    specimen_geometry: Optional[str] = None
    orientation_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    section_plane: Optional[Union[str, "SectionPlaneEnum"]] = None
    specimen_size_class: Optional[Union[str, "SpecimenSizeClassEnum"]] = None
    specimen_standard: Optional[Union[dict, "Standard"]] = None
    measured_cross_section: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    condition_designation: Optional[Union[dict, DefinedTerm]] = None
    replicate_group: Optional[str] = None
    selection_rule: Optional[str] = None
    was_generated_by: Optional[Union[str, list[str]]] = empty_list()
    has_quantitative_attribute: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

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

        self._normalize_inlined_as_list(slot_name="orientation_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.section_plane is not None and not isinstance(self.section_plane, SectionPlaneEnum):
            self.section_plane = SectionPlaneEnum(self.section_plane)

        if self.specimen_size_class is not None and not isinstance(self.specimen_size_class, SpecimenSizeClassEnum):
            self.specimen_size_class = SpecimenSizeClassEnum(self.specimen_size_class)

        if self.specimen_standard is not None and not isinstance(self.specimen_standard, Standard):
            self.specimen_standard = Standard(**as_dict(self.specimen_standard))

        self._normalize_inlined_as_list(slot_name="measured_cross_section", slot_type=Quantity, key_name="value", keyed=False)

        if self.condition_designation is not None and not isinstance(self.condition_designation, DefinedTerm):
            self.condition_designation = DefinedTerm(**as_dict(self.condition_designation))

        if self.replicate_group is not None and not isinstance(self.replicate_group, str):
            self.replicate_group = str(self.replicate_group)

        if self.selection_rule is not None and not isinstance(self.selection_rule, str):
            self.selection_rule = str(self.selection_rule)

        if not isinstance(self.was_generated_by, list):
            self.was_generated_by = [self.was_generated_by] if self.was_generated_by is not None else []
        self.was_generated_by = [v if isinstance(v, str) else str(v) for v in self.was_generated_by]

        self._normalize_inlined_as_list(slot_name="has_quantitative_attribute", slot_type=Quantity, key_name="value", keyed=False)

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.AnalysisSourceData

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Kind


@dataclass(repr=False)
class Location(YAMLRoot):
    """
    See [DCAT-AP specs:Location](https://semiceu.github.io/DCAT-AP/releases/3.0.0/#Location)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DCTERMS["Location"]
    class_class_curie: ClassVar[str] = "dcterms:Location"
    class_name: ClassVar[str] = "Location"
    class_model_uri: ClassVar[URIRef] = DP_MSE.Location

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Plan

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Procedure

    id: Union[str, ProcedureId] = None
    parameter_source: Optional[Union[str, "ParameterSourceEnum"]] = None
    parameter_source_reference: Optional[Union[dict, "Document"]] = None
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

        if self.parameter_source is not None and not isinstance(self.parameter_source, ParameterSourceEnum):
            self.parameter_source = ParameterSourceEnum(self.parameter_source)

        if self.parameter_source_reference is not None and not isinstance(self.parameter_source_reference, Document):
            self.parameter_source_reference = Document(**as_dict(self.parameter_source_reference))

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
class DeviceConfiguration(Plan):
    """
    A set of settings for one machine or tool. Standard configurations live in the registry; a run-specific
    configuration is based_on one and states only the changed settings.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "DeviceConfiguration"
    class_model_uri: ClassVar[URIRef] = DP_MSE.DeviceConfiguration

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
class ExperimentalDesign(Plan):
    """
    An experimental design in the registry that links runs — design type, factors, levels, responses and acceptance
    criterion.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "ExperimentalDesign"
    class_model_uri: ClassVar[URIRef] = DP_MSE.ExperimentalDesign

    id: Union[str, ExperimentalDesignId] = None
    design_type: Optional[Union[str, "DesignTypeEnum"]] = None
    design_factors: Optional[Union[Union[dict, DesignFactor], list[Union[dict, DesignFactor]]]] = empty_list()
    design_responses: Optional[Union[dict[Union[str, DefinedTermId], Union[dict, DefinedTerm]], list[Union[dict, DefinedTerm]]]] = empty_dict()
    number_of_runs: Optional[int] = None
    number_of_replicates: Optional[int] = None
    acceptance_criterion: Optional[str] = None
    process_window: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ExperimentalDesignId):
            self.id = ExperimentalDesignId(self.id)

        if self.design_type is not None and not isinstance(self.design_type, DesignTypeEnum):
            self.design_type = DesignTypeEnum(self.design_type)

        if not isinstance(self.design_factors, list):
            self.design_factors = [self.design_factors] if self.design_factors is not None else []
        self.design_factors = [v if isinstance(v, DesignFactor) else DesignFactor(**as_dict(v)) for v in self.design_factors]

        self._normalize_inlined_as_list(slot_name="design_responses", slot_type=DefinedTerm, key_name="id", keyed=True)

        if self.number_of_runs is not None and not isinstance(self.number_of_runs, int):
            self.number_of_runs = int(self.number_of_runs)

        if self.number_of_replicates is not None and not isinstance(self.number_of_replicates, int):
            self.number_of_replicates = int(self.number_of_replicates)

        if self.acceptance_criterion is not None and not isinstance(self.acceptance_criterion, str):
            self.acceptance_criterion = str(self.acceptance_criterion)

        self._normalize_inlined_as_list(slot_name="process_window", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DEDProcedure(Procedure):
    """
    Plan of a directed energy deposition run or template. WAAMProcedure, LaserDEDProcedure and
    ElectronBeamDEDProcedure specialise it.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "DEDProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.DEDProcedure

    id: Union[str, DEDProcedureId] = None
    deposition_process_type: Optional[Union[dict, DefinedTerm]] = None
    material_feeds: Optional[Union[Union[dict, MaterialFeed], list[Union[dict, MaterialFeed]]]] = empty_list()
    layer_schedule: Optional[Union[Union[dict, LayerBlock], list[Union[dict, LayerBlock]]]] = empty_list()
    control_mode: Optional[Union[str, "ControlModeEnum"]] = None
    controlled_variable: Optional[Union[dict, DefinedTerm]] = None
    manipulated_variable: Optional[Union[dict, DefinedTerm]] = None
    controller_parameters: Optional[Union[dict, "Document"]] = None
    controller_structure: Optional[Union[dict, DefinedTerm]] = None
    control_sampling_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    substrate_preparation: Optional[Union[str, list[str]]] = empty_list()
    fixturing: Optional[str] = None
    reference_trajectory: Optional[Union[dict, "Document"]] = None
    hybrid_build_schedule: Optional[Union[dict, HybridBuildSchedule]] = None
    based_on: Optional[Union[str, DEDProcedureId]] = None
    previous_version: Optional[Union[str, DEDProcedureId]] = None
    travel_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    toolpath_program: Optional[Union[dict, "Document"]] = None
    deposition_strategy: Optional[Union[str, "DepositionStrategyEnum"]] = None
    layer_rotation_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    start_point_rule: Optional[str] = None
    oscillation_amplitude: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    oscillation_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    hatch_distance: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    track_overlap: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    programmed_layer_height: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    slicing_method: Optional[Union[dict, DefinedTerm]] = None
    number_of_layers: Optional[int] = None
    torch_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    deposition_orientation: Optional[Union[str, "DepositionOrientationEnum"]] = None
    target_geometry: Optional[Union[dict, "Document"]] = None
    bead_sequence: Optional[str] = None
    shielding_gas: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    shielding_gas_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    gas_purity: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    gas_postflow_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    oxygen_limit: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    moisture_limit: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    build_environment: Optional[Union[str, "BuildEnvironmentEnum"]] = None
    additional_shielding: Optional[str] = None
    gas_supply_pressure: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    interpass_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    interlayer_dwell_logic: Optional[Union[str, "DwellLogicEnum"]] = None
    interlayer_dwell_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    preheat_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    coolant_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    substrate_insulation: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    gradient_direction: Optional[Union[str, "GradientDirectionEnum"]] = None
    gradient_profile: Optional[Union[str, "GradientProfileEnum"]] = None
    composition_step: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    layers_per_composition: Optional[int] = None
    interlayer_material: Optional[Union[str, MaterialId]] = None
    designed_composition_profile: Optional[Union[dict, "Document"]] = None
    gradient_representation: Optional[Union[str, "GradientRepresentationEnum"]] = None
    gradation_law: Optional[Union[str, "GradationLawEnum"]] = None
    gradation_exponent: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    designed_distribution_file: Optional[Union[dict, "Document"]] = None
    gradient_design_basis: Optional[Union[dict, Derivation]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DEDProcedureId):
            self.id = DEDProcedureId(self.id)

        if self.deposition_process_type is not None and not isinstance(self.deposition_process_type, DefinedTerm):
            self.deposition_process_type = DefinedTerm(**as_dict(self.deposition_process_type))

        if not isinstance(self.material_feeds, list):
            self.material_feeds = [self.material_feeds] if self.material_feeds is not None else []
        self.material_feeds = [v if isinstance(v, MaterialFeed) else MaterialFeed(**as_dict(v)) for v in self.material_feeds]

        if not isinstance(self.layer_schedule, list):
            self.layer_schedule = [self.layer_schedule] if self.layer_schedule is not None else []
        self.layer_schedule = [v if isinstance(v, LayerBlock) else LayerBlock(**as_dict(v)) for v in self.layer_schedule]

        if self.control_mode is not None and not isinstance(self.control_mode, ControlModeEnum):
            self.control_mode = ControlModeEnum(self.control_mode)

        if self.controlled_variable is not None and not isinstance(self.controlled_variable, DefinedTerm):
            self.controlled_variable = DefinedTerm(**as_dict(self.controlled_variable))

        if self.manipulated_variable is not None and not isinstance(self.manipulated_variable, DefinedTerm):
            self.manipulated_variable = DefinedTerm(**as_dict(self.manipulated_variable))

        if self.controller_parameters is not None and not isinstance(self.controller_parameters, Document):
            self.controller_parameters = Document(**as_dict(self.controller_parameters))

        if self.controller_structure is not None and not isinstance(self.controller_structure, DefinedTerm):
            self.controller_structure = DefinedTerm(**as_dict(self.controller_structure))

        self._normalize_inlined_as_list(slot_name="control_sampling_time", slot_type=Quantity, key_name="value", keyed=False)

        if not isinstance(self.substrate_preparation, list):
            self.substrate_preparation = [self.substrate_preparation] if self.substrate_preparation is not None else []
        self.substrate_preparation = [v if isinstance(v, str) else str(v) for v in self.substrate_preparation]

        if self.fixturing is not None and not isinstance(self.fixturing, str):
            self.fixturing = str(self.fixturing)

        if self.reference_trajectory is not None and not isinstance(self.reference_trajectory, Document):
            self.reference_trajectory = Document(**as_dict(self.reference_trajectory))

        if self.hybrid_build_schedule is not None and not isinstance(self.hybrid_build_schedule, HybridBuildSchedule):
            self.hybrid_build_schedule = HybridBuildSchedule(**as_dict(self.hybrid_build_schedule))

        if self.based_on is not None and not isinstance(self.based_on, DEDProcedureId):
            self.based_on = DEDProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, DEDProcedureId):
            self.previous_version = DEDProcedureId(self.previous_version)

        self._normalize_inlined_as_list(slot_name="travel_speed", slot_type=Quantity, key_name="value", keyed=False)

        if self.toolpath_program is not None and not isinstance(self.toolpath_program, Document):
            self.toolpath_program = Document(**as_dict(self.toolpath_program))

        if self.deposition_strategy is not None and not isinstance(self.deposition_strategy, DepositionStrategyEnum):
            self.deposition_strategy = DepositionStrategyEnum(self.deposition_strategy)

        self._normalize_inlined_as_list(slot_name="layer_rotation_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.start_point_rule is not None and not isinstance(self.start_point_rule, str):
            self.start_point_rule = str(self.start_point_rule)

        self._normalize_inlined_as_list(slot_name="oscillation_amplitude", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="oscillation_frequency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="hatch_distance", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="track_overlap", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="programmed_layer_height", slot_type=Quantity, key_name="value", keyed=False)

        if self.slicing_method is not None and not isinstance(self.slicing_method, DefinedTerm):
            self.slicing_method = DefinedTerm(**as_dict(self.slicing_method))

        if self.number_of_layers is not None and not isinstance(self.number_of_layers, int):
            self.number_of_layers = int(self.number_of_layers)

        self._normalize_inlined_as_list(slot_name="torch_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.deposition_orientation is not None and not isinstance(self.deposition_orientation, DepositionOrientationEnum):
            self.deposition_orientation = DepositionOrientationEnum(self.deposition_orientation)

        if self.target_geometry is not None and not isinstance(self.target_geometry, Document):
            self.target_geometry = Document(**as_dict(self.target_geometry))

        if self.bead_sequence is not None and not isinstance(self.bead_sequence, str):
            self.bead_sequence = str(self.bead_sequence)

        self._normalize_inlined_as_list(slot_name="shielding_gas", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="shielding_gas_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="gas_purity", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="gas_postflow_time", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="oxygen_limit", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="moisture_limit", slot_type=Quantity, key_name="value", keyed=False)

        if self.build_environment is not None and not isinstance(self.build_environment, BuildEnvironmentEnum):
            self.build_environment = BuildEnvironmentEnum(self.build_environment)

        if self.additional_shielding is not None and not isinstance(self.additional_shielding, str):
            self.additional_shielding = str(self.additional_shielding)

        self._normalize_inlined_as_list(slot_name="gas_supply_pressure", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="interpass_temperature", slot_type=Quantity, key_name="value", keyed=False)

        if self.interlayer_dwell_logic is not None and not isinstance(self.interlayer_dwell_logic, DwellLogicEnum):
            self.interlayer_dwell_logic = DwellLogicEnum(self.interlayer_dwell_logic)

        self._normalize_inlined_as_list(slot_name="interlayer_dwell_time", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="preheat_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="coolant_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="substrate_insulation", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        if self.gradient_direction is not None and not isinstance(self.gradient_direction, GradientDirectionEnum):
            self.gradient_direction = GradientDirectionEnum(self.gradient_direction)

        if self.gradient_profile is not None and not isinstance(self.gradient_profile, GradientProfileEnum):
            self.gradient_profile = GradientProfileEnum(self.gradient_profile)

        self._normalize_inlined_as_list(slot_name="composition_step", slot_type=Quantity, key_name="value", keyed=False)

        if self.layers_per_composition is not None and not isinstance(self.layers_per_composition, int):
            self.layers_per_composition = int(self.layers_per_composition)

        if self.interlayer_material is not None and not isinstance(self.interlayer_material, MaterialId):
            self.interlayer_material = MaterialId(self.interlayer_material)

        if self.designed_composition_profile is not None and not isinstance(self.designed_composition_profile, Document):
            self.designed_composition_profile = Document(**as_dict(self.designed_composition_profile))

        if self.gradient_representation is not None and not isinstance(self.gradient_representation, GradientRepresentationEnum):
            self.gradient_representation = GradientRepresentationEnum(self.gradient_representation)

        if self.gradation_law is not None and not isinstance(self.gradation_law, GradationLawEnum):
            self.gradation_law = GradationLawEnum(self.gradation_law)

        self._normalize_inlined_as_list(slot_name="gradation_exponent", slot_type=Quantity, key_name="value", keyed=False)

        if self.designed_distribution_file is not None and not isinstance(self.designed_distribution_file, Document):
            self.designed_distribution_file = Document(**as_dict(self.designed_distribution_file))

        if self.gradient_design_basis is not None and not isinstance(self.gradient_design_basis, Derivation):
            self.gradient_design_basis = Derivation(**as_dict(self.gradient_design_basis))

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class WAAMProcedure(DEDProcedure):
    """
    Plan of a wire arc additive manufacturing (arc DED) run or template: a DEDProcedure with the arc-source and
    wire-feed settings (GMAW including CMT, coldArc, STT and pulsed variants, GTAW, plasma). As a template it holds
    the full parameter set; as a run node it holds only the settings that differ from its template.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "WAAMProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.WAAMProcedure

    id: Union[str, WAAMProcedureId] = None
    based_on: Optional[Union[str, WAAMProcedureId]] = None
    previous_version: Optional[Union[str, WAAMProcedureId]] = None
    arc_process_variant: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    synergic_program: Optional[str] = None
    arc_current: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    arc_voltage: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    arc_length_correction: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    pulse_peak_current: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    pulse_base_current: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    pulse_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    pulse_peak_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    waveform_file: Optional[Union[dict, "Document"]] = None
    polarity: Optional[Union[str, "PolarityEnum"]] = None
    contact_tip_to_work_distance: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    tungsten_electrode: Optional[str] = None
    arc_length: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    plasma_gas: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    plasma_gas_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    wire_feed_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    wire_feed_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    wire_feed_direction: Optional[Union[str, "WireFeedDirectionEnum"]] = None
    wire_tip_position: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, WAAMProcedureId):
            self.id = WAAMProcedureId(self.id)

        if self.based_on is not None and not isinstance(self.based_on, WAAMProcedureId):
            self.based_on = WAAMProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, WAAMProcedureId):
            self.previous_version = WAAMProcedureId(self.previous_version)

        self._normalize_inlined_as_list(slot_name="arc_process_variant", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        if self.synergic_program is not None and not isinstance(self.synergic_program, str):
            self.synergic_program = str(self.synergic_program)

        self._normalize_inlined_as_list(slot_name="arc_current", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="arc_voltage", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="arc_length_correction", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="pulse_peak_current", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="pulse_base_current", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="pulse_frequency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="pulse_peak_time", slot_type=Quantity, key_name="value", keyed=False)

        if self.waveform_file is not None and not isinstance(self.waveform_file, Document):
            self.waveform_file = Document(**as_dict(self.waveform_file))

        if self.polarity is not None and not isinstance(self.polarity, PolarityEnum):
            self.polarity = PolarityEnum(self.polarity)

        self._normalize_inlined_as_list(slot_name="contact_tip_to_work_distance", slot_type=Quantity, key_name="value", keyed=False)

        if self.tungsten_electrode is not None and not isinstance(self.tungsten_electrode, str):
            self.tungsten_electrode = str(self.tungsten_electrode)

        self._normalize_inlined_as_list(slot_name="arc_length", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="plasma_gas", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="plasma_gas_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="wire_feed_speed", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="wire_feed_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.wire_feed_direction is not None and not isinstance(self.wire_feed_direction, WireFeedDirectionEnum):
            self.wire_feed_direction = WireFeedDirectionEnum(self.wire_feed_direction)

        self._normalize_inlined_as_list(slot_name="wire_tip_position", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class LaserDEDProcedure(DEDProcedure):
    """
    Plan of a laser DED run or template, with powder and/or wire.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "LaserDEDProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.LaserDEDProcedure

    id: Union[str, LaserDEDProcedureId] = None
    based_on: Optional[Union[str, LaserDEDProcedureId]] = None
    previous_version: Optional[Union[str, LaserDEDProcedureId]] = None
    laser_power: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    laser_spot_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    spot_definition: Optional[Union[Union[str, "SpotDefinitionEnum"], list[Union[str, "SpotDefinitionEnum"]]]] = empty_list()
    focus_offset: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_intensity_profile: Optional[Union[str, "BeamProfileEnum"]] = None
    laser_pulse_energy: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    laser_pulse_duration: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    laser_pulse_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    powder_feed_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    powder_feeder_setpoint: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    feeder_calibration: Optional[Union[str, DeviceConfigurationId]] = None
    carrier_gas: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    carrier_gas_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    secondary_gas_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    optics_protection_gas_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    working_distance: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    powder_focus_offset: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    powder_spot_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    wire_feed_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    wire_feed_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    wire_feed_direction: Optional[Union[str, "WireFeedDirectionEnum"]] = None
    wire_tip_position: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, LaserDEDProcedureId):
            self.id = LaserDEDProcedureId(self.id)

        if self.based_on is not None and not isinstance(self.based_on, LaserDEDProcedureId):
            self.based_on = LaserDEDProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, LaserDEDProcedureId):
            self.previous_version = LaserDEDProcedureId(self.previous_version)

        self._normalize_inlined_as_list(slot_name="laser_power", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="laser_spot_diameter", slot_type=Quantity, key_name="value", keyed=False)

        if not isinstance(self.spot_definition, list):
            self.spot_definition = [self.spot_definition] if self.spot_definition is not None else []
        self.spot_definition = [v if isinstance(v, SpotDefinitionEnum) else SpotDefinitionEnum(v) for v in self.spot_definition]

        self._normalize_inlined_as_list(slot_name="focus_offset", slot_type=Quantity, key_name="value", keyed=False)

        if self.beam_intensity_profile is not None and not isinstance(self.beam_intensity_profile, BeamProfileEnum):
            self.beam_intensity_profile = BeamProfileEnum(self.beam_intensity_profile)

        self._normalize_inlined_as_list(slot_name="laser_pulse_energy", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="laser_pulse_duration", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="laser_pulse_frequency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="powder_feed_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="powder_feeder_setpoint", slot_type=Quantity, key_name="value", keyed=False)

        if self.feeder_calibration is not None and not isinstance(self.feeder_calibration, DeviceConfigurationId):
            self.feeder_calibration = DeviceConfigurationId(self.feeder_calibration)

        self._normalize_inlined_as_list(slot_name="carrier_gas", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="carrier_gas_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="secondary_gas_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="optics_protection_gas_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="working_distance", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="powder_focus_offset", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="powder_spot_diameter", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="wire_feed_speed", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="wire_feed_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.wire_feed_direction is not None and not isinstance(self.wire_feed_direction, WireFeedDirectionEnum):
            self.wire_feed_direction = WireFeedDirectionEnum(self.wire_feed_direction)

        self._normalize_inlined_as_list(slot_name="wire_tip_position", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class ElectronBeamDEDProcedure(DEDProcedure):
    """
    Plan of an electron-beam wire DED run or template.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "ElectronBeamDEDProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.ElectronBeamDEDProcedure

    id: Union[str, ElectronBeamDEDProcedureId] = None
    based_on: Optional[Union[str, ElectronBeamDEDProcedureId]] = None
    previous_version: Optional[Union[str, ElectronBeamDEDProcedureId]] = None
    accelerating_voltage: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_current: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_spot_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_deflection_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    chamber_pressure: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    wire_feed_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    wire_feed_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    wire_feed_direction: Optional[Union[str, "WireFeedDirectionEnum"]] = None
    wire_tip_position: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ElectronBeamDEDProcedureId):
            self.id = ElectronBeamDEDProcedureId(self.id)

        if self.based_on is not None and not isinstance(self.based_on, ElectronBeamDEDProcedureId):
            self.based_on = ElectronBeamDEDProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, ElectronBeamDEDProcedureId):
            self.previous_version = ElectronBeamDEDProcedureId(self.previous_version)

        self._normalize_inlined_as_list(slot_name="accelerating_voltage", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="beam_current", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="beam_spot_diameter", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="beam_deflection_frequency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="chamber_pressure", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="wire_feed_speed", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="wire_feed_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.wire_feed_direction is not None and not isinstance(self.wire_feed_direction, WireFeedDirectionEnum):
            self.wire_feed_direction = WireFeedDirectionEnum(self.wire_feed_direction)

        self._normalize_inlined_as_list(slot_name="wire_tip_position", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class MaterialExtrusionProcedure(Procedure):
    """
    Plan of a material-extrusion build (FFF / FDM with polymer or metal-filled filament). From PowderBedSettingsMixin
    only build_platform_temperature applies (heated bed).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "MaterialExtrusionProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.MaterialExtrusionProcedure

    id: Union[str, MaterialExtrusionProcedureId] = None
    nozzle_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    nozzle_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    extrusion_multiplier: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    part_cooling_fan: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    slicer_software: Optional[str] = None
    based_on: Optional[Union[str, MaterialExtrusionProcedureId]] = None
    previous_version: Optional[Union[str, MaterialExtrusionProcedureId]] = None
    travel_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    toolpath_program: Optional[Union[dict, "Document"]] = None
    deposition_strategy: Optional[Union[str, "DepositionStrategyEnum"]] = None
    layer_rotation_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    start_point_rule: Optional[str] = None
    oscillation_amplitude: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    oscillation_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    hatch_distance: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    track_overlap: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    programmed_layer_height: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    slicing_method: Optional[Union[dict, DefinedTerm]] = None
    number_of_layers: Optional[int] = None
    torch_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    deposition_orientation: Optional[Union[str, "DepositionOrientationEnum"]] = None
    target_geometry: Optional[Union[dict, "Document"]] = None
    bead_sequence: Optional[str] = None
    recoater_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    powder_dosing_factor: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    recoating_passes: Optional[int] = None
    build_platform_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    scan_field_size: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    initial_scan_rotation: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    contour_count: Optional[int] = None
    layer_preheat_stages: Optional[Union[Union[dict, ExposureParameterSet], list[Union[dict, ExposureParameterSet]]]] = empty_list()
    gas_flow_velocity: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MaterialExtrusionProcedureId):
            self.id = MaterialExtrusionProcedureId(self.id)

        self._normalize_inlined_as_list(slot_name="nozzle_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="nozzle_diameter", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="extrusion_multiplier", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="part_cooling_fan", slot_type=Quantity, key_name="value", keyed=False)

        if self.slicer_software is not None and not isinstance(self.slicer_software, str):
            self.slicer_software = str(self.slicer_software)

        if self.based_on is not None and not isinstance(self.based_on, MaterialExtrusionProcedureId):
            self.based_on = MaterialExtrusionProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, MaterialExtrusionProcedureId):
            self.previous_version = MaterialExtrusionProcedureId(self.previous_version)

        self._normalize_inlined_as_list(slot_name="travel_speed", slot_type=Quantity, key_name="value", keyed=False)

        if self.toolpath_program is not None and not isinstance(self.toolpath_program, Document):
            self.toolpath_program = Document(**as_dict(self.toolpath_program))

        if self.deposition_strategy is not None and not isinstance(self.deposition_strategy, DepositionStrategyEnum):
            self.deposition_strategy = DepositionStrategyEnum(self.deposition_strategy)

        self._normalize_inlined_as_list(slot_name="layer_rotation_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.start_point_rule is not None and not isinstance(self.start_point_rule, str):
            self.start_point_rule = str(self.start_point_rule)

        self._normalize_inlined_as_list(slot_name="oscillation_amplitude", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="oscillation_frequency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="hatch_distance", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="track_overlap", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="programmed_layer_height", slot_type=Quantity, key_name="value", keyed=False)

        if self.slicing_method is not None and not isinstance(self.slicing_method, DefinedTerm):
            self.slicing_method = DefinedTerm(**as_dict(self.slicing_method))

        if self.number_of_layers is not None and not isinstance(self.number_of_layers, int):
            self.number_of_layers = int(self.number_of_layers)

        self._normalize_inlined_as_list(slot_name="torch_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.deposition_orientation is not None and not isinstance(self.deposition_orientation, DepositionOrientationEnum):
            self.deposition_orientation = DepositionOrientationEnum(self.deposition_orientation)

        if self.target_geometry is not None and not isinstance(self.target_geometry, Document):
            self.target_geometry = Document(**as_dict(self.target_geometry))

        if self.bead_sequence is not None and not isinstance(self.bead_sequence, str):
            self.bead_sequence = str(self.bead_sequence)

        self._normalize_inlined_as_list(slot_name="recoater_speed", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="powder_dosing_factor", slot_type=Quantity, key_name="value", keyed=False)

        if self.recoating_passes is not None and not isinstance(self.recoating_passes, int):
            self.recoating_passes = int(self.recoating_passes)

        self._normalize_inlined_as_list(slot_name="build_platform_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="scan_field_size", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="initial_scan_rotation", slot_type=Quantity, key_name="value", keyed=False)

        if self.contour_count is not None and not isinstance(self.contour_count, int):
            self.contour_count = int(self.contour_count)

        if not isinstance(self.layer_preheat_stages, list):
            self.layer_preheat_stages = [self.layer_preheat_stages] if self.layer_preheat_stages is not None else []
        self.layer_preheat_stages = [v if isinstance(v, ExposureParameterSet) else ExposureParameterSet(**as_dict(v)) for v in self.layer_preheat_stages]

        self._normalize_inlined_as_list(slot_name="gas_flow_velocity", slot_type=Quantity, key_name="value", keyed=False)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class PBFProcedure(Procedure):
    """
    Plan of a powder bed fusion build or template (laser or electron beam). Settings shared with DED keep their slots.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "PBFProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.PBFProcedure

    id: Union[str, PBFProcedureId] = None
    pbf_process_type: Optional[Union[dict, DefinedTerm]] = None
    exposure_parameter_sets: Optional[Union[Union[dict, ExposureParameterSet], list[Union[dict, ExposureParameterSet]]]] = empty_list()
    support_specification: Optional[Union[dict, SupportSpecification]] = None
    cellular_architecture: Optional[Union[dict, CellularArchitecture]] = None
    based_on: Optional[Union[str, PBFProcedureId]] = None
    previous_version: Optional[Union[str, PBFProcedureId]] = None
    recoater_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    powder_dosing_factor: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    recoating_passes: Optional[int] = None
    build_platform_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    scan_field_size: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    initial_scan_rotation: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    contour_count: Optional[int] = None
    layer_preheat_stages: Optional[Union[Union[dict, ExposureParameterSet], list[Union[dict, ExposureParameterSet]]]] = empty_list()
    gas_flow_velocity: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    travel_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    toolpath_program: Optional[Union[dict, "Document"]] = None
    deposition_strategy: Optional[Union[str, "DepositionStrategyEnum"]] = None
    layer_rotation_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    start_point_rule: Optional[str] = None
    oscillation_amplitude: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    oscillation_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    hatch_distance: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    track_overlap: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    programmed_layer_height: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    slicing_method: Optional[Union[dict, DefinedTerm]] = None
    number_of_layers: Optional[int] = None
    torch_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    deposition_orientation: Optional[Union[str, "DepositionOrientationEnum"]] = None
    target_geometry: Optional[Union[dict, "Document"]] = None
    bead_sequence: Optional[str] = None
    laser_power: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    laser_spot_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    spot_definition: Optional[Union[Union[str, "SpotDefinitionEnum"], list[Union[str, "SpotDefinitionEnum"]]]] = empty_list()
    focus_offset: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_intensity_profile: Optional[Union[str, "BeamProfileEnum"]] = None
    laser_pulse_energy: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    laser_pulse_duration: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    laser_pulse_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    accelerating_voltage: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_current: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_spot_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_deflection_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    chamber_pressure: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    shielding_gas: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    shielding_gas_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    gas_purity: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    gas_postflow_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    oxygen_limit: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    moisture_limit: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    build_environment: Optional[Union[str, "BuildEnvironmentEnum"]] = None
    additional_shielding: Optional[str] = None
    gas_supply_pressure: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    gradient_direction: Optional[Union[str, "GradientDirectionEnum"]] = None
    gradient_profile: Optional[Union[str, "GradientProfileEnum"]] = None
    composition_step: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    layers_per_composition: Optional[int] = None
    interlayer_material: Optional[Union[str, MaterialId]] = None
    designed_composition_profile: Optional[Union[dict, "Document"]] = None
    gradient_representation: Optional[Union[str, "GradientRepresentationEnum"]] = None
    gradation_law: Optional[Union[str, "GradationLawEnum"]] = None
    gradation_exponent: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    designed_distribution_file: Optional[Union[dict, "Document"]] = None
    gradient_design_basis: Optional[Union[dict, Derivation]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PBFProcedureId):
            self.id = PBFProcedureId(self.id)

        if self.pbf_process_type is not None and not isinstance(self.pbf_process_type, DefinedTerm):
            self.pbf_process_type = DefinedTerm(**as_dict(self.pbf_process_type))

        if not isinstance(self.exposure_parameter_sets, list):
            self.exposure_parameter_sets = [self.exposure_parameter_sets] if self.exposure_parameter_sets is not None else []
        self.exposure_parameter_sets = [v if isinstance(v, ExposureParameterSet) else ExposureParameterSet(**as_dict(v)) for v in self.exposure_parameter_sets]

        if self.support_specification is not None and not isinstance(self.support_specification, SupportSpecification):
            self.support_specification = SupportSpecification(**as_dict(self.support_specification))

        if self.cellular_architecture is not None and not isinstance(self.cellular_architecture, CellularArchitecture):
            self.cellular_architecture = CellularArchitecture(**as_dict(self.cellular_architecture))

        if self.based_on is not None and not isinstance(self.based_on, PBFProcedureId):
            self.based_on = PBFProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, PBFProcedureId):
            self.previous_version = PBFProcedureId(self.previous_version)

        self._normalize_inlined_as_list(slot_name="recoater_speed", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="powder_dosing_factor", slot_type=Quantity, key_name="value", keyed=False)

        if self.recoating_passes is not None and not isinstance(self.recoating_passes, int):
            self.recoating_passes = int(self.recoating_passes)

        self._normalize_inlined_as_list(slot_name="build_platform_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="scan_field_size", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="initial_scan_rotation", slot_type=Quantity, key_name="value", keyed=False)

        if self.contour_count is not None and not isinstance(self.contour_count, int):
            self.contour_count = int(self.contour_count)

        if not isinstance(self.layer_preheat_stages, list):
            self.layer_preheat_stages = [self.layer_preheat_stages] if self.layer_preheat_stages is not None else []
        self.layer_preheat_stages = [v if isinstance(v, ExposureParameterSet) else ExposureParameterSet(**as_dict(v)) for v in self.layer_preheat_stages]

        self._normalize_inlined_as_list(slot_name="gas_flow_velocity", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="travel_speed", slot_type=Quantity, key_name="value", keyed=False)

        if self.toolpath_program is not None and not isinstance(self.toolpath_program, Document):
            self.toolpath_program = Document(**as_dict(self.toolpath_program))

        if self.deposition_strategy is not None and not isinstance(self.deposition_strategy, DepositionStrategyEnum):
            self.deposition_strategy = DepositionStrategyEnum(self.deposition_strategy)

        self._normalize_inlined_as_list(slot_name="layer_rotation_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.start_point_rule is not None and not isinstance(self.start_point_rule, str):
            self.start_point_rule = str(self.start_point_rule)

        self._normalize_inlined_as_list(slot_name="oscillation_amplitude", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="oscillation_frequency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="hatch_distance", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="track_overlap", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="programmed_layer_height", slot_type=Quantity, key_name="value", keyed=False)

        if self.slicing_method is not None and not isinstance(self.slicing_method, DefinedTerm):
            self.slicing_method = DefinedTerm(**as_dict(self.slicing_method))

        if self.number_of_layers is not None and not isinstance(self.number_of_layers, int):
            self.number_of_layers = int(self.number_of_layers)

        self._normalize_inlined_as_list(slot_name="torch_angle", slot_type=Quantity, key_name="value", keyed=False)

        if self.deposition_orientation is not None and not isinstance(self.deposition_orientation, DepositionOrientationEnum):
            self.deposition_orientation = DepositionOrientationEnum(self.deposition_orientation)

        if self.target_geometry is not None and not isinstance(self.target_geometry, Document):
            self.target_geometry = Document(**as_dict(self.target_geometry))

        if self.bead_sequence is not None and not isinstance(self.bead_sequence, str):
            self.bead_sequence = str(self.bead_sequence)

        self._normalize_inlined_as_list(slot_name="laser_power", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="laser_spot_diameter", slot_type=Quantity, key_name="value", keyed=False)

        if not isinstance(self.spot_definition, list):
            self.spot_definition = [self.spot_definition] if self.spot_definition is not None else []
        self.spot_definition = [v if isinstance(v, SpotDefinitionEnum) else SpotDefinitionEnum(v) for v in self.spot_definition]

        self._normalize_inlined_as_list(slot_name="focus_offset", slot_type=Quantity, key_name="value", keyed=False)

        if self.beam_intensity_profile is not None and not isinstance(self.beam_intensity_profile, BeamProfileEnum):
            self.beam_intensity_profile = BeamProfileEnum(self.beam_intensity_profile)

        self._normalize_inlined_as_list(slot_name="laser_pulse_energy", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="laser_pulse_duration", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="laser_pulse_frequency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="accelerating_voltage", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="beam_current", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="beam_spot_diameter", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="beam_deflection_frequency", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="chamber_pressure", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="shielding_gas", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="shielding_gas_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="gas_purity", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="gas_postflow_time", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="oxygen_limit", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="moisture_limit", slot_type=Quantity, key_name="value", keyed=False)

        if self.build_environment is not None and not isinstance(self.build_environment, BuildEnvironmentEnum):
            self.build_environment = BuildEnvironmentEnum(self.build_environment)

        if self.additional_shielding is not None and not isinstance(self.additional_shielding, str):
            self.additional_shielding = str(self.additional_shielding)

        self._normalize_inlined_as_list(slot_name="gas_supply_pressure", slot_type=Quantity, key_name="value", keyed=False)

        if self.gradient_direction is not None and not isinstance(self.gradient_direction, GradientDirectionEnum):
            self.gradient_direction = GradientDirectionEnum(self.gradient_direction)

        if self.gradient_profile is not None and not isinstance(self.gradient_profile, GradientProfileEnum):
            self.gradient_profile = GradientProfileEnum(self.gradient_profile)

        self._normalize_inlined_as_list(slot_name="composition_step", slot_type=Quantity, key_name="value", keyed=False)

        if self.layers_per_composition is not None and not isinstance(self.layers_per_composition, int):
            self.layers_per_composition = int(self.layers_per_composition)

        if self.interlayer_material is not None and not isinstance(self.interlayer_material, MaterialId):
            self.interlayer_material = MaterialId(self.interlayer_material)

        if self.designed_composition_profile is not None and not isinstance(self.designed_composition_profile, Document):
            self.designed_composition_profile = Document(**as_dict(self.designed_composition_profile))

        if self.gradient_representation is not None and not isinstance(self.gradient_representation, GradientRepresentationEnum):
            self.gradient_representation = GradientRepresentationEnum(self.gradient_representation)

        if self.gradation_law is not None and not isinstance(self.gradation_law, GradationLawEnum):
            self.gradation_law = GradationLawEnum(self.gradation_law)

        self._normalize_inlined_as_list(slot_name="gradation_exponent", slot_type=Quantity, key_name="value", keyed=False)

        if self.designed_distribution_file is not None and not isinstance(self.designed_distribution_file, Document):
            self.designed_distribution_file = Document(**as_dict(self.designed_distribution_file))

        if self.gradient_design_basis is not None and not isinstance(self.gradient_design_basis, Derivation):
            self.gradient_design_basis = Derivation(**as_dict(self.gradient_design_basis))

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class FoamProductionProcedure(Procedure):
    """
    Plan of foam production by powder compact foaming or melt routes.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "FoamProductionProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.FoamProductionProcedure

    id: Union[str, FoamProductionProcedureId] = None
    precursor_consolidation: Optional[Union[str, "ConsolidationEnum"]] = None
    precursor_relative_density: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    blowing_agent: Optional[Union[str, MaterialId]] = None
    blowing_agent_content: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    foaming_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    foaming_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    face_sheet_bonding: Optional[Union[str, "FaceSheetBondingEnum"]] = None
    based_on: Optional[Union[str, FoamProductionProcedureId]] = None
    previous_version: Optional[Union[str, FoamProductionProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FoamProductionProcedureId):
            self.id = FoamProductionProcedureId(self.id)

        if self.precursor_consolidation is not None and not isinstance(self.precursor_consolidation, ConsolidationEnum):
            self.precursor_consolidation = ConsolidationEnum(self.precursor_consolidation)

        self._normalize_inlined_as_list(slot_name="precursor_relative_density", slot_type=Quantity, key_name="value", keyed=False)

        if self.blowing_agent is not None and not isinstance(self.blowing_agent, MaterialId):
            self.blowing_agent = MaterialId(self.blowing_agent)

        self._normalize_inlined_as_list(slot_name="blowing_agent_content", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="foaming_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="foaming_time", slot_type=Quantity, key_name="value", keyed=False)

        if self.face_sheet_bonding is not None and not isinstance(self.face_sheet_bonding, FaceSheetBondingEnum):
            self.face_sheet_bonding = FaceSheetBondingEnum(self.face_sheet_bonding)

        if self.based_on is not None and not isinstance(self.based_on, FoamProductionProcedureId):
            self.based_on = FoamProductionProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, FoamProductionProcedureId):
            self.previous_version = FoamProductionProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class CoExtrusionProcedure(Procedure):
    """
    Plan of a co-extrusion of a hybrid profile.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "CoExtrusionProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.CoExtrusionProcedure

    id: Union[str, CoExtrusionProcedureId] = None
    coextrusion_variant: Optional[Union[str, "CoExtrusionVariantEnum"]] = None
    billet_preparation: Optional[Union[str, "BilletPreparationEnum"]] = None
    billet_preheat_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    billet_preheat_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    tool_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    container_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    ram_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    extrusion_ratio: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    reinforcement_content: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    based_on: Optional[Union[str, CoExtrusionProcedureId]] = None
    previous_version: Optional[Union[str, CoExtrusionProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CoExtrusionProcedureId):
            self.id = CoExtrusionProcedureId(self.id)

        if self.coextrusion_variant is not None and not isinstance(self.coextrusion_variant, CoExtrusionVariantEnum):
            self.coextrusion_variant = CoExtrusionVariantEnum(self.coextrusion_variant)

        if self.billet_preparation is not None and not isinstance(self.billet_preparation, BilletPreparationEnum):
            self.billet_preparation = BilletPreparationEnum(self.billet_preparation)

        self._normalize_inlined_as_list(slot_name="billet_preheat_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="billet_preheat_time", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="tool_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="container_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="ram_speed", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="extrusion_ratio", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="reinforcement_content", slot_type=Quantity, key_name="value", keyed=False)

        if self.based_on is not None and not isinstance(self.based_on, CoExtrusionProcedureId):
            self.based_on = CoExtrusionProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, CoExtrusionProcedureId):
            self.previous_version = CoExtrusionProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class HotFormingProcedure(Procedure):
    """
    Plan of a hot-forming step in a hybrid process chain (die forging, cross-wedge rolling, extrusion).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "HotFormingProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.HotFormingProcedure

    id: Union[str, HotFormingProcedureId] = None
    forming_kind: Optional[Union[str, "FormingKindEnum"]] = None
    workpiece_heating_method: Optional[Union[str, "HeatingMethodEnum"]] = None
    forming_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    maximum_forming_force: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    transfer_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    based_on: Optional[Union[str, HotFormingProcedureId]] = None
    previous_version: Optional[Union[str, HotFormingProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, HotFormingProcedureId):
            self.id = HotFormingProcedureId(self.id)

        if self.forming_kind is not None and not isinstance(self.forming_kind, FormingKindEnum):
            self.forming_kind = FormingKindEnum(self.forming_kind)

        if self.workpiece_heating_method is not None and not isinstance(self.workpiece_heating_method, HeatingMethodEnum):
            self.workpiece_heating_method = HeatingMethodEnum(self.workpiece_heating_method)

        self._normalize_inlined_as_list(slot_name="forming_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="maximum_forming_force", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="transfer_time", slot_type=Quantity, key_name="value", keyed=False)

        if self.based_on is not None and not isinstance(self.based_on, HotFormingProcedureId):
            self.based_on = HotFormingProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, HotFormingProcedureId):
            self.previous_version = HotFormingProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class MachiningProcedure(Procedure):
    """
    Plan of a milling, turning or re-contouring step inside a build or a process chain. Cutting parameters reuse
    cutting_speed, feed_per_tooth, depth_of_cut, width_of_cut, milling_mode and cutting_tool; clamping reuses
    fixturing.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "MachiningProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.MachiningProcedure

    id: Union[str, MachiningProcedureId] = None
    machining_kind: Optional[Union[str, "MachiningKindEnum"]] = None
    relocation_method: Optional[str] = None
    workpiece_temperature_at_start: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    fixturing: Optional[str] = None
    based_on: Optional[Union[str, MachiningProcedureId]] = None
    previous_version: Optional[Union[str, MachiningProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MachiningProcedureId):
            self.id = MachiningProcedureId(self.id)

        if self.machining_kind is not None and not isinstance(self.machining_kind, MachiningKindEnum):
            self.machining_kind = MachiningKindEnum(self.machining_kind)

        if self.relocation_method is not None and not isinstance(self.relocation_method, str):
            self.relocation_method = str(self.relocation_method)

        self._normalize_inlined_as_list(slot_name="workpiece_temperature_at_start", slot_type=Quantity, key_name="value", keyed=False)

        if self.fixturing is not None and not isinstance(self.fixturing, str):
            self.fixturing = str(self.fixturing)

        if self.based_on is not None and not isinstance(self.based_on, MachiningProcedureId):
            self.based_on = MachiningProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, MachiningProcedureId):
            self.previous_version = MachiningProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class GrindingProcedure(Procedure):
    """
    Plan of a grinding step or grinding test. Wheel speed reuses cutting_speed and depth of cut reuses depth_of_cut.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "GrindingProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.GrindingProcedure

    id: Union[str, GrindingProcedureId] = None
    grinding_kinematics: Optional[Union[Union[str, "GrindingKinematicsEnum"], list[Union[str, "GrindingKinematicsEnum"]]]] = empty_list()
    grinding_wheel: Optional[Union[dict, GrindingWheel]] = None
    coolant_nozzles: Optional[str] = None
    coolant_flow_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    coolant_jet_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    dressing: Optional[Union[dict, DressingSpecification]] = None
    based_on: Optional[Union[str, GrindingProcedureId]] = None
    previous_version: Optional[Union[str, GrindingProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, GrindingProcedureId):
            self.id = GrindingProcedureId(self.id)

        if not isinstance(self.grinding_kinematics, list):
            self.grinding_kinematics = [self.grinding_kinematics] if self.grinding_kinematics is not None else []
        self.grinding_kinematics = [v if isinstance(v, GrindingKinematicsEnum) else GrindingKinematicsEnum(v) for v in self.grinding_kinematics]

        if self.grinding_wheel is not None and not isinstance(self.grinding_wheel, GrindingWheel):
            self.grinding_wheel = GrindingWheel(**as_dict(self.grinding_wheel))

        if self.coolant_nozzles is not None and not isinstance(self.coolant_nozzles, str):
            self.coolant_nozzles = str(self.coolant_nozzles)

        self._normalize_inlined_as_list(slot_name="coolant_flow_rate", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="coolant_jet_speed", slot_type=Quantity, key_name="value", keyed=False)

        if self.dressing is not None and not isinstance(self.dressing, DressingSpecification):
            self.dressing = DressingSpecification(**as_dict(self.dressing))

        if self.based_on is not None and not isinstance(self.based_on, GrindingProcedureId):
            self.based_on = GrindingProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, GrindingProcedureId):
            self.previous_version = GrindingProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class CentrifugalCastingProcedure(Procedure):
    """
    Plan of centrifugal casting of a graded composite. Reinforcement particles are a Material lot
    (particle_size_range, mixing_ratio).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "CentrifugalCastingProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.CentrifugalCastingProcedure

    id: Union[str, CentrifugalCastingProcedureId] = None
    casting_orientation: Optional[Union[str, "CastingOrientationEnum"]] = None
    mould_rotation_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    pouring_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    mould_preheat_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    pouring_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    melt_treatment: Optional[str] = None
    mixing_ratio: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    based_on: Optional[Union[str, CentrifugalCastingProcedureId]] = None
    previous_version: Optional[Union[str, CentrifugalCastingProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CentrifugalCastingProcedureId):
            self.id = CentrifugalCastingProcedureId(self.id)

        if self.casting_orientation is not None and not isinstance(self.casting_orientation, CastingOrientationEnum):
            self.casting_orientation = CastingOrientationEnum(self.casting_orientation)

        self._normalize_inlined_as_list(slot_name="mould_rotation_speed", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="pouring_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="mould_preheat_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="pouring_time", slot_type=Quantity, key_name="value", keyed=False)

        if self.melt_treatment is not None and not isinstance(self.melt_treatment, str):
            self.melt_treatment = str(self.melt_treatment)

        self._normalize_inlined_as_list(slot_name="mixing_ratio", slot_type=Quantity, key_name="value", keyed=False)

        if self.based_on is not None and not isinstance(self.based_on, CentrifugalCastingProcedureId):
            self.based_on = CentrifugalCastingProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, CentrifugalCastingProcedureId):
            self.previous_version = CentrifugalCastingProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class PowderMetallurgyProcedure(Procedure):
    """
    Plan of a powder-metallurgy route (pressing and sintering, spark plasma sintering, oil impregnation). Compaction
    pressure and furnace atmosphere reuse existing terms.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "PowderMetallurgyProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.PowderMetallurgyProcedure

    id: Union[str, PowderMetallurgyProcedureId] = None
    powder_grade: Optional[str] = None
    sintered_density: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    sintering_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    sintering_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    sintering_pressure: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    impregnation_lubricant: Optional[Union[str, LubricantId]] = None
    furnace_atmosphere: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    based_on: Optional[Union[str, PowderMetallurgyProcedureId]] = None
    previous_version: Optional[Union[str, PowderMetallurgyProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PowderMetallurgyProcedureId):
            self.id = PowderMetallurgyProcedureId(self.id)

        if self.powder_grade is not None and not isinstance(self.powder_grade, str):
            self.powder_grade = str(self.powder_grade)

        self._normalize_inlined_as_list(slot_name="sintered_density", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="sintering_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="sintering_time", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="sintering_pressure", slot_type=Quantity, key_name="value", keyed=False)

        if self.impregnation_lubricant is not None and not isinstance(self.impregnation_lubricant, LubricantId):
            self.impregnation_lubricant = LubricantId(self.impregnation_lubricant)

        self._normalize_inlined_as_list(slot_name="furnace_atmosphere", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        if self.based_on is not None and not isinstance(self.based_on, PowderMetallurgyProcedureId):
            self.based_on = PowderMetallurgyProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, PowderMetallurgyProcedureId):
            self.previous_version = PowderMetallurgyProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class SurfaceTreatmentProcedure(Procedure):
    """
    Plan of a surface treatment of a functional surface (shot peening, micro peening, deep rolling, microtexturing,
    finishing to a target roughness, thin coatings). The kind of treatment reuses surface_treatment_kind; the duration
    reuses treatment_duration.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "SurfaceTreatmentProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.SurfaceTreatmentProcedure

    id: Union[str, SurfaceTreatmentProcedureId] = None
    peening_media: Optional[str] = None
    impact_velocity: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    peening_distance: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    peening_intensity: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    peening_coverage: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    rolling_elements: Optional[str] = None
    rolling_pressure: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    rolling_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    rolling_feed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    rolling_passes: Optional[int] = None
    texture_geometry: Optional[str] = None
    target_roughness: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    grinding_variant: Optional[Union[str, "GrindingVariantEnum"]] = None
    coating_thickness: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    surface_treatment_kind: Optional[Union[str, "SurfaceTreatmentEnum"]] = None
    treatment_duration: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    based_on: Optional[Union[str, SurfaceTreatmentProcedureId]] = None
    previous_version: Optional[Union[str, SurfaceTreatmentProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SurfaceTreatmentProcedureId):
            self.id = SurfaceTreatmentProcedureId(self.id)

        if self.peening_media is not None and not isinstance(self.peening_media, str):
            self.peening_media = str(self.peening_media)

        self._normalize_inlined_as_list(slot_name="impact_velocity", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="peening_distance", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="peening_intensity", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="peening_coverage", slot_type=Quantity, key_name="value", keyed=False)

        if self.rolling_elements is not None and not isinstance(self.rolling_elements, str):
            self.rolling_elements = str(self.rolling_elements)

        self._normalize_inlined_as_list(slot_name="rolling_pressure", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="rolling_speed", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="rolling_feed", slot_type=Quantity, key_name="value", keyed=False)

        if self.rolling_passes is not None and not isinstance(self.rolling_passes, int):
            self.rolling_passes = int(self.rolling_passes)

        if self.texture_geometry is not None and not isinstance(self.texture_geometry, str):
            self.texture_geometry = str(self.texture_geometry)

        self._normalize_inlined_as_list(slot_name="target_roughness", slot_type=Quantity, key_name="value", keyed=False)

        if self.grinding_variant is not None and not isinstance(self.grinding_variant, GrindingVariantEnum):
            self.grinding_variant = GrindingVariantEnum(self.grinding_variant)

        self._normalize_inlined_as_list(slot_name="coating_thickness", slot_type=Quantity, key_name="value", keyed=False)

        if self.surface_treatment_kind is not None and not isinstance(self.surface_treatment_kind, SurfaceTreatmentEnum):
            self.surface_treatment_kind = SurfaceTreatmentEnum(self.surface_treatment_kind)

        self._normalize_inlined_as_list(slot_name="treatment_duration", slot_type=Quantity, key_name="value", keyed=False)

        if self.based_on is not None and not isinstance(self.based_on, SurfaceTreatmentProcedureId):
            self.based_on = SurfaceTreatmentProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, SurfaceTreatmentProcedureId):
            self.previous_version = SurfaceTreatmentProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class FeedstockPreparationProcedure(Procedure):
    """
    Plan of a feedstock preparation step — blending, milling, sieving, drying or baking — that produces a new material
    lot.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "FeedstockPreparationProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.FeedstockPreparationProcedure

    id: Union[str, FeedstockPreparationProcedureId] = None
    preparation_kind: Optional[Union[str, "PreparationKindEnum"]] = None
    mixing_ratio: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    rotation_speed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    treatment_duration: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    treatment_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    treatment_atmosphere: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    retained_size_fraction: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    blend_verification: Optional[Union[str, ActivityId]] = None
    based_on: Optional[Union[str, FeedstockPreparationProcedureId]] = None
    previous_version: Optional[Union[str, FeedstockPreparationProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FeedstockPreparationProcedureId):
            self.id = FeedstockPreparationProcedureId(self.id)

        if self.preparation_kind is not None and not isinstance(self.preparation_kind, PreparationKindEnum):
            self.preparation_kind = PreparationKindEnum(self.preparation_kind)

        self._normalize_inlined_as_list(slot_name="mixing_ratio", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="rotation_speed", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="treatment_duration", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="treatment_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="treatment_atmosphere", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="retained_size_fraction", slot_type=Quantity, key_name="value", keyed=False)

        if self.blend_verification is not None and not isinstance(self.blend_verification, ActivityId):
            self.blend_verification = ActivityId(self.blend_verification)

        if self.based_on is not None and not isinstance(self.based_on, FeedstockPreparationProcedureId):
            self.based_on = FeedstockPreparationProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, FeedstockPreparationProcedureId):
            self.previous_version = FeedstockPreparationProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class SpecimenPreparationProcedure(Procedure):
    """
    Plan of specimen extraction, machining and metallographic preparation.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "SpecimenPreparationProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.SpecimenPreparationProcedure

    id: Union[str, SpecimenPreparationProcedureId] = None
    extraction_method: Optional[Union[str, "ExtractionMethodEnum"]] = None
    material_removed: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    grinding_polishing_sequence: Optional[str] = None
    mounting_method: Optional[Union[str, "MountingEnum"]] = None
    etchant: Optional[str] = None
    etching_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    electrolytic_voltage: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    surface_treatment_kind: Optional[Union[str, "SurfaceTreatmentEnum"]] = None
    based_on: Optional[Union[str, SpecimenPreparationProcedureId]] = None
    previous_version: Optional[Union[str, SpecimenPreparationProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SpecimenPreparationProcedureId):
            self.id = SpecimenPreparationProcedureId(self.id)

        if self.extraction_method is not None and not isinstance(self.extraction_method, ExtractionMethodEnum):
            self.extraction_method = ExtractionMethodEnum(self.extraction_method)

        self._normalize_inlined_as_list(slot_name="material_removed", slot_type=Quantity, key_name="value", keyed=False)

        if self.grinding_polishing_sequence is not None and not isinstance(self.grinding_polishing_sequence, str):
            self.grinding_polishing_sequence = str(self.grinding_polishing_sequence)

        if self.mounting_method is not None and not isinstance(self.mounting_method, MountingEnum):
            self.mounting_method = MountingEnum(self.mounting_method)

        if self.etchant is not None and not isinstance(self.etchant, str):
            self.etchant = str(self.etchant)

        self._normalize_inlined_as_list(slot_name="etching_time", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="electrolytic_voltage", slot_type=Quantity, key_name="value", keyed=False)

        if self.surface_treatment_kind is not None and not isinstance(self.surface_treatment_kind, SurfaceTreatmentEnum):
            self.surface_treatment_kind = SurfaceTreatmentEnum(self.surface_treatment_kind)

        if self.based_on is not None and not isinstance(self.based_on, SpecimenPreparationProcedureId):
            self.based_on = SpecimenPreparationProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, SpecimenPreparationProcedureId):
            self.previous_version = SpecimenPreparationProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class HeatTreatmentProcedure(Procedure):
    """
    Plan of a heat treatment as an ordered list of segments, aligned with the recipes of the PMDco heat-treatment
    ontology (HTO).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "HeatTreatmentProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.HeatTreatmentProcedure

    id: Union[str, HeatTreatmentProcedureId] = None
    treatment_designation: Optional[Union[dict, DefinedTerm]] = None
    treatment_segments: Optional[Union[Union[dict, HeatTreatmentSegment], list[Union[dict, HeatTreatmentSegment]]]] = empty_list()
    furnace_atmosphere: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    treatment_load: Optional[Union[str, "TreatmentLoadEnum"]] = None
    case_hardening: Optional[Union[dict, CaseHardeningSpecification]] = None
    based_on: Optional[Union[str, HeatTreatmentProcedureId]] = None
    previous_version: Optional[Union[str, HeatTreatmentProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, HeatTreatmentProcedureId):
            self.id = HeatTreatmentProcedureId(self.id)

        if self.treatment_designation is not None and not isinstance(self.treatment_designation, DefinedTerm):
            self.treatment_designation = DefinedTerm(**as_dict(self.treatment_designation))

        if not isinstance(self.treatment_segments, list):
            self.treatment_segments = [self.treatment_segments] if self.treatment_segments is not None else []
        self.treatment_segments = [v if isinstance(v, HeatTreatmentSegment) else HeatTreatmentSegment(**as_dict(v)) for v in self.treatment_segments]

        self._normalize_inlined_as_list(slot_name="furnace_atmosphere", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        if self.treatment_load is not None and not isinstance(self.treatment_load, TreatmentLoadEnum):
            self.treatment_load = TreatmentLoadEnum(self.treatment_load)

        if self.case_hardening is not None and not isinstance(self.case_hardening, CaseHardeningSpecification):
            self.case_hardening = CaseHardeningSpecification(**as_dict(self.case_hardening))

        if self.based_on is not None and not isinstance(self.based_on, HeatTreatmentProcedureId):
            self.based_on = HeatTreatmentProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, HeatTreatmentProcedureId):
            self.previous_version = HeatTreatmentProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class DebindingSinteringProcedure(HeatTreatmentProcedure):
    """
    Plan of the debinding and sintering steps of sinter-based AM (metal FFF, binder jetting). The sintering profile
    uses treatment_segments and furnace_atmosphere of HeatTreatmentProcedure.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "DebindingSinteringProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.DebindingSinteringProcedure

    id: Union[str, DebindingSinteringProcedureId] = None
    debinding_method: Optional[Union[str, "DebindingMethodEnum"]] = None
    debinding_atmosphere: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    debinding_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    expected_shrinkage: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    based_on: Optional[Union[str, DebindingSinteringProcedureId]] = None
    previous_version: Optional[Union[str, DebindingSinteringProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DebindingSinteringProcedureId):
            self.id = DebindingSinteringProcedureId(self.id)

        if self.debinding_method is not None and not isinstance(self.debinding_method, DebindingMethodEnum):
            self.debinding_method = DebindingMethodEnum(self.debinding_method)

        self._normalize_inlined_as_list(slot_name="debinding_atmosphere", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="debinding_temperature", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="expected_shrinkage", slot_type=Quantity, key_name="value", keyed=False)

        if self.based_on is not None and not isinstance(self.based_on, DebindingSinteringProcedureId):
            self.based_on = DebindingSinteringProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, DebindingSinteringProcedureId):
            self.previous_version = DebindingSinteringProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class SensorConfiguration(DeviceConfiguration):
    """
    Settings of a sensor for one run or as standard configuration (cameras, pyrometers, thermocouples, scanners,
    electrical acquisition, gas analysers).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "SensorConfiguration"
    class_model_uri: ClassVar[URIRef] = DP_MSE.SensorConfiguration

    id: Union[str, SensorConfigurationId] = None
    sensor_mounting: Optional[Union[str, "SensorMountingEnum"]] = None
    viewing_angle: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    sensor_distance: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    sampling_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    signal_filter: Optional[str] = None
    signal_evaluation_window: Optional[str] = None
    exposure_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    image_resolution: Optional[str] = None
    pixel_size: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    bit_depth: Optional[int] = None
    spectral_band: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    optical_filter: Optional[str] = None
    emissivity: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    pyrometer_mode: Optional[Union[str, "PyrometerModeEnum"]] = None
    measuring_range: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    thermocouple_type: Optional[Union[str, "ThermocoupleTypeEnum"]] = None
    sensor_position: Optional[Union[dict, LocationInPart]] = None
    electrical_measuring_points: Optional[str] = None
    current_sensor_type: Optional[Union[str, "CurrentSensorEnum"]] = None
    points_per_profile: Optional[int] = None
    profile_spacing: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    scan_interval_layers: Optional[int] = None
    scan_mode: Optional[Union[str, "ScanModeEnum"]] = None
    evaluation_threshold: Optional[str] = None
    gas_sampling_point: Optional[str] = None
    fringe_projection: Optional[Union[dict, FringeProjectionSettings]] = None
    based_on: Optional[Union[str, SensorConfigurationId]] = None
    previous_version: Optional[Union[str, SensorConfigurationId]] = None
    calibration_date: Optional[Union[str, XSDDateTime]] = None
    calibration_method: Optional[str] = None
    calibration_reference: Optional[Union[dict, "Document"]] = None
    calibration_accuracy: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    topography_calibration: Optional[Union[dict, TopographyCalibration]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SensorConfigurationId):
            self.id = SensorConfigurationId(self.id)

        if self.sensor_mounting is not None and not isinstance(self.sensor_mounting, SensorMountingEnum):
            self.sensor_mounting = SensorMountingEnum(self.sensor_mounting)

        self._normalize_inlined_as_list(slot_name="viewing_angle", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="sensor_distance", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="sampling_rate", slot_type=Quantity, key_name="value", keyed=False)

        if self.signal_filter is not None and not isinstance(self.signal_filter, str):
            self.signal_filter = str(self.signal_filter)

        if self.signal_evaluation_window is not None and not isinstance(self.signal_evaluation_window, str):
            self.signal_evaluation_window = str(self.signal_evaluation_window)

        self._normalize_inlined_as_list(slot_name="exposure_time", slot_type=Quantity, key_name="value", keyed=False)

        if self.image_resolution is not None and not isinstance(self.image_resolution, str):
            self.image_resolution = str(self.image_resolution)

        self._normalize_inlined_as_list(slot_name="pixel_size", slot_type=Quantity, key_name="value", keyed=False)

        if self.bit_depth is not None and not isinstance(self.bit_depth, int):
            self.bit_depth = int(self.bit_depth)

        self._normalize_inlined_as_list(slot_name="spectral_band", slot_type=Quantity, key_name="value", keyed=False)

        if self.optical_filter is not None and not isinstance(self.optical_filter, str):
            self.optical_filter = str(self.optical_filter)

        self._normalize_inlined_as_list(slot_name="emissivity", slot_type=Quantity, key_name="value", keyed=False)

        if self.pyrometer_mode is not None and not isinstance(self.pyrometer_mode, PyrometerModeEnum):
            self.pyrometer_mode = PyrometerModeEnum(self.pyrometer_mode)

        self._normalize_inlined_as_list(slot_name="measuring_range", slot_type=Quantity, key_name="value", keyed=False)

        if self.thermocouple_type is not None and not isinstance(self.thermocouple_type, ThermocoupleTypeEnum):
            self.thermocouple_type = ThermocoupleTypeEnum(self.thermocouple_type)

        if self.sensor_position is not None and not isinstance(self.sensor_position, LocationInPart):
            self.sensor_position = LocationInPart(**as_dict(self.sensor_position))

        if self.electrical_measuring_points is not None and not isinstance(self.electrical_measuring_points, str):
            self.electrical_measuring_points = str(self.electrical_measuring_points)

        if self.current_sensor_type is not None and not isinstance(self.current_sensor_type, CurrentSensorEnum):
            self.current_sensor_type = CurrentSensorEnum(self.current_sensor_type)

        if self.points_per_profile is not None and not isinstance(self.points_per_profile, int):
            self.points_per_profile = int(self.points_per_profile)

        self._normalize_inlined_as_list(slot_name="profile_spacing", slot_type=Quantity, key_name="value", keyed=False)

        if self.scan_interval_layers is not None and not isinstance(self.scan_interval_layers, int):
            self.scan_interval_layers = int(self.scan_interval_layers)

        if self.scan_mode is not None and not isinstance(self.scan_mode, ScanModeEnum):
            self.scan_mode = ScanModeEnum(self.scan_mode)

        if self.evaluation_threshold is not None and not isinstance(self.evaluation_threshold, str):
            self.evaluation_threshold = str(self.evaluation_threshold)

        if self.gas_sampling_point is not None and not isinstance(self.gas_sampling_point, str):
            self.gas_sampling_point = str(self.gas_sampling_point)

        if self.fringe_projection is not None and not isinstance(self.fringe_projection, FringeProjectionSettings):
            self.fringe_projection = FringeProjectionSettings(**as_dict(self.fringe_projection))

        if self.based_on is not None and not isinstance(self.based_on, SensorConfigurationId):
            self.based_on = SensorConfigurationId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, SensorConfigurationId):
            self.previous_version = SensorConfigurationId(self.previous_version)

        if self.calibration_date is not None and not isinstance(self.calibration_date, XSDDateTime):
            self.calibration_date = XSDDateTime(self.calibration_date)

        if self.calibration_method is not None and not isinstance(self.calibration_method, str):
            self.calibration_method = str(self.calibration_method)

        if self.calibration_reference is not None and not isinstance(self.calibration_reference, Document):
            self.calibration_reference = Document(**as_dict(self.calibration_reference))

        self._normalize_inlined_as_list(slot_name="calibration_accuracy", slot_type=Quantity, key_name="value", keyed=False)

        if self.topography_calibration is not None and not isinstance(self.topography_calibration, TopographyCalibration):
            self.topography_calibration = TopographyCalibration(**as_dict(self.topography_calibration))

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class TensileTestProcedure(Procedure):
    """
    A Procedure with the named tensile-test settings (standard, rate and its kind, temperature), the rate schedule
    when the rate changes during the test, and the extensometer and gauge-length settings.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "TensileTestProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.TensileTestProcedure

    id: Union[str, TensileTestProcedureId] = None
    rate_schedule: Optional[Union[Union[dict, RateSegment], list[Union[dict, RateSegment]]]] = empty_list()
    extensometer_gauge_length: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    extensometer_removal_point: Optional[str] = None
    original_gauge_length: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    based_on: Optional[Union[str, TensileTestProcedureId]] = None
    previous_version: Optional[Union[str, TensileTestProcedureId]] = None
    test_standard: Optional[Union[Union[dict, "Standard"], list[Union[dict, "Standard"]]]] = empty_list()
    test_rate_control: Optional[Union[str, "TestRateControlEnum"]] = None
    test_rate: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    test_temperature: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TensileTestProcedureId):
            self.id = TensileTestProcedureId(self.id)

        if not isinstance(self.rate_schedule, list):
            self.rate_schedule = [self.rate_schedule] if self.rate_schedule is not None else []
        self.rate_schedule = [v if isinstance(v, RateSegment) else RateSegment(**as_dict(v)) for v in self.rate_schedule]

        self._normalize_inlined_as_list(slot_name="extensometer_gauge_length", slot_type=Quantity, key_name="value", keyed=False)

        if self.extensometer_removal_point is not None and not isinstance(self.extensometer_removal_point, str):
            self.extensometer_removal_point = str(self.extensometer_removal_point)

        self._normalize_inlined_as_list(slot_name="original_gauge_length", slot_type=Quantity, key_name="value", keyed=False)

        if self.based_on is not None and not isinstance(self.based_on, TensileTestProcedureId):
            self.based_on = TensileTestProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, TensileTestProcedureId):
            self.previous_version = TensileTestProcedureId(self.previous_version)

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
class TribologicalTestProcedure(Procedure):
    """
    Plan of a tribometer or component test with its lubrication, schedule, environment, assembly and test level.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "TribologicalTestProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.TribologicalTestProcedure

    id: Union[str, TribologicalTestProcedureId] = None
    test_level: Optional[Union[str, "TribologicalTestCategoryEnum"]] = None
    represented_component: Optional[str] = None
    transfer_rule: Optional[str] = None
    lubricant: Optional[Union[str, LubricantId]] = None
    lubrication_method: Optional[Union[str, "LubricationMethodEnum"]] = None
    lubricant_quantity: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    load_stages: Optional[Union[Union[dict, LoadStage], list[Union[dict, LoadStage]]]] = empty_list()
    stop_criterion: Optional[str] = None
    termination_reason: Optional[Union[str, "TerminationReasonEnum"]] = None
    test_atmosphere: Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]] = empty_list()
    test_chamber_pressure: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    specimen_conditioning: Optional[str] = None
    test_assembly: Optional[Union[dict, TestAssembly]] = None
    based_on: Optional[Union[str, TribologicalTestProcedureId]] = None
    previous_version: Optional[Union[str, TribologicalTestProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TribologicalTestProcedureId):
            self.id = TribologicalTestProcedureId(self.id)

        if self.test_level is not None and not isinstance(self.test_level, TribologicalTestCategoryEnum):
            self.test_level = TribologicalTestCategoryEnum(self.test_level)

        if self.represented_component is not None and not isinstance(self.represented_component, str):
            self.represented_component = str(self.represented_component)

        if self.transfer_rule is not None and not isinstance(self.transfer_rule, str):
            self.transfer_rule = str(self.transfer_rule)

        if self.lubricant is not None and not isinstance(self.lubricant, LubricantId):
            self.lubricant = LubricantId(self.lubricant)

        if self.lubrication_method is not None and not isinstance(self.lubrication_method, LubricationMethodEnum):
            self.lubrication_method = LubricationMethodEnum(self.lubrication_method)

        self._normalize_inlined_as_list(slot_name="lubricant_quantity", slot_type=Quantity, key_name="value", keyed=False)

        if not isinstance(self.load_stages, list):
            self.load_stages = [self.load_stages] if self.load_stages is not None else []
        self.load_stages = [v if isinstance(v, LoadStage) else LoadStage(**as_dict(v)) for v in self.load_stages]

        if self.stop_criterion is not None and not isinstance(self.stop_criterion, str):
            self.stop_criterion = str(self.stop_criterion)

        if self.termination_reason is not None and not isinstance(self.termination_reason, TerminationReasonEnum):
            self.termination_reason = TerminationReasonEnum(self.termination_reason)

        self._normalize_inlined_as_list(slot_name="test_atmosphere", slot_type=QualitativeAttribute, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="test_chamber_pressure", slot_type=Quantity, key_name="value", keyed=False)

        if self.specimen_conditioning is not None and not isinstance(self.specimen_conditioning, str):
            self.specimen_conditioning = str(self.specimen_conditioning)

        if self.test_assembly is not None and not isinstance(self.test_assembly, TestAssembly):
            self.test_assembly = TestAssembly(**as_dict(self.test_assembly))

        if self.based_on is not None and not isinstance(self.based_on, TribologicalTestProcedureId):
            self.based_on = TribologicalTestProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, TribologicalTestProcedureId):
            self.previous_version = TribologicalTestProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class HardnessTestProcedure(Procedure):
    """
    Plan of a hardness or indentation test.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "HardnessTestProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.HardnessTestProcedure

    id: Union[str, HardnessTestProcedureId] = None
    hardness_scale: Optional[Union[str, "HardnessScaleEnum"]] = None
    test_force: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    dwell_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    indent_spacing: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    indentation_pattern: Optional[Union[str, "IndentationPatternEnum"]] = None
    number_of_indents: Optional[int] = None
    indenter_type: Optional[Union[str, "IndenterTypeEnum"]] = None
    based_on: Optional[Union[str, HardnessTestProcedureId]] = None
    previous_version: Optional[Union[str, HardnessTestProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, HardnessTestProcedureId):
            self.id = HardnessTestProcedureId(self.id)

        if self.hardness_scale is not None and not isinstance(self.hardness_scale, HardnessScaleEnum):
            self.hardness_scale = HardnessScaleEnum(self.hardness_scale)

        self._normalize_inlined_as_list(slot_name="test_force", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="dwell_time", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="indent_spacing", slot_type=Quantity, key_name="value", keyed=False)

        if self.indentation_pattern is not None and not isinstance(self.indentation_pattern, IndentationPatternEnum):
            self.indentation_pattern = IndentationPatternEnum(self.indentation_pattern)

        if self.number_of_indents is not None and not isinstance(self.number_of_indents, int):
            self.number_of_indents = int(self.number_of_indents)

        if self.indenter_type is not None and not isinstance(self.indenter_type, IndenterTypeEnum):
            self.indenter_type = IndenterTypeEnum(self.indenter_type)

        if self.based_on is not None and not isinstance(self.based_on, HardnessTestProcedureId):
            self.based_on = HardnessTestProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, HardnessTestProcedureId):
            self.previous_version = HardnessTestProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class FatigueTestProcedure(Procedure):
    """
    Plan of a fatigue or fatigue-crack-growth test.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "FatigueTestProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.FatigueTestProcedure

    id: Union[str, FatigueTestProcedureId] = None
    loading_type: Optional[Union[str, "LoadingTypeEnum"]] = None
    fatigue_control_mode: Optional[Union[str, "ControlTypeEnum"]] = None
    load_ratio: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    test_frequency: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    waveform: Optional[Union[str, "WaveformEnum"]] = None
    runout_limit: Optional[int] = None
    failure_criterion: Optional[str] = None
    stress_amplitude: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    load_level_basis: Optional[str] = None
    notch_geometry: Optional[str] = None
    initial_crack_length: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    crack_length_method: Optional[Union[str, "CrackLengthMethodEnum"]] = None
    based_on: Optional[Union[str, FatigueTestProcedureId]] = None
    previous_version: Optional[Union[str, FatigueTestProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FatigueTestProcedureId):
            self.id = FatigueTestProcedureId(self.id)

        if self.loading_type is not None and not isinstance(self.loading_type, LoadingTypeEnum):
            self.loading_type = LoadingTypeEnum(self.loading_type)

        if self.fatigue_control_mode is not None and not isinstance(self.fatigue_control_mode, ControlTypeEnum):
            self.fatigue_control_mode = ControlTypeEnum(self.fatigue_control_mode)

        self._normalize_inlined_as_list(slot_name="load_ratio", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="test_frequency", slot_type=Quantity, key_name="value", keyed=False)

        if self.waveform is not None and not isinstance(self.waveform, WaveformEnum):
            self.waveform = WaveformEnum(self.waveform)

        if self.runout_limit is not None and not isinstance(self.runout_limit, int):
            self.runout_limit = int(self.runout_limit)

        if self.failure_criterion is not None and not isinstance(self.failure_criterion, str):
            self.failure_criterion = str(self.failure_criterion)

        self._normalize_inlined_as_list(slot_name="stress_amplitude", slot_type=Quantity, key_name="value", keyed=False)

        if self.load_level_basis is not None and not isinstance(self.load_level_basis, str):
            self.load_level_basis = str(self.load_level_basis)

        if self.notch_geometry is not None and not isinstance(self.notch_geometry, str):
            self.notch_geometry = str(self.notch_geometry)

        self._normalize_inlined_as_list(slot_name="initial_crack_length", slot_type=Quantity, key_name="value", keyed=False)

        if self.crack_length_method is not None and not isinstance(self.crack_length_method, CrackLengthMethodEnum):
            self.crack_length_method = CrackLengthMethodEnum(self.crack_length_method)

        if self.based_on is not None and not isinstance(self.based_on, FatigueTestProcedureId):
            self.based_on = FatigueTestProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, FatigueTestProcedureId):
            self.previous_version = FatigueTestProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class MicroscopyProcedure(Procedure):
    """
    Plan of optical or electron microscopy, including EDS and EBSD.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "MicroscopyProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.MicroscopyProcedure

    id: Union[str, MicroscopyProcedureId] = None
    accelerating_voltage: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    sem_working_distance: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    probe_current: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    detector_type: Optional[Union[Union[str, "DetectorEnum"], list[Union[str, "DetectorEnum"]]]] = empty_list()
    magnification: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    eds_quantification: Optional[str] = None
    ebsd_step_size: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    ebsd_scan_area: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    ebsd_binning: Optional[str] = None
    grain_boundary_threshold: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    ebsd_cleanup: Optional[str] = None
    based_on: Optional[Union[str, MicroscopyProcedureId]] = None
    previous_version: Optional[Union[str, MicroscopyProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MicroscopyProcedureId):
            self.id = MicroscopyProcedureId(self.id)

        self._normalize_inlined_as_list(slot_name="accelerating_voltage", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="sem_working_distance", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="probe_current", slot_type=Quantity, key_name="value", keyed=False)

        if not isinstance(self.detector_type, list):
            self.detector_type = [self.detector_type] if self.detector_type is not None else []
        self.detector_type = [v if isinstance(v, DetectorEnum) else DetectorEnum(v) for v in self.detector_type]

        self._normalize_inlined_as_list(slot_name="magnification", slot_type=Quantity, key_name="value", keyed=False)

        if self.eds_quantification is not None and not isinstance(self.eds_quantification, str):
            self.eds_quantification = str(self.eds_quantification)

        self._normalize_inlined_as_list(slot_name="ebsd_step_size", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="ebsd_scan_area", slot_type=Quantity, key_name="value", keyed=False)

        if self.ebsd_binning is not None and not isinstance(self.ebsd_binning, str):
            self.ebsd_binning = str(self.ebsd_binning)

        self._normalize_inlined_as_list(slot_name="grain_boundary_threshold", slot_type=Quantity, key_name="value", keyed=False)

        if self.ebsd_cleanup is not None and not isinstance(self.ebsd_cleanup, str):
            self.ebsd_cleanup = str(self.ebsd_cleanup)

        if self.based_on is not None and not isinstance(self.based_on, MicroscopyProcedureId):
            self.based_on = MicroscopyProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, MicroscopyProcedureId):
            self.previous_version = MicroscopyProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class DiffractionProcedure(Procedure):
    """
    Plan of X-ray (or neutron, synchrotron) diffraction for phases, texture or residual stress.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "DiffractionProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.DiffractionProcedure

    id: Union[str, DiffractionProcedureId] = None
    radiation_source: Optional[str] = None
    tube_voltage: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    tube_current: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    scan_range_2theta: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    step_width: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    counting_time: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    beam_spot_size: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    phase_quantification_method: Optional[Union[str, "PhaseQuantificationEnum"]] = None
    reference_database: Optional[str] = None
    texture_measurement_ranges: Optional[str] = None
    stress_measurement_method: Optional[str] = None
    measured_reflection: Optional[str] = None
    diffraction_elastic_constants: Optional[str] = None
    irradiated_area: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    energy_dispersive_settings: Optional[Union[dict, EnergyDispersiveDiffractionSettings]] = None
    based_on: Optional[Union[str, DiffractionProcedureId]] = None
    previous_version: Optional[Union[str, DiffractionProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DiffractionProcedureId):
            self.id = DiffractionProcedureId(self.id)

        if self.radiation_source is not None and not isinstance(self.radiation_source, str):
            self.radiation_source = str(self.radiation_source)

        self._normalize_inlined_as_list(slot_name="tube_voltage", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="tube_current", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="scan_range_2theta", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="step_width", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="counting_time", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="beam_spot_size", slot_type=Quantity, key_name="value", keyed=False)

        if self.phase_quantification_method is not None and not isinstance(self.phase_quantification_method, PhaseQuantificationEnum):
            self.phase_quantification_method = PhaseQuantificationEnum(self.phase_quantification_method)

        if self.reference_database is not None and not isinstance(self.reference_database, str):
            self.reference_database = str(self.reference_database)

        if self.texture_measurement_ranges is not None and not isinstance(self.texture_measurement_ranges, str):
            self.texture_measurement_ranges = str(self.texture_measurement_ranges)

        if self.stress_measurement_method is not None and not isinstance(self.stress_measurement_method, str):
            self.stress_measurement_method = str(self.stress_measurement_method)

        if self.measured_reflection is not None and not isinstance(self.measured_reflection, str):
            self.measured_reflection = str(self.measured_reflection)

        if self.diffraction_elastic_constants is not None and not isinstance(self.diffraction_elastic_constants, str):
            self.diffraction_elastic_constants = str(self.diffraction_elastic_constants)

        self._normalize_inlined_as_list(slot_name="irradiated_area", slot_type=Quantity, key_name="value", keyed=False)

        if self.energy_dispersive_settings is not None and not isinstance(self.energy_dispersive_settings, EnergyDispersiveDiffractionSettings):
            self.energy_dispersive_settings = EnergyDispersiveDiffractionSettings(**as_dict(self.energy_dispersive_settings))

        if self.based_on is not None and not isinstance(self.based_on, DiffractionProcedureId):
            self.based_on = DiffractionProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, DiffractionProcedureId):
            self.previous_version = DiffractionProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class ComputedTomographyProcedure(Procedure):
    """
    Plan of X-ray computed tomography for defects and geometry.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "ComputedTomographyProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.ComputedTomographyProcedure

    id: Union[str, ComputedTomographyProcedureId] = None
    voxel_size: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    tube_voltage: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    detection_threshold: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    inspected_volume: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    segmentation_method: Optional[str] = None
    reconstruction_software: Optional[str] = None
    xray_prefilter: Optional[str] = None
    focal_spot_size: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    number_of_projections: Optional[int] = None
    surface_determination_method: Optional[str] = None
    scale_correction: Optional[str] = None
    beam_hardening_correction: Optional[str] = None
    surrounding_material_thickness: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    based_on: Optional[Union[str, ComputedTomographyProcedureId]] = None
    previous_version: Optional[Union[str, ComputedTomographyProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ComputedTomographyProcedureId):
            self.id = ComputedTomographyProcedureId(self.id)

        self._normalize_inlined_as_list(slot_name="voxel_size", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="tube_voltage", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="detection_threshold", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="inspected_volume", slot_type=Quantity, key_name="value", keyed=False)

        if self.segmentation_method is not None and not isinstance(self.segmentation_method, str):
            self.segmentation_method = str(self.segmentation_method)

        if self.reconstruction_software is not None and not isinstance(self.reconstruction_software, str):
            self.reconstruction_software = str(self.reconstruction_software)

        if self.xray_prefilter is not None and not isinstance(self.xray_prefilter, str):
            self.xray_prefilter = str(self.xray_prefilter)

        self._normalize_inlined_as_list(slot_name="focal_spot_size", slot_type=Quantity, key_name="value", keyed=False)

        if self.number_of_projections is not None and not isinstance(self.number_of_projections, int):
            self.number_of_projections = int(self.number_of_projections)

        if self.surface_determination_method is not None and not isinstance(self.surface_determination_method, str):
            self.surface_determination_method = str(self.surface_determination_method)

        if self.scale_correction is not None and not isinstance(self.scale_correction, str):
            self.scale_correction = str(self.scale_correction)

        if self.beam_hardening_correction is not None and not isinstance(self.beam_hardening_correction, str):
            self.beam_hardening_correction = str(self.beam_hardening_correction)

        self._normalize_inlined_as_list(slot_name="surrounding_material_thickness", slot_type=Quantity, key_name="value", keyed=False)

        if self.based_on is not None and not isinstance(self.based_on, ComputedTomographyProcedureId):
            self.based_on = ComputedTomographyProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, ComputedTomographyProcedureId):
            self.previous_version = ComputedTomographyProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class CompositionAnalysisProcedure(Procedure):
    """
    Plan of a chemical composition analysis of feedstock or deposit.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "CompositionAnalysisProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.CompositionAnalysisProcedure

    id: Union[str, CompositionAnalysisProcedureId] = None
    analysis_method: Optional[Union[str, "CompositionMethodEnum"]] = None
    quantification_basis: Optional[Union[str, "CompositionBasisEnum"]] = None
    analysed_elements: Optional[Union[str, list[str]]] = empty_list()
    based_on: Optional[Union[str, CompositionAnalysisProcedureId]] = None
    previous_version: Optional[Union[str, CompositionAnalysisProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CompositionAnalysisProcedureId):
            self.id = CompositionAnalysisProcedureId(self.id)

        if self.analysis_method is not None and not isinstance(self.analysis_method, CompositionMethodEnum):
            self.analysis_method = CompositionMethodEnum(self.analysis_method)

        if self.quantification_basis is not None and not isinstance(self.quantification_basis, CompositionBasisEnum):
            self.quantification_basis = CompositionBasisEnum(self.quantification_basis)

        if not isinstance(self.analysed_elements, list):
            self.analysed_elements = [self.analysed_elements] if self.analysed_elements is not None else []
        self.analysed_elements = [v if isinstance(v, str) else str(v) for v in self.analysed_elements]

        if self.based_on is not None and not isinstance(self.based_on, CompositionAnalysisProcedureId):
            self.based_on = CompositionAnalysisProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, CompositionAnalysisProcedureId):
            self.previous_version = CompositionAnalysisProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class HoleDrillingProcedure(Procedure):
    """
    Plan of an incremental hole-drilling measurement of residual stress. The gauges are values of strain_gauge.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "HoleDrillingProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.HoleDrillingProcedure

    id: Union[str, HoleDrillingProcedureId] = None
    rosette_type: Optional[str] = None
    gauge_application: Optional[str] = None
    hole_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    drilling_tool: Optional[str] = None
    depth_increments: Optional[str] = None
    zero_depth_method: Optional[str] = None
    stress_evaluation_method: Optional[str] = None
    apparent_strain_compensation: Optional[str] = None
    based_on: Optional[Union[str, HoleDrillingProcedureId]] = None
    previous_version: Optional[Union[str, HoleDrillingProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, HoleDrillingProcedureId):
            self.id = HoleDrillingProcedureId(self.id)

        if self.rosette_type is not None and not isinstance(self.rosette_type, str):
            self.rosette_type = str(self.rosette_type)

        if self.gauge_application is not None and not isinstance(self.gauge_application, str):
            self.gauge_application = str(self.gauge_application)

        self._normalize_inlined_as_list(slot_name="hole_diameter", slot_type=Quantity, key_name="value", keyed=False)

        if self.drilling_tool is not None and not isinstance(self.drilling_tool, str):
            self.drilling_tool = str(self.drilling_tool)

        if self.depth_increments is not None and not isinstance(self.depth_increments, str):
            self.depth_increments = str(self.depth_increments)

        if self.zero_depth_method is not None and not isinstance(self.zero_depth_method, str):
            self.zero_depth_method = str(self.zero_depth_method)

        if self.stress_evaluation_method is not None and not isinstance(self.stress_evaluation_method, str):
            self.stress_evaluation_method = str(self.stress_evaluation_method)

        if self.apparent_strain_compensation is not None and not isinstance(self.apparent_strain_compensation, str):
            self.apparent_strain_compensation = str(self.apparent_strain_compensation)

        if self.based_on is not None and not isinstance(self.based_on, HoleDrillingProcedureId):
            self.based_on = HoleDrillingProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, HoleDrillingProcedureId):
            self.previous_version = HoleDrillingProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class RingCoreMillingProcedure(Procedure):
    """
    Plan of a micro-scale residual-stress measurement by FIB ring-core milling, with relief measured by image
    correlation or by nanoindentation.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "RingCoreMillingProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.RingCoreMillingProcedure

    id: Union[str, RingCoreMillingProcedureId] = None
    ion_beam_voltage: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    ion_beam_current: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    milling_path: Optional[str] = None
    pillar_diameter: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    trench_depth: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    relief_measurement: Optional[str] = None
    based_on: Optional[Union[str, RingCoreMillingProcedureId]] = None
    previous_version: Optional[Union[str, RingCoreMillingProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, RingCoreMillingProcedureId):
            self.id = RingCoreMillingProcedureId(self.id)

        self._normalize_inlined_as_list(slot_name="ion_beam_voltage", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="ion_beam_current", slot_type=Quantity, key_name="value", keyed=False)

        if self.milling_path is not None and not isinstance(self.milling_path, str):
            self.milling_path = str(self.milling_path)

        self._normalize_inlined_as_list(slot_name="pillar_diameter", slot_type=Quantity, key_name="value", keyed=False)

        self._normalize_inlined_as_list(slot_name="trench_depth", slot_type=Quantity, key_name="value", keyed=False)

        if self.relief_measurement is not None and not isinstance(self.relief_measurement, str):
            self.relief_measurement = str(self.relief_measurement)

        if self.based_on is not None and not isinstance(self.based_on, RingCoreMillingProcedureId):
            self.based_on = RingCoreMillingProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, RingCoreMillingProcedureId):
            self.previous_version = RingCoreMillingProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class ModelCalibration(Procedure):
    """
    Record of how parameters of a process model were obtained from experiments, and how the uncertainty of its results
    was assessed. Links calibration data to the model parameters.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "ModelCalibration"
    class_model_uri: ClassVar[URIRef] = DP_MSE.ModelCalibration

    id: Union[str, ModelCalibrationId] = None
    calibrated_model: Optional[str] = None
    calibrated_parameters: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    calibration_experiment: Optional[Union[Union[str, DatasetId], list[Union[str, DatasetId]]]] = empty_list()
    fitting_method: Optional[str] = None
    uncertainty_method: Optional[str] = None
    based_on: Optional[Union[str, ModelCalibrationId]] = None
    previous_version: Optional[Union[str, ModelCalibrationId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ModelCalibrationId):
            self.id = ModelCalibrationId(self.id)

        if self.calibrated_model is not None and not isinstance(self.calibrated_model, str):
            self.calibrated_model = str(self.calibrated_model)

        self._normalize_inlined_as_list(slot_name="calibrated_parameters", slot_type=Quantity, key_name="value", keyed=False)

        if not isinstance(self.calibration_experiment, list):
            self.calibration_experiment = [self.calibration_experiment] if self.calibration_experiment is not None else []
        self.calibration_experiment = [v if isinstance(v, DatasetId) else DatasetId(v) for v in self.calibration_experiment]

        if self.fitting_method is not None and not isinstance(self.fitting_method, str):
            self.fitting_method = str(self.fitting_method)

        if self.uncertainty_method is not None and not isinstance(self.uncertainty_method, str):
            self.uncertainty_method = str(self.uncertainty_method)

        if self.based_on is not None and not isinstance(self.based_on, ModelCalibrationId):
            self.based_on = ModelCalibrationId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, ModelCalibrationId):
            self.previous_version = ModelCalibrationId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class SimulationProcedure(Procedure):
    """
    A simulation of a manufacturing process or of the material response, described like a test procedure. Fitted
    parameters are recorded with ModelCalibration.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "SimulationProcedure"
    class_model_uri: ClassVar[URIRef] = DP_MSE.SimulationProcedure

    id: Union[str, SimulationProcedureId] = None
    model_kind: Optional[Union[dict, DefinedTerm]] = None
    simulation_software: Optional[str] = None
    discretisation: Optional[str] = None
    time_step: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    heat_source_model: Optional[Union[dict, DefinedTerm]] = None
    heat_source_parameters: Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]] = empty_list()
    modelled_effects: Optional[str] = None
    boundary_conditions: Optional[str] = None
    initial_state: Optional[str] = None
    input_data_source: Optional[str] = None
    validation_kind: Optional[Union[dict[Union[str, DefinedTermId], Union[dict, DefinedTerm]], list[Union[dict, DefinedTerm]]]] = empty_dict()
    validated_quantities: Optional[str] = None
    simulation_couplings: Optional[Union[Union[dict, SimulationCoupling], list[Union[dict, SimulationCoupling]]]] = empty_list()
    model_calibrations: Optional[Union[Union[str, ModelCalibrationId], list[Union[str, ModelCalibrationId]]]] = empty_list()
    based_on: Optional[Union[str, SimulationProcedureId]] = None
    previous_version: Optional[Union[str, SimulationProcedureId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SimulationProcedureId):
            self.id = SimulationProcedureId(self.id)

        if self.model_kind is not None and not isinstance(self.model_kind, DefinedTerm):
            self.model_kind = DefinedTerm(**as_dict(self.model_kind))

        if self.simulation_software is not None and not isinstance(self.simulation_software, str):
            self.simulation_software = str(self.simulation_software)

        if self.discretisation is not None and not isinstance(self.discretisation, str):
            self.discretisation = str(self.discretisation)

        self._normalize_inlined_as_list(slot_name="time_step", slot_type=Quantity, key_name="value", keyed=False)

        if self.heat_source_model is not None and not isinstance(self.heat_source_model, DefinedTerm):
            self.heat_source_model = DefinedTerm(**as_dict(self.heat_source_model))

        self._normalize_inlined_as_list(slot_name="heat_source_parameters", slot_type=Quantity, key_name="value", keyed=False)

        if self.modelled_effects is not None and not isinstance(self.modelled_effects, str):
            self.modelled_effects = str(self.modelled_effects)

        if self.boundary_conditions is not None and not isinstance(self.boundary_conditions, str):
            self.boundary_conditions = str(self.boundary_conditions)

        if self.initial_state is not None and not isinstance(self.initial_state, str):
            self.initial_state = str(self.initial_state)

        if self.input_data_source is not None and not isinstance(self.input_data_source, str):
            self.input_data_source = str(self.input_data_source)

        self._normalize_inlined_as_list(slot_name="validation_kind", slot_type=DefinedTerm, key_name="id", keyed=True)

        if self.validated_quantities is not None and not isinstance(self.validated_quantities, str):
            self.validated_quantities = str(self.validated_quantities)

        if not isinstance(self.simulation_couplings, list):
            self.simulation_couplings = [self.simulation_couplings] if self.simulation_couplings is not None else []
        self.simulation_couplings = [v if isinstance(v, SimulationCoupling) else SimulationCoupling(**as_dict(v)) for v in self.simulation_couplings]

        if not isinstance(self.model_calibrations, list):
            self.model_calibrations = [self.model_calibrations] if self.model_calibrations is not None else []
        self.model_calibrations = [v if isinstance(v, ModelCalibrationId) else ModelCalibrationId(v) for v in self.model_calibrations]

        if self.based_on is not None and not isinstance(self.based_on, SimulationProcedureId):
            self.based_on = SimulationProcedureId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, SimulationProcedureId):
            self.previous_version = SimulationProcedureId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class SystemIdentification(ModelCalibration):
    """
    Record of how a dynamic process model was identified from measured data for control, an observer or a simulation.
    A kind of ModelCalibration.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Plan"]
    class_class_curie: ClassVar[str] = "prov:Plan"
    class_name: ClassVar[str] = "SystemIdentification"
    class_model_uri: ClassVar[URIRef] = DP_MSE.SystemIdentification

    id: Union[str, SystemIdentificationId] = None
    excitation_signal: Optional[str] = None
    operating_point: Optional[str] = None
    model_structure: Optional[Union[dict, DefinedTerm]] = None
    model_order: Optional[int] = None
    identification_mode: Optional[str] = None
    based_on: Optional[Union[str, SystemIdentificationId]] = None
    previous_version: Optional[Union[str, SystemIdentificationId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SystemIdentificationId):
            self.id = SystemIdentificationId(self.id)

        if self.excitation_signal is not None and not isinstance(self.excitation_signal, str):
            self.excitation_signal = str(self.excitation_signal)

        if self.operating_point is not None and not isinstance(self.operating_point, str):
            self.operating_point = str(self.operating_point)

        if self.model_structure is not None and not isinstance(self.model_structure, DefinedTerm):
            self.model_structure = DefinedTerm(**as_dict(self.model_structure))

        if self.model_order is not None and not isinstance(self.model_order, int):
            self.model_order = int(self.model_order)

        if self.identification_mode is not None and not isinstance(self.identification_mode, str):
            self.identification_mode = str(self.identification_mode)

        if self.based_on is not None and not isinstance(self.based_on, SystemIdentificationId):
            self.based_on = SystemIdentificationId(self.based_on)

        if self.previous_version is not None and not isinstance(self.previous_version, SystemIdentificationId):
            self.previous_version = SystemIdentificationId(self.previous_version)

        super().__post_init__(**kwargs)
        self.record_type = str(self.class_name)


@dataclass(repr=False)
class QualitativeAttribute(YAMLRoot):
    """
    A piece of information that is attributed to an Entity, Activity or AgenticEntity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PROV["Entity"]
    class_class_curie: ClassVar[str] = "prov:Entity"
    class_name: ClassVar[str] = "QualitativeAttribute"
    class_model_uri: ClassVar[URIRef] = DP_MSE.QualitativeAttribute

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.QuantitativeAttribute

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Quantity

    value: float = None
    has_quantity_type: Union[str, DefinedTermId] = None
    value_role: Optional[Union[str, "ValueRoleEnum"]] = None
    lower_bound: Optional[float] = None
    upper_bound: Optional[float] = None
    reported_value: Optional[str] = None
    uncertainty: Optional[float] = None
    number_of_values: Optional[int] = None
    statistic: Optional[Union[str, "StatisticEnum"]] = None
    derivation: Optional[Union[dict, Derivation]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.value_role is not None and not isinstance(self.value_role, ValueRoleEnum):
            self.value_role = ValueRoleEnum(self.value_role)

        if self.lower_bound is not None and not isinstance(self.lower_bound, float):
            self.lower_bound = float(self.lower_bound)

        if self.upper_bound is not None and not isinstance(self.upper_bound, float):
            self.upper_bound = float(self.upper_bound)

        if self.reported_value is not None and not isinstance(self.reported_value, str):
            self.reported_value = str(self.reported_value)

        if self.uncertainty is not None and not isinstance(self.uncertainty, float):
            self.uncertainty = float(self.uncertainty)

        if self.number_of_values is not None and not isinstance(self.number_of_values, int):
            self.number_of_values = int(self.number_of_values)

        if self.statistic is not None and not isinstance(self.statistic, StatisticEnum):
            self.statistic = StatisticEnum(self.statistic)

        if self.derivation is not None and not isinstance(self.derivation, Derivation):
            self.derivation = Derivation(**as_dict(self.derivation))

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Relationship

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Software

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.SupportiveEntity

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Attribution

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.ChecksumAlgorithm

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Concept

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.ConceptScheme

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Document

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Frequency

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Geometry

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Identifier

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.LegalResource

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.LicenseDocument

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.LinguisticSystem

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.MediaType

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.MediaTypeOrExtent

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.PeriodOfTime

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Policy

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.ProvenanceStatement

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Resource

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.RightsStatement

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Role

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Standard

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.Surrounding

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
    class_model_uri: ClassVar[URIRef] = DP_MSE.TimeInstant

    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


# Enumerations
class AxisEnum(EnumDefinitionImpl):
    """
    Axis of the workpiece frame along which layers are stacked.
    """
    x_axis = PermissibleValue(
        text="x_axis",
        description="Positive x axis of the workpiece or machine frame.")
    y_axis = PermissibleValue(
        text="y_axis",
        description="Positive y axis.")
    z_axis = PermissibleValue(
        text="z_axis",
        description="Positive z axis.")
    negative_x_axis = PermissibleValue(
        text="negative_x_axis",
        description="Negative x axis.")
    negative_y_axis = PermissibleValue(
        text="negative_y_axis",
        description="Negative y axis.")
    negative_z_axis = PermissibleValue(
        text="negative_z_axis",
        description="Negative z axis.")
    other = PermissibleValue(
        text="other",
        description="Another axis; describe it in frame_origin.")

    _defn = EnumDefinition(
        name="AxisEnum",
        description="Axis of the workpiece frame along which layers are stacked.",
    )

class BaseOilEnum(EnumDefinitionImpl):
    """
    Base oil and, for greases, the thickener.
    """
    mineral = PermissibleValue(
        text="mineral",
        description="Mineral oil.")
    pao = PermissibleValue(
        text="pao",
        description="Polyalphaolefin.")
    pag = PermissibleValue(
        text="pag",
        description="Polyalkylene glycol.")
    ester = PermissibleValue(
        text="ester",
        description="Synthetic ester.")
    other = PermissibleValue(
        text="other",
        description="Another base oil; name it in lubricant_designation.")

    _defn = EnumDefinition(
        name="BaseOilEnum",
        description="Base oil and, for greases, the thickener.",
    )

class BondTypeEnum(EnumDefinitionImpl):
    """
    Bonding mechanism found, with the evidence.
    """
    metallurgical = PermissibleValue(text="metallurgical")
    form_fit = PermissibleValue(text="form_fit")
    force_fit = PermissibleValue(text="force_fit")

    _defn = EnumDefinition(
        name="BondTypeEnum",
        description="Bonding mechanism found, with the evidence.",
    )

class ChemicalElementEnum(EnumDefinitionImpl):
    """
    Chemical elements by symbol. Named compounds (e.g. oxides) go into compound_formula instead.
    """
    H = PermissibleValue(
        text="H",
        title="hydrogen")
    He = PermissibleValue(
        text="He",
        title="helium")
    Li = PermissibleValue(
        text="Li",
        title="lithium")
    Be = PermissibleValue(
        text="Be",
        title="beryllium")
    B = PermissibleValue(
        text="B",
        title="boron")
    C = PermissibleValue(
        text="C",
        title="carbon")
    N = PermissibleValue(
        text="N",
        title="nitrogen")
    O = PermissibleValue(
        text="O",
        title="oxygen")
    F = PermissibleValue(
        text="F",
        title="fluorine")
    Ne = PermissibleValue(
        text="Ne",
        title="neon")
    Na = PermissibleValue(
        text="Na",
        title="sodium")
    Mg = PermissibleValue(
        text="Mg",
        title="magnesium")
    Al = PermissibleValue(
        text="Al",
        title="aluminium")
    Si = PermissibleValue(
        text="Si",
        title="silicon")
    P = PermissibleValue(
        text="P",
        title="phosphorus")
    S = PermissibleValue(
        text="S",
        title="sulfur")
    Cl = PermissibleValue(
        text="Cl",
        title="chlorine")
    Ar = PermissibleValue(
        text="Ar",
        title="argon")
    K = PermissibleValue(
        text="K",
        title="potassium")
    Ca = PermissibleValue(
        text="Ca",
        title="calcium")
    Sc = PermissibleValue(
        text="Sc",
        title="scandium")
    Ti = PermissibleValue(
        text="Ti",
        title="titanium")
    V = PermissibleValue(
        text="V",
        title="vanadium")
    Cr = PermissibleValue(
        text="Cr",
        title="chromium")
    Mn = PermissibleValue(
        text="Mn",
        title="manganese")
    Fe = PermissibleValue(
        text="Fe",
        title="iron")
    Co = PermissibleValue(
        text="Co",
        title="cobalt")
    Ni = PermissibleValue(
        text="Ni",
        title="nickel")
    Cu = PermissibleValue(
        text="Cu",
        title="copper")
    Zn = PermissibleValue(
        text="Zn",
        title="zinc")
    Ga = PermissibleValue(
        text="Ga",
        title="gallium")
    Ge = PermissibleValue(
        text="Ge",
        title="germanium")
    As = PermissibleValue(
        text="As",
        title="arsenic")
    Se = PermissibleValue(
        text="Se",
        title="selenium")
    Br = PermissibleValue(
        text="Br",
        title="bromine")
    Kr = PermissibleValue(
        text="Kr",
        title="krypton")
    Rb = PermissibleValue(
        text="Rb",
        title="rubidium")
    Sr = PermissibleValue(
        text="Sr",
        title="strontium")
    Y = PermissibleValue(
        text="Y",
        title="yttrium")
    Zr = PermissibleValue(
        text="Zr",
        title="zirconium")
    Nb = PermissibleValue(
        text="Nb",
        title="niobium")
    Mo = PermissibleValue(
        text="Mo",
        title="molybdenum")
    Tc = PermissibleValue(
        text="Tc",
        title="technetium")
    Ru = PermissibleValue(
        text="Ru",
        title="ruthenium")
    Rh = PermissibleValue(
        text="Rh",
        title="rhodium")
    Pd = PermissibleValue(
        text="Pd",
        title="palladium")
    Ag = PermissibleValue(
        text="Ag",
        title="silver")
    Cd = PermissibleValue(
        text="Cd",
        title="cadmium")
    In = PermissibleValue(
        text="In",
        title="indium")
    Sn = PermissibleValue(
        text="Sn",
        title="tin")
    Sb = PermissibleValue(
        text="Sb",
        title="antimony")
    Te = PermissibleValue(
        text="Te",
        title="tellurium")
    I = PermissibleValue(
        text="I",
        title="iodine")
    Xe = PermissibleValue(
        text="Xe",
        title="xenon")
    Cs = PermissibleValue(
        text="Cs",
        title="caesium")
    Ba = PermissibleValue(
        text="Ba",
        title="barium")
    La = PermissibleValue(
        text="La",
        title="lanthanum")
    Ce = PermissibleValue(
        text="Ce",
        title="cerium")
    Pr = PermissibleValue(
        text="Pr",
        title="praseodymium")
    Nd = PermissibleValue(
        text="Nd",
        title="neodymium")
    Pm = PermissibleValue(
        text="Pm",
        title="promethium")
    Sm = PermissibleValue(
        text="Sm",
        title="samarium")
    Eu = PermissibleValue(
        text="Eu",
        title="europium")
    Gd = PermissibleValue(
        text="Gd",
        title="gadolinium")
    Tb = PermissibleValue(
        text="Tb",
        title="terbium")
    Dy = PermissibleValue(
        text="Dy",
        title="dysprosium")
    Ho = PermissibleValue(
        text="Ho",
        title="holmium")
    Er = PermissibleValue(
        text="Er",
        title="erbium")
    Tm = PermissibleValue(
        text="Tm",
        title="thulium")
    Yb = PermissibleValue(
        text="Yb",
        title="ytterbium")
    Lu = PermissibleValue(
        text="Lu",
        title="lutetium")
    Hf = PermissibleValue(
        text="Hf",
        title="hafnium")
    Ta = PermissibleValue(
        text="Ta",
        title="tantalum")
    W = PermissibleValue(
        text="W",
        title="tungsten")
    Re = PermissibleValue(
        text="Re",
        title="rhenium")
    Os = PermissibleValue(
        text="Os",
        title="osmium")
    Ir = PermissibleValue(
        text="Ir",
        title="iridium")
    Pt = PermissibleValue(
        text="Pt",
        title="platinum")
    Au = PermissibleValue(
        text="Au",
        title="gold")
    Hg = PermissibleValue(
        text="Hg",
        title="mercury")
    Tl = PermissibleValue(
        text="Tl",
        title="thallium")
    Pb = PermissibleValue(
        text="Pb",
        title="lead")
    Bi = PermissibleValue(
        text="Bi",
        title="bismuth")
    Po = PermissibleValue(
        text="Po",
        title="polonium")
    At = PermissibleValue(
        text="At",
        title="astatine")
    Rn = PermissibleValue(
        text="Rn",
        title="radon")
    Fr = PermissibleValue(
        text="Fr",
        title="francium")
    Ra = PermissibleValue(
        text="Ra",
        title="radium")
    Ac = PermissibleValue(
        text="Ac",
        title="actinium")
    Th = PermissibleValue(
        text="Th",
        title="thorium")
    Pa = PermissibleValue(
        text="Pa",
        title="protactinium")
    U = PermissibleValue(
        text="U",
        title="uranium")
    Np = PermissibleValue(
        text="Np",
        title="neptunium")
    Pu = PermissibleValue(
        text="Pu",
        title="plutonium")
    Am = PermissibleValue(
        text="Am",
        title="americium")
    Cm = PermissibleValue(
        text="Cm",
        title="curium")
    Bk = PermissibleValue(
        text="Bk",
        title="berkelium")
    Cf = PermissibleValue(
        text="Cf",
        title="californium")
    Es = PermissibleValue(
        text="Es",
        title="einsteinium")
    Fm = PermissibleValue(
        text="Fm",
        title="fermium")
    Md = PermissibleValue(
        text="Md",
        title="mendelevium")
    No = PermissibleValue(
        text="No",
        title="nobelium")
    Lr = PermissibleValue(
        text="Lr",
        title="lawrencium")
    Rf = PermissibleValue(
        text="Rf",
        title="rutherfordium")
    Db = PermissibleValue(
        text="Db",
        title="dubnium")
    Sg = PermissibleValue(
        text="Sg",
        title="seaborgium")
    Bh = PermissibleValue(
        text="Bh",
        title="bohrium")
    Hs = PermissibleValue(
        text="Hs",
        title="hassium")
    Mt = PermissibleValue(
        text="Mt",
        title="meitnerium")
    Ds = PermissibleValue(
        text="Ds",
        title="darmstadtium")
    Rg = PermissibleValue(
        text="Rg",
        title="roentgenium")
    Cn = PermissibleValue(
        text="Cn",
        title="copernicium")
    Nh = PermissibleValue(
        text="Nh",
        title="nihonium")
    Fl = PermissibleValue(
        text="Fl",
        title="flerovium")
    Mc = PermissibleValue(
        text="Mc",
        title="moscovium")
    Lv = PermissibleValue(
        text="Lv",
        title="livermorium")
    Ts = PermissibleValue(
        text="Ts",
        title="tennessine")
    Og = PermissibleValue(
        text="Og",
        title="oganesson")

    _defn = EnumDefinition(
        name="ChemicalElementEnum",
        description="Chemical elements by symbol. Named compounds (e.g. oxides) go into compound_formula instead.",
    )

class CompositionBasisEnum(EnumDefinitionImpl):
    """
    Whether the fraction is by mass, by atoms, by volume or by moles.
    """
    mass_fraction = PermissibleValue(
        text="mass_fraction",
        description="By mass (wt%).")
    atomic_fraction = PermissibleValue(
        text="atomic_fraction",
        description="By atoms (at%).")
    volume_fraction = PermissibleValue(
        text="volume_fraction",
        description="By volume (vol%).")
    molar_fraction = PermissibleValue(
        text="molar_fraction",
        description="By amount of substance (mol%).")

    _defn = EnumDefinition(
        name="CompositionBasisEnum",
        description="Whether the fraction is by mass, by atoms, by volume or by moles.",
    )

class CompositionSourceEnum(EnumDefinitionImpl):
    """
    Where the composition comes from.
    """
    certificate = PermissibleValue(
        text="certificate",
        description="From the inspection certificate of the lot.")
    specification = PermissibleValue(
        text="specification",
        description="From a standard or material specification.")
    nominal = PermissibleValue(
        text="nominal",
        description="Nominal composition (e.g. catalogue value).")
    measured = PermissibleValue(
        text="measured",
        description="Measured on the lot or deposit.")
    designed = PermissibleValue(
        text="designed",
        description="Designed composition of a graded or mixed material.")

    _defn = EnumDefinition(
        name="CompositionSourceEnum",
        description="Where the composition comes from.",
    )

class DesignTypeEnum(EnumDefinitionImpl):
    """
    Type of design.
    """
    full_factorial = PermissibleValue(text="full_factorial")
    fractional_factorial = PermissibleValue(text="fractional_factorial")
    taguchi_orthogonal_array = PermissibleValue(text="taguchi_orthogonal_array")
    central_composite = PermissibleValue(text="central_composite")
    one_factor_at_a_time = PermissibleValue(text="one_factor_at_a_time")
    screening = PermissibleValue(text="screening")

    _defn = EnumDefinition(
        name="DesignTypeEnum",
        description="Type of design.",
    )

class DeviceKindEnum(EnumDefinitionImpl):
    """
    Kinds of machines, instruments, sensors and tools: values for the type of a Machine, Tool or IntegratedSensor. The
    meaning of each value is a dp_MSE vocabulary IRI; the matching PMDco device class is given as a mapping (manifest
    decision D7).
    """
    ded_machine = PermissibleValue(
        text="ded_machine",
        description="""A machine that carries out directed energy deposition (energy source, feedstock delivery and motion system).""",
        meaning=DP_MSE_VOCAB["ded_machine"])
    pbf_machine = PermissibleValue(
        text="pbf_machine",
        description="""A machine for laser or electron-beam powder bed fusion (beam, scanner, build platform, recoater, chamber).""",
        meaning=DP_MSE_VOCAB["pbf_machine"])
    material_extrusion_printer = PermissibleValue(
        text="material_extrusion_printer",
        description="FFF / FDM printer for polymer or metal-filled filament.",
        meaning=DP_MSE_VOCAB["material_extrusion_printer"])
    recoater = PermissibleValue(
        text="recoater",
        description="Blade, brush, roller or rake that spreads each powder layer.",
        meaning=DP_MSE_VOCAB["recoater"])
    welding_power_source = PermissibleValue(
        text="welding_power_source",
        description="Power source that supplies and controls the arc of an arc process.",
        meaning=DP_MSE_VOCAB["welding_power_source"])
    laser_source = PermissibleValue(
        text="laser_source",
        description="Laser that delivers the beam for a laser process.",
        meaning=DP_MSE_VOCAB["laser_source"])
    laser_processing_head = PermissibleValue(
        text="laser_processing_head",
        description="""Optics that collimate and focus the beam onto the workpiece, often combined with the powder or wire nozzle.""",
        meaning=DP_MSE_VOCAB["laser_processing_head"])
    wire_feeder = PermissibleValue(
        text="wire_feeder",
        description="Device that feeds the filler wire at a set speed.",
        meaning=DP_MSE_VOCAB["wire_feeder"])
    welding_torch = PermissibleValue(
        text="welding_torch",
        description="""Torch of an arc process (GMAW, GTAW or plasma torch) with gas nozzle and contact tip or electrode.""",
        meaning=DP_MSE_VOCAB["welding_torch"])
    powder_feeder = PermissibleValue(
        text="powder_feeder",
        description="Device that meters powder into a carrier gas stream.",
        meaning=DP_MSE_VOCAB["powder_feeder"])
    powder_nozzle = PermissibleValue(
        text="powder_nozzle",
        description="Nozzle that delivers the powder stream (and gases) to the melt pool.",
        meaning=DP_MSE_VOCAB["powder_nozzle"])
    auxiliary_thermal_device = PermissibleValue(
        text="auxiliary_thermal_device",
        description="""Device that heats or cools the substrate or part during deposition (cooled plate, heater, air nozzle, fins and fan).""",
        meaning=DP_MSE_VOCAB["auxiliary_thermal_device"])
    protective_enclosure = PermissibleValue(
        text="protective_enclosure",
        description="""Chamber, glove box or local shield that keeps the deposition zone under a controlled atmosphere.""",
        meaning=DP_MSE_VOCAB["protective_enclosure"])
    thermocouple = PermissibleValue(
        text="thermocouple",
        description="Thermocouple used to measure temperatures during the process or a test.",
        meaning=DP_MSE_VOCAB["thermocouple"])
    pyrometer = PermissibleValue(
        text="pyrometer",
        description="Non-contact temperature sensor measuring thermal radiation in one or two wavelength bands.",
        meaning=DP_MSE_VOCAB["pyrometer"])
    thermographic_camera = PermissibleValue(
        text="thermographic_camera",
        description="Camera that images thermal radiation for temperature fields (NIR, SWIR, MWIR).",
        meaning=DP_MSE_VOCAB["thermographic_camera"])
    process_camera = PermissibleValue(
        text="process_camera",
        description="""Camera that images the melt pool, arc, droplets or plume (visible or near-infrared, coaxial or paraxial).""",
        meaning=DP_MSE_VOCAB["process_camera"])
    profile_scanner = PermissibleValue(
        text="profile_scanner",
        description="""Laser line scanner, structured-light or triangulation sensor for the geometry of layers and parts.""",
        meaning=DP_MSE_VOCAB["profile_scanner"])
    gas_analyser = PermissibleValue(
        text="gas_analyser",
        description="Analyser for O₂ or H₂O content of the build atmosphere.",
        meaning=DP_MSE_VOCAB["gas_analyser"])
    electrical_signal_acquisition_system = PermissibleValue(
        text="electrical_signal_acquisition_system",
        description="Current and voltage sensors with oscilloscope or DAQ for arc signals.",
        meaning=DP_MSE_VOCAB["electrical_signal_acquisition_system"])
    optical_emission_spectrometer = PermissibleValue(
        text="optical_emission_spectrometer",
        description="Spectrometer recording the optical emission of the process zone or plume.",
        meaning=DP_MSE_VOCAB["optical_emission_spectrometer"])
    strain_gauge = PermissibleValue(
        text="strain_gauge",
        description="""Strain gauge on, or embedded in, the substrate or part; also the rosettes of hole drilling (glued foil or deposited thin film).""",
        meaning=DP_MSE_VOCAB["strain_gauge"])
    tensile_testing_machine = PermissibleValue(
        text="tensile_testing_machine",
        description="Testing machine for tensile tests.",
        meaning=DP_MSE_VOCAB["tensile_testing_machine"])
    extensometer = PermissibleValue(
        text="extensometer",
        description="Device that measures the extension of a gauge length during a test.",
        meaning=DP_MSE_VOCAB["extensometer"])
    load_cell = PermissibleValue(
        text="load_cell",
        description="Force transducer of a testing machine.",
        meaning=DP_MSE_VOCAB["load_cell"])
    hardness_testing_machine = PermissibleValue(
        text="hardness_testing_machine",
        description="Testing machine for indentation hardness.",
        meaning=DP_MSE_VOCAB["hardness_testing_machine"])
    fatigue_testing_machine = PermissibleValue(
        text="fatigue_testing_machine",
        description="Testing machine for cyclic loading (servo-hydraulic, resonant, electromechanical).",
        meaning=DP_MSE_VOCAB["fatigue_testing_machine"])
    dic_system = PermissibleValue(
        text="dic_system",
        description="Camera system and software for digital image correlation.",
        meaning=DP_MSE_VOCAB["dic_system"])
    scanning_electron_microscope = PermissibleValue(
        text="scanning_electron_microscope",
        description="Scanning electron microscope, with detectors for EDS or EBSD.",
        meaning=DP_MSE_VOCAB["scanning_electron_microscope"])
    optical_microscope = PermissibleValue(
        text="optical_microscope",
        description="Light microscope for metallography.",
        meaning=DP_MSE_VOCAB["optical_microscope"])
    x_ray_diffractometer = PermissibleValue(
        text="x_ray_diffractometer",
        description="Diffractometer for phase, texture or residual-stress analysis.",
        meaning=DP_MSE_VOCAB["x_ray_diffractometer"])
    ct_system = PermissibleValue(
        text="ct_system",
        description="X-ray computed tomography system.",
        meaning=DP_MSE_VOCAB["ct_system"])
    tribometer = PermissibleValue(
        text="tribometer",
        description="Wear and friction testing machine.",
        meaning=DP_MSE_VOCAB["tribometer"])
    surface_profilometer = PermissibleValue(
        text="surface_profilometer",
        description="Stylus or optical instrument for surface roughness.",
        meaning=DP_MSE_VOCAB["surface_profilometer"])
    caliper = PermissibleValue(
        text="caliper",
        description="Hand-held instrument for specimen dimensions.",
        meaning=DP_MSE_VOCAB["caliper"])
    coordinate_measuring_machine = PermissibleValue(
        text="coordinate_measuring_machine",
        description="Tactile or optical coordinate measuring machine.",
        meaning=DP_MSE_VOCAB["coordinate_measuring_machine"])
    composition_analyser = PermissibleValue(
        text="composition_analyser",
        description="""Instrument for chemical composition (OES, ICP-OES, GDOES, XRF spectrometers; C/S and O/N/H analysers).""",
        meaning=DP_MSE_VOCAB["composition_analyser"])
    magnetometer = PermissibleValue(
        text="magnetometer",
        description="""Instrument for magnetic properties or ferromagnetic phase content (vibrating or spinner magnetometer, Feritscope).""",
        meaning=DP_MSE_VOCAB["magnetometer"])
    potentiostat = PermissibleValue(
        text="potentiostat",
        description="Instrument for electrochemical corrosion tests (polarisation, EIS).",
        meaning=DP_MSE_VOCAB["potentiostat"])
    differential_scanning_calorimeter = PermissibleValue(
        text="differential_scanning_calorimeter",
        description="Instrument for thermal analysis.",
        meaning=DP_MSE_VOCAB["differential_scanning_calorimeter"])
    furnace = PermissibleValue(
        text="furnace",
        description="Furnace for heat treatment (tube, muffle, vacuum, resistance).",
        meaning=DP_MSE_VOCAB["furnace"])
    cutting_device = PermissibleValue(
        text="cutting_device",
        description="Device for specimen extraction (wire EDM, saw, water jet).",
        meaning=DP_MSE_VOCAB["cutting_device"])
    grinding_machine = PermissibleValue(
        text="grinding_machine",
        description="Grinding machine for specimen preparation.",
        meaning=DP_MSE_VOCAB["grinding_machine"])
    polishing_machine = PermissibleValue(
        text="polishing_machine",
        description="Polishing machine for specimen preparation.",
        meaning=DP_MSE_VOCAB["polishing_machine"])
    lathe = PermissibleValue(
        text="lathe",
        description="Lathe for turning specimens or parts.",
        meaning=DP_MSE_VOCAB["lathe"])
    milling_machine = PermissibleValue(
        text="milling_machine",
        description="Milling machine for machining walls, specimens or substrates.",
        meaning=DP_MSE_VOCAB["milling_machine"])
    powder_mixer = PermissibleValue(
        text="powder_mixer",
        description="Tumbler, mixer or ball mill for blending or milling powders.",
        meaning=DP_MSE_VOCAB["powder_mixer"])
    sieve_shaker = PermissibleValue(
        text="sieve_shaker",
        description="Device for sieving powder into size fractions.",
        meaning=DP_MSE_VOCAB["sieve_shaker"])
    forming_press = PermissibleValue(
        text="forming_press",
        description="Extrusion or forging press.",
        meaning=DP_MSE_VOCAB["forming_press"])
    induction_heater = PermissibleValue(
        text="induction_heater",
        description="Induction heating unit for workpieces before forming or for hardening.",
        meaning=DP_MSE_VOCAB["induction_heater"])
    component_test_rig = PermissibleValue(
        text="component_test_rig",
        description="Test rig for machine elements (bearing rig such as FE8, gear rig, radial-load rig).",
        meaning=DP_MSE_VOCAB["component_test_rig"])
    force_dynamometer = PermissibleValue(
        text="force_dynamometer",
        description="""Multi-component dynamometer under the workpiece or fixture, with its natural frequency and threshold.""",
        meaning=DP_MSE_VOCAB["force_dynamometer"])
    machine_integrated_force_sensor = PermissibleValue(
        text="machine_integrated_force_sensor",
        description="""Strain gauges or piezo elements built into a machine component (spindle slide, fixture), calibrated against a reference force sensor.""",
        meaning=DP_MSE_VOCAB["machine_integrated_force_sensor"])
    tool_grinder = PermissibleValue(
        text="tool_grinder",
        description="CNC tool grinding machine.",
        meaning=DP_MSE_VOCAB["tool_grinder"])
    tool_measuring_machine = PermissibleValue(
        text="tool_measuring_machine",
        description="Optical or tactile machine measuring the geometry of cutting edges.",
        meaning=DP_MSE_VOCAB["tool_measuring_machine"])
    touch_probe = PermissibleValue(
        text="touch_probe",
        description="Tactile probe in a machine tool, used to align parts and measure shape offsets.",
        meaning=DP_MSE_VOCAB["touch_probe"])
    twin_disk_test_rig = PermissibleValue(
        text="twin_disk_test_rig",
        description="""Twin-disk machine for rolling–sliding contacts (traction curves, scuffing, model of gear contacts).""",
        meaning=DP_MSE_VOCAB["twin_disk_test_rig"])
    optical_tribometer = PermissibleValue(
        text="optical_tribometer",
        description="""Ball- or disk-on-glass tribometer measuring film thickness by thin-film colorimetric interferometry.""",
        meaning=DP_MSE_VOCAB["optical_tribometer"])
    precision_balance = PermissibleValue(
        text="precision_balance",
        description="Balance for gravimetric wear, with readability and repeatability.",
        meaning=DP_MSE_VOCAB["precision_balance"])
    scanning_acoustic_microscope = PermissibleValue(
        text="scanning_acoustic_microscope",
        description="""Ultrasonic microscope (pulse-echo) for subsurface defects and bonds, with transducer frequency, focal distance and detection limit.""",
        meaning=DP_MSE_VOCAB["scanning_acoustic_microscope"])
    fringe_projection_system = PermissibleValue(
        text="fringe_projection_system",
        description="Structured-light 3D sensor with a projector and one or more cameras.",
        meaning=DP_MSE_VOCAB["fringe_projection_system"])
    measuring_endoscope = PermissibleValue(
        text="measuring_endoscope",
        description="""Rigid or fibre-optic endoscope with structured-light 3D measurement for confined spaces (forming tools, turbine blades).""",
        meaning=DP_MSE_VOCAB["measuring_endoscope"])
    focus_variation_microscope = PermissibleValue(
        text="focus_variation_microscope",
        description="""Optical topography instrument that finds the height of each point from the sharpest focus in a vertical scan.""",
        meaning=DP_MSE_VOCAB["focus_variation_microscope"])
    confocal_microscope = PermissibleValue(
        text="confocal_microscope",
        description="Confocal (laser-scanning or spinning-disk) microscope used for areal topography.",
        meaning=DP_MSE_VOCAB["confocal_microscope"])
    coherence_scanning_interferometer = PermissibleValue(
        text="coherence_scanning_interferometer",
        description="""White-light interferometer that finds surface heights from the coherence peak during a vertical scan.""",
        meaning=DP_MSE_VOCAB["coherence_scanning_interferometer"])
    atomic_force_microscope = PermissibleValue(
        text="atomic_force_microscope",
        description="Atomic force microscope, here as reference instrument for topography calibration.",
        meaning=DP_MSE_VOCAB["atomic_force_microscope"])
    energy_dispersive_detector = PermissibleValue(
        text="energy_dispersive_detector",
        description="""Semiconductor detector resolving photon energy (e.g. LN₂-cooled Ge), with energy resolution and dead time.""",
        meaning=DP_MSE_VOCAB["energy_dispersive_detector"])
    hole_drilling_device = PermissibleValue(
        text="hole_drilling_device",
        description="Device for incremental hole drilling with a high-speed cutter and depth control.",
        meaning=DP_MSE_VOCAB["hole_drilling_device"])
    fib_sem_dual_beam = PermissibleValue(
        text="fib_sem_dual_beam",
        description="Scanning electron microscope with a focused ion beam column for milling.",
        meaning=DP_MSE_VOCAB["fib_sem_dual_beam"])
    deep_rolling_tool = PermissibleValue(
        text="deep_rolling_tool",
        description="""Hydrostatic or mechanical rolling tool with balls or rollers, mounted on a lathe or machining centre.""",
        meaning=DP_MSE_VOCAB["deep_rolling_tool"])

    _defn = EnumDefinition(
        name="DeviceKindEnum",
        description="""Kinds of machines, instruments, sensors and tools: values for the type of a Machine, Tool or IntegratedSensor. The meaning of each value is a dp_MSE vocabulary IRI; the matching PMDco device class is given as a mapping (manifest decision D7).""",
    )

class EnclosureKindEnum(EnumDefinitionImpl):
    """
    Kind of protective enclosure.
    """
    closed_chamber = PermissibleValue(text="closed_chamber")
    glove_box = PermissibleValue(
        text="glove_box",
        description="Glove box with gas purification.")
    local_shield = PermissibleValue(text="local_shield")
    vacuum_chamber = PermissibleValue(text="vacuum_chamber")

    _defn = EnumDefinition(
        name="EnclosureKindEnum",
        description="Kind of protective enclosure.",
    )

class EquipmentAttributeTypeEnum(EnumDefinitionImpl):
    """
    Types for the generic attributes of a Machine, Tool or IntegratedSensor and of their device configurations:
    technical data and set-up values of the device, not settings of the process. A generic attribute states its type
    as `type: {id: dp_mse_vocab:<value>}`.
    """
    number_of_axes = PermissibleValue(
        text="number_of_axes",
        description="Number of controlled motion axes of the deposition system, including positioner axes.",
        meaning=DP_MSE_VOCAB["number_of_axes"])
    motion_system_kind = PermissibleValue(
        text="motion_system_kind",
        description="""Kind of motion system (articulated robot, gantry, CNC table, hybrid machine) and whether the head or the table moves.""",
        meaning=DP_MSE_VOCAB["motion_system_kind"])
    positioning_accuracy = PermissibleValue(
        text="positioning_accuracy",
        description="Stated positioning accuracy or repeatability of the motion system.",
        meaning=DP_MSE_VOCAB["positioning_accuracy"])
    maximum_axis_acceleration = PermissibleValue(
        text="maximum_axis_acceleration",
        description="Maximum acceleration of a motion axis, which limits the actual speed at corners and path ends.",
        meaning=DP_MSE_VOCAB["maximum_axis_acceleration"])
    laser_source_type = PermissibleValue(
        text="laser_source_type",
        description="Kind of laser source (fibre, disc, diode, lamp- or diode-pumped Nd:YAG, CO₂).",
        meaning=DP_MSE_VOCAB["laser_source_type"])
    laser_wavelength = PermissibleValue(
        text="laser_wavelength",
        description="Emission wavelength of the laser source.",
        meaning=DP_MSE_VOCAB["laser_wavelength"])
    maximum_laser_power = PermissibleValue(
        text="maximum_laser_power",
        description="Maximum output power of the laser source.",
        meaning=DP_MSE_VOCAB["maximum_laser_power"])
    laser_operation_mode = PermissibleValue(
        text="laser_operation_mode",
        description="Whether the source emits continuously (CW) or in pulses.",
        meaning=DP_MSE_VOCAB["laser_operation_mode"])
    fibre_core_diameter = PermissibleValue(
        text="fibre_core_diameter",
        description="Core diameter of the transport fibre of the laser.",
        meaning=DP_MSE_VOCAB["fibre_core_diameter"])
    beam_parameter_product = PermissibleValue(
        text="beam_parameter_product",
        description="Beam quality of the laser as beam parameter product (or M²).",
        meaning=DP_MSE_VOCAB["beam_parameter_product"])
    focal_length = PermissibleValue(
        text="focal_length",
        description="Focal length of the focusing optics of the processing head.",
        meaning=DP_MSE_VOCAB["focal_length"])
    collimator_focal_length = PermissibleValue(
        text="collimator_focal_length",
        description="""Focal length of the collimating optics; with the fibre core and the focal length it sets the spot size at focus.""",
        meaning=DP_MSE_VOCAB["collimator_focal_length"])
    powder_feeder_principle = PermissibleValue(
        text="powder_feeder_principle",
        description="""Feeding principle of the powder feeder (rotating disc, scraper, vibrating, fluidised bed, impeller, screw, multi-cylinder).""",
        meaning=DP_MSE_VOCAB["powder_feeder_principle"])
    number_of_hoppers = PermissibleValue(
        text="number_of_hoppers",
        description="Number of independent powder hoppers or feeders that can be used in one build.",
        meaning=DP_MSE_VOCAB["number_of_hoppers"])
    feeder_resolution = PermissibleValue(
        text="feeder_resolution",
        description="Smallest settable step of the feeder setpoint, in device units (e.g. 0.01 r/min).",
        meaning=DP_MSE_VOCAB["feeder_resolution"])
    nozzle_type = PermissibleValue(
        text="nozzle_type",
        description="Kind of powder nozzle (lateral, continuous coaxial, discrete coaxial).",
        meaning=DP_MSE_VOCAB["nozzle_type"])
    number_of_powder_jets = PermissibleValue(
        text="number_of_powder_jets",
        description="Number of powder jets of a discrete coaxial nozzle (3, 4, 6).",
        meaning=DP_MSE_VOCAB["number_of_powder_jets"])
    nozzle_orifice_diameter = PermissibleValue(
        text="nozzle_orifice_diameter",
        description="Inner diameter of the gas nozzle or of a powder jet.",
        meaning=DP_MSE_VOCAB["nozzle_orifice_diameter"])
    jet_angle = PermissibleValue(
        text="jet_angle",
        description="Angle of the powder jets (or of a lateral nozzle) to the beam axis.",
        meaning=DP_MSE_VOCAB["jet_angle"])
    nozzle_material = PermissibleValue(
        text="nozzle_material",
        description="Material of the nozzle or its tips (copper, ceramic).",
        meaning=DP_MSE_VOCAB["nozzle_material"])
    power_source_characteristic = PermissibleValue(
        text="power_source_characteristic",
        description="""Static characteristic and control of the welding power source (constant voltage, constant current, digitally controlled).""",
        meaning=DP_MSE_VOCAB["power_source_characteristic"])
    enclosure_kind = PermissibleValue(
        text="enclosure_kind",
        description="""Kind of protective enclosure (closed chamber, glove box with gas purification, local shield, vacuum chamber).""",
        meaning=DP_MSE_VOCAB["enclosure_kind"])
    build_volume = PermissibleValue(
        text="build_volume",
        description="Usable build volume or platform size.",
        meaning=DP_MSE_VOCAB["build_volume"])
    number_of_energy_beams = PermissibleValue(
        text="number_of_energy_beams",
        description="Number of lasers or beams that can expose simultaneously.",
        meaning=DP_MSE_VOCAB["number_of_energy_beams"])
    minimum_platform_step = PermissibleValue(
        text="minimum_platform_step",
        description="Smallest step of the build platform (and positioning resolution of the beam).",
        meaning=DP_MSE_VOCAB["minimum_platform_step"])
    recoater_kind = PermissibleValue(
        text="recoater_kind",
        description="""Kind of recoater (hard blade, soft blade, brush, roller, rake) and powder supply (dosing piston, hopper).""",
        meaning=DP_MSE_VOCAB["recoater_kind"])
    gauge_factor = PermissibleValue(
        text="gauge_factor",
        description="Relative change of the electrical resistance of a strain gauge per unit strain.",
        meaning=DP_MSE_VOCAB["gauge_factor"])
    temperature_coefficient_of_resistance = PermissibleValue(
        text="temperature_coefficient_of_resistance",
        description="Relative change of electrical resistance per kelvin at a stated reference temperature.",
        meaning=DP_MSE_VOCAB["temperature_coefficient_of_resistance"])
    tool_overhang_length = PermissibleValue(
        text="tool_overhang_length",
        description="""Length by which a tool, such as a boring bar, projects from its clamping. It governs the stiffness of the set-up, and with it vibration and chatter.""",
        meaning=DP_MSE_VOCAB["tool_overhang_length"])

    _defn = EnumDefinition(
        name="EquipmentAttributeTypeEnum",
        description="""Types for the generic attributes of a Machine, Tool or IntegratedSensor and of their device configurations: technical data and set-up values of the device, not settings of the process. A generic attribute states its type as `type: {id: dp_mse_vocab:<value>}`.""",
    )

class EventTypeEnum(EnumDefinitionImpl):
    """
    Kind of event.
    """
    abort = PermissibleValue(text="abort")
    pause = PermissibleValue(text="pause")
    parameter_change = PermissibleValue(text="parameter_change")
    z_correction = PermissibleValue(text="z_correction")
    operator_decision = PermissibleValue(text="operator_decision")
    tool_change = PermissibleValue(text="tool_change")
    powder_change = PermissibleValue(text="powder_change")
    sensor_failure = PermissibleValue(text="sensor_failure")
    data_excluded = PermissibleValue(
        text="data_excluded",
        description="A segment of the recorded data is excluded from evaluation.")
    monitoring_alarm = PermissibleValue(
        text="monitoring_alarm",
        description="An alarm raised by statistical monitoring.")

    _defn = EnumDefinition(
        name="EventTypeEnum",
        description="Kind of event.",
    )

class FeederPrincipleEnum(EnumDefinitionImpl):
    """
    Feeding principle of the powder feeder.
    """
    rotating_disc = PermissibleValue(text="rotating_disc")
    scraper = PermissibleValue(text="scraper")
    vibrating = PermissibleValue(text="vibrating")
    fluidised_bed = PermissibleValue(text="fluidised_bed")
    impeller = PermissibleValue(text="impeller")
    screw = PermissibleValue(text="screw")
    multi_cylinder = PermissibleValue(text="multi_cylinder")

    _defn = EnumDefinition(
        name="FeederPrincipleEnum",
        description="Feeding principle of the powder feeder.",
    )

class FeedstockFormEnum(EnumDefinitionImpl):
    """
    Physical form of the lot.
    """
    wire = PermissibleValue(text="wire")
    powder = PermissibleValue(text="powder")
    strip = PermissibleValue(text="strip")
    sheet = PermissibleValue(text="sheet")
    plate = PermissibleValue(text="plate")
    bar = PermissibleValue(text="bar")
    insert = PermissibleValue(text="insert")

    _defn = EnumDefinition(
        name="FeedstockFormEnum",
        description="Physical form of the lot.",
    )

class FractionQualifierEnum(EnumDefinitionImpl):
    """
    Qualifier of the stated value.
    """
    exact = PermissibleValue(
        text="exact",
        description="The stated value itself.")
    maximum = PermissibleValue(
        text="maximum",
        description="Upper limit (e.g. \"max. 0.03\").")
    minimum = PermissibleValue(
        text="minimum",
        description="Lower limit.")
    balance = PermissibleValue(
        text="balance",
        description="Remainder (\"Bal.\").")
    range = PermissibleValue(
        text="range",
        description="A range; give lower_bound and upper_bound in the fraction.")

    _defn = EnumDefinition(
        name="FractionQualifierEnum",
        description="Qualifier of the stated value.",
    )

class FrameMethodEnum(EnumDefinitionImpl):
    """
    How the frame was set.
    """
    machine_axes = PermissibleValue(text="machine_axes")
    fixture = PermissibleValue(text="fixture")
    measured_base_plane = PermissibleValue(text="measured_base_plane")

    _defn = EnumDefinition(
        name="FrameMethodEnum",
        description="How the frame was set.",
    )

class IntegrationRouteEnum(EnumDefinitionImpl):
    """
    Ways a sensor gets into or onto a part during its manufacture.
    """
    cast_in = PermissibleValue(
        text="cast_in",
        description="Sensor placed in the mould and enclosed by the melt (gravity or high-pressure die casting).",
        meaning=DP_MSE_VOCAB["cast_in"])
    inserted_during_build = PermissibleValue(
        text="inserted_during_build",
        description="Build interrupted, sensor placed into a pocket or onto the last layer, then built over.",
        meaning=DP_MSE_VOCAB["inserted_during_build"])
    applied_to_surface = PermissibleValue(
        text="applied_to_surface",
        description="""Sensor bonded or deposited onto a surface of the part (e.g. a glued foil strain gauge), possibly under a protective layer; exposed to the surroundings.""",
        meaning=DP_MSE_VOCAB["applied_to_surface"])

    _defn = EnumDefinition(
        name="IntegrationRouteEnum",
        description="Ways a sensor gets into or onto a part during its manufacture.",
    )

class InvestigatedPropertyEnum(EnumDefinitionImpl):
    """
    Properties whose values a dataset contains: values for investigated_property of a ProcessMonitoring,
    Characterization or Simulation. They name the property only; the values themselves are the data. The annotation
    "group" names the topic of each value.
    """
    measured_strut_thickness = PermissibleValue(
        text="measured_strut_thickness",
        description="Measured strut or wall thickness (mean and distribution, method).",
        meaning=DP_MSE_VOCAB["measured_strut_thickness"])
    measured_pore_size = PermissibleValue(
        text="measured_pore_size",
        description="Measured pore size (mean and distribution, method).",
        meaning=DP_MSE_VOCAB["measured_pore_size"])
    cell_anisotropy_ratio = PermissibleValue(
        text="cell_anisotropy_ratio",
        description="Ratio of cell dimensions in the principal directions.",
        meaning=DP_MSE_VOCAB["cell_anisotropy_ratio"])
    first_maximum_compressive_strength = PermissibleValue(
        text="first_maximum_compressive_strength",
        description="First local maximum of the compressive stress–strain curve.",
        meaning=DP_MSE_VOCAB["first_maximum_compressive_strength"])
    plateau_stress = PermissibleValue(
        text="plateau_stress",
        description="Mean compressive stress over the plateau strain window (e.g. 20–40 %).",
        meaning=DP_MSE_VOCAB["plateau_stress"])
    densification_strain = PermissibleValue(
        text="densification_strain",
        description="Strain at the onset of densification.",
        meaning=DP_MSE_VOCAB["densification_strain"])
    energy_absorption = PermissibleValue(
        text="energy_absorption",
        description="Energy absorbed per volume up to a stated strain.",
        meaning=DP_MSE_VOCAB["energy_absorption"])
    elastic_gradient = PermissibleValue(
        text="elastic_gradient",
        description="""Slope of the stress–strain curve between two stated stress levels (e.g. σ20 and σ70), the quasi-elastic modulus of a cellular material.""",
        meaning=DP_MSE_VOCAB["elastic_gradient"])
    sound_absorption_coefficient = PermissibleValue(
        text="sound_absorption_coefficient",
        description="Sound absorption coefficient over frequency.",
        meaning=DP_MSE_VOCAB["sound_absorption_coefficient"])
    static_flow_resistivity = PermissibleValue(
        text="static_flow_resistivity",
        description="Resistance of the porous material to a steady air flow per thickness.",
        meaning=DP_MSE_VOCAB["static_flow_resistivity"])
    strut_tensile_strength = PermissibleValue(
        text="strut_tensile_strength",
        description="Tensile strength of individual struts extracted from a foam or lattice.",
        meaning=DP_MSE_VOCAB["strut_tensile_strength"])
    push_out_bond_strength = PermissibleValue(
        text="push_out_bond_strength",
        description="Bond strength from a push-out test over the whole cross-section.",
        meaning=DP_MSE_VOCAB["push_out_bond_strength"])
    interface_shear_strength = PermissibleValue(
        text="interface_shear_strength",
        description="Shear strength of the interface from a shear-compression test on segments.",
        meaning=DP_MSE_VOCAB["interface_shear_strength"])
    intermetallic_layer_thickness = PermissibleValue(
        text="intermetallic_layer_thickness",
        description="Thickness of intermetallic phases in the joining zone, with the phases identified.",
        meaning=DP_MSE_VOCAB["intermetallic_layer_thickness"])
    bearing_fatigue_life = PermissibleValue(
        text="bearing_fatigue_life",
        description="Number of cycles or hours to failure of a bearing in a component test.",
        meaning=DP_MSE_VOCAB["bearing_fatigue_life"])
    fixture_force = PermissibleValue(
        text="fixture_force",
        description="Force measured between fixture and machine table during machining.",
        meaning=DP_MSE_VOCAB["fixture_force"])
    spindle_power = PermissibleValue(
        text="spindle_power",
        description="Spindle or cutting power, measured or derived from force and cutting speed.",
        meaning=DP_MSE_VOCAB["spindle_power"])
    tool_deflection = PermissibleValue(
        text="tool_deflection",
        description="""Deflection of the tool under the process forces, measured or derived from force and tool stiffness (value role derived).""",
        meaning=DP_MSE_VOCAB["tool_deflection"])
    heat_partition = PermissibleValue(
        text="heat_partition",
        description="""Share of the dissipated power that enters the workpiece (rather than chip and tool), from the temperature rise and mass of the part.""",
        meaning=DP_MSE_VOCAB["heat_partition"])
    specific_grinding_force = PermissibleValue(
        text="specific_grinding_force",
        description="Normal and tangential grinding force per unit width of contact (N/mm).",
        meaning=DP_MSE_VOCAB["specific_grinding_force"])
    burr_formation = PermissibleValue(
        text="burr_formation",
        description="Burr type, size or class along a machined edge, with the classification method.",
        meaning=DP_MSE_VOCAB["burr_formation"])
    tool_wear = PermissibleValue(
        text="tool_wear",
        description="""Wear of the cutting tool (flank wear width, edge rounding, built-up edge; images before and after), with the cleaning before imaging.""",
        meaning=DP_MSE_VOCAB["tool_wear"])
    mass_loss = PermissibleValue(
        text="mass_loss",
        description="Net mass change of a part by weighing before and after the test.",
        meaning=DP_MSE_VOCAB["mass_loss"])
    planimetric_wear = PermissibleValue(
        text="planimetric_wear",
        description="Area between the new and the worn profile of a part.",
        meaning=DP_MSE_VOCAB["planimetric_wear"])
    wear_volume = PermissibleValue(
        text="wear_volume",
        description="Volume of removed material, from scar diameter, profiles or a CAD reconstruction.",
        meaning=DP_MSE_VOCAB["wear_volume"])
    wear_depth = PermissibleValue(
        text="wear_depth",
        description="Depth of the wear track or step.",
        meaning=DP_MSE_VOCAB["wear_depth"])
    specific_wear_coefficient = PermissibleValue(
        text="specific_wear_coefficient",
        description="Wear volume per normal load and sliding distance (Archard), in mm³/(N·m).",
        meaning=DP_MSE_VOCAB["specific_wear_coefficient"])
    friction_torque = PermissibleValue(
        text="friction_torque",
        description="Friction torque of a bearing, seal or gear stage.",
        meaning=DP_MSE_VOCAB["friction_torque"])
    lubricant_film_thickness = PermissibleValue(
        text="lubricant_film_thickness",
        description="""Thickness of the lubricant film in the contact (central or minimum), measured by interferometry or calculated.""",
        meaning=DP_MSE_VOCAB["lubricant_film_thickness"])
    film_parameter = PermissibleValue(
        text="film_parameter",
        description="Ratio of film thickness to composite roughness (λ); value role derived, with the inputs.",
        meaning=DP_MSE_VOCAB["film_parameter"])
    viscosity_ratio = PermissibleValue(
        text="viscosity_ratio",
        description="Ratio of actual to reference kinematic viscosity (κ) in rolling bearings; value role derived.",
        meaning=DP_MSE_VOCAB["viscosity_ratio"])
    bulk_temperature = PermissibleValue(
        text="bulk_temperature",
        description="Temperature of a test part below its running surface (e.g. 5 mm by Pt100).",
        meaning=DP_MSE_VOCAB["bulk_temperature"])
    leakage_mass = PermissibleValue(
        text="leakage_mass",
        description="Mass of lubricant leaked through a seal during a test, collected and weighed.",
        meaning=DP_MSE_VOCAB["leakage_mass"])
    reverse_pumping_rate = PermissibleValue(
        text="reverse_pumping_rate",
        description="""Rate at which a seal pumps lubricant back to the oil side; value role derived from the pressure gradient.""",
        meaning=DP_MSE_VOCAB["reverse_pumping_rate"])
    seal_radial_force = PermissibleValue(
        text="seal_radial_force",
        description="Radial force of a seal lip on the shaft.",
        meaning=DP_MSE_VOCAB["seal_radial_force"])
    seal_contact_width = PermissibleValue(
        text="seal_contact_width",
        description="Axial width of the contact between sealing lip and shaft.",
        meaning=DP_MSE_VOCAB["seal_contact_width"])
    sealing_edge_angle = PermissibleValue(
        text="sealing_edge_angle",
        description="Contact angle of the sealing lip on the air or oil side.",
        meaning=DP_MSE_VOCAB["sealing_edge_angle"])
    arc_current_actual = PermissibleValue(
        text="arc_current_actual",
        description="Measured arc current (signal and its summaries).",
        meaning=DP_MSE_VOCAB["arc_current_actual"])
    arc_voltage_actual = PermissibleValue(
        text="arc_voltage_actual",
        description="Measured arc voltage at stated measuring points.",
        meaning=DP_MSE_VOCAB["arc_voltage_actual"])
    process_stability_indicator = PermissibleValue(
        text="process_stability_indicator",
        description="""Indicators of arc or process stability (short circuits, extinctions, voltage peaks, droplet frequency, probability densities).""",
        meaning=DP_MSE_VOCAB["process_stability_indicator"])
    wire_feed_speed_actual = PermissibleValue(
        text="wire_feed_speed_actual",
        description="Measured wire feed speed.",
        meaning=DP_MSE_VOCAB["wire_feed_speed_actual"])
    machine_position = PermissibleValue(
        text="machine_position",
        description="Axis or robot positions (and orientation) over time.",
        meaning=DP_MSE_VOCAB["machine_position"])
    travel_speed_actual = PermissibleValue(
        text="travel_speed_actual",
        description="Measured travel or beam speed.",
        meaning=DP_MSE_VOCAB["travel_speed_actual"])
    surface_temperature = PermissibleValue(
        text="surface_temperature",
        description="""Temperature of the deposit or melt-pool surface by pyrometer, IR thermometer or contact thermometer.""",
        meaning=DP_MSE_VOCAB["surface_temperature"])
    thermocouple_temperature = PermissibleValue(
        text="thermocouple_temperature",
        description="Temperature at a thermocouple position on the substrate or inside the part.",
        meaning=DP_MSE_VOCAB["thermocouple_temperature"])
    temperature_field = PermissibleValue(
        text="temperature_field",
        description="Spatially resolved temperature from thermography.",
        meaning=DP_MSE_VOCAB["temperature_field"])
    interlayer_cooling_time = PermissibleValue(
        text="interlayer_cooling_time",
        description="Time actually waited between layers.",
        meaning=DP_MSE_VOCAB["interlayer_cooling_time"])
    layer_geometry_in_situ = PermissibleValue(
        text="layer_geometry_in_situ",
        description="Layer or bead height, width and profiles measured during the build.",
        meaning=DP_MSE_VOCAB["layer_geometry_in_situ"])
    melt_pool_geometry = PermissibleValue(
        text="melt_pool_geometry",
        description="Melt-pool width, length, diameter or area from images.",
        meaning=DP_MSE_VOCAB["melt_pool_geometry"])
    process_image = PermissibleValue(
        text="process_image",
        description="Images of melt pool, droplets, spatter or plume.",
        meaning=DP_MSE_VOCAB["process_image"])
    ctwd_actual = PermissibleValue(
        text="ctwd_actual",
        description="Measured or estimated contact-tip-to-work distance or torch height.",
        meaning=DP_MSE_VOCAB["ctwd_actual"])
    atmosphere_gas_content = PermissibleValue(
        text="atmosphere_gas_content",
        description="O₂ and H₂O content of the build atmosphere.",
        meaning=DP_MSE_VOCAB["atmosphere_gas_content"])
    shielding_gas_flow_actual = PermissibleValue(
        text="shielding_gas_flow_actual",
        description="Measured shielding gas flow.",
        meaning=DP_MSE_VOCAB["shielding_gas_flow_actual"])
    optical_emission_signal = PermissibleValue(
        text="optical_emission_signal",
        description="Optical emission spectra or line-to-continuum ratios; acoustic or vibration signals.",
        meaning=DP_MSE_VOCAB["optical_emission_signal"])
    process_duration = PermissibleValue(
        text="process_duration",
        description="Measured deposition, cooling and total build times.",
        meaning=DP_MSE_VOCAB["process_duration"])
    cooling_rate_in_situ = PermissibleValue(
        text="cooling_rate_in_situ",
        description="Cooling rate derived from a thermal signal during deposition.",
        meaning=DP_MSE_VOCAB["cooling_rate_in_situ"])
    in_situ_deformation = PermissibleValue(
        text="in_situ_deformation",
        description="""Substrate or part deformation and strain during deposition (slope fields, strain gauges, embedded sensors).""",
        meaning=DP_MSE_VOCAB["in_situ_deformation"])
    powder_bed_image = PermissibleValue(
        text="powder_bed_image",
        description="Image or 3D topography of the powder bed after recoating or after exposure, one per layer.",
        meaning=DP_MSE_VOCAB["powder_bed_image"])
    powder_bed_anomaly = PermissibleValue(
        text="powder_bed_anomaly",
        description="""Spreading or build anomaly class per layer (recoater hopping, recoater streaking, debris, super-elevation, part failure, incomplete spreading), with the smallest detectable size.""",
        meaning=DP_MSE_VOCAB["powder_bed_anomaly"])
    powder_mass_flow_actual = PermissibleValue(
        text="powder_mass_flow_actual",
        description="Measured powder mass flow (catch test or flow sensor).",
        meaning=DP_MSE_VOCAB["powder_mass_flow_actual"])
    hardness = PermissibleValue(
        text="hardness",
        description="Hardness with its scale (Vickers, Rockwell, Knoop, Brinell).",
        meaning=DP_MSE_VOCAB["hardness"])
    vickers_hardness = PermissibleValue(
        text="vickers_hardness",
        description="Vickers hardness.",
        meaning=DP_MSE_VOCAB["vickers_hardness"])
    instrumented_indentation_hardness = PermissibleValue(
        text="instrumented_indentation_hardness",
        description="Martens or indentation hardness and modulus from instrumented, nano- or cyclic indentation.",
        meaning=DP_MSE_VOCAB["instrumented_indentation_hardness"])
    tensile_strength = PermissibleValue(
        text="tensile_strength",
        description="Ultimate tensile strength.",
        meaning=DP_MSE_VOCAB["tensile_strength"])
    yield_strength = PermissibleValue(
        text="yield_strength",
        description="Yield strength (upper or lower yield strength for discontinuous yielding).",
        meaning=DP_MSE_VOCAB["yield_strength"])
    proof_strength_rp02 = PermissibleValue(
        text="proof_strength_rp02",
        description="0.2 % proof strength (plastic extension).",
        meaning=DP_MSE_VOCAB["proof_strength_rp02"])
    elongation_after_fracture = PermissibleValue(
        text="elongation_after_fracture",
        description="Percentage elongation after fracture, with the original gauge length.",
        meaning=DP_MSE_VOCAB["elongation_after_fracture"])
    reduction_of_area = PermissibleValue(
        text="reduction_of_area",
        description="Percentage reduction of area.",
        meaning=DP_MSE_VOCAB["reduction_of_area"])
    stress_strain_curve = PermissibleValue(
        text="stress_strain_curve",
        description="Engineering stress–strain curve (raw data file).",
        meaning=DP_MSE_VOCAB["stress_strain_curve"])
    strain_field = PermissibleValue(
        text="strain_field",
        description="Full-field strain from DIC or optical flow.",
        meaning=DP_MSE_VOCAB["strain_field"])
    elastic_modulus = PermissibleValue(
        text="elastic_modulus",
        description="Young's modulus, with the method of determination.",
        meaning=DP_MSE_VOCAB["elastic_modulus"])
    fracture_location = PermissibleValue(
        text="fracture_location",
        description="Fracture location (zone, material region) and fracture mode.",
        meaning=DP_MSE_VOCAB["fracture_location"])
    cycles_to_failure = PermissibleValue(
        text="cycles_to_failure",
        description="Number of cycles to failure or run-out, per specimen.",
        meaning=DP_MSE_VOCAB["cycles_to_failure"])
    strain_amplitude = PermissibleValue(
        text="strain_amplitude",
        description="Measured total or plastic strain amplitude (hysteresis).",
        meaning=DP_MSE_VOCAB["strain_amplitude"])
    crack_initiation_site = PermissibleValue(
        text="crack_initiation_site",
        description="Crack initiation site and fracture-surface features.",
        meaning=DP_MSE_VOCAB["crack_initiation_site"])
    fatigue_strength = PermissibleValue(
        text="fatigue_strength",
        description="Fatigue limit at a cycle limit, and S–N fit parameters.",
        meaning=DP_MSE_VOCAB["fatigue_strength"])
    s_n_curve = PermissibleValue(
        text="s_n_curve",
        description="S–N curve of a test series.",
        meaning=DP_MSE_VOCAB["s_n_curve"])
    crack_growth_rate = PermissibleValue(
        text="crack_growth_rate",
        description="Fatigue crack growth rate da/dN versus ΔK; Paris constants and threshold.",
        meaning=DP_MSE_VOCAB["crack_growth_rate"])
    impact_energy = PermissibleValue(
        text="impact_energy",
        description="Absorbed energy of a Charpy impact test.",
        meaning=DP_MSE_VOCAB["impact_energy"])
    compressive_strength = PermissibleValue(
        text="compressive_strength",
        description="Ultimate compressive strength and compressive strain.",
        meaning=DP_MSE_VOCAB["compressive_strength"])
    fracture_toughness = PermissibleValue(
        text="fracture_toughness",
        description="Fracture toughness (also from miniature specimens).",
        meaning=DP_MSE_VOCAB["fracture_toughness"])
    flexural_strength = PermissibleValue(
        text="flexural_strength",
        description="Flexural (bending) strength, e.g. of ceramics.",
        meaning=DP_MSE_VOCAB["flexural_strength"])
    stress_relaxation = PermissibleValue(
        text="stress_relaxation",
        description="Stress decay at constant strain.",
        meaning=DP_MSE_VOCAB["stress_relaxation"])
    hot_cracking_susceptibility = PermissibleValue(
        text="hot_cracking_susceptibility",
        description="Critical strain or strain rate for hot cracking (CTW test).",
        meaning=DP_MSE_VOCAB["hot_cracking_susceptibility"])
    creep_rupture_time = PermissibleValue(
        text="creep_rupture_time",
        description="Time to rupture in a creep test.",
        meaning=DP_MSE_VOCAB["creep_rupture_time"])
    minimum_creep_rate = PermissibleValue(
        text="minimum_creep_rate",
        description="Minimum (secondary) creep strain rate.",
        meaning=DP_MSE_VOCAB["minimum_creep_rate"])
    cutting_force = PermissibleValue(
        text="cutting_force",
        description="""Cutting force components in a machining test, by feed direction relative to the build-up direction.""",
        meaning=DP_MSE_VOCAB["cutting_force"])
    leak_tightness = PermissibleValue(
        text="leak_tightness",
        description="Result of a component leak test (tight / leak rate).",
        meaning=DP_MSE_VOCAB["leak_tightness"])
    heat_transfer_coefficient = PermissibleValue(
        text="heat_transfer_coefficient",
        description="Heat transfer coefficient measured on a component (e.g. a heat exchanger).",
        meaning=DP_MSE_VOCAB["heat_transfer_coefficient"])
    pressure_drop = PermissibleValue(
        text="pressure_drop",
        description="Pressure drop of a flow through a component.",
        meaning=DP_MSE_VOCAB["pressure_drop"])
    specific_mechanical_energy = PermissibleValue(
        text="specific_mechanical_energy",
        description="Energy per extruded mass in a paste extrusion test (derived indicator of printability).",
        meaning=DP_MSE_VOCAB["specific_mechanical_energy"])
    wear_rate = PermissibleValue(
        text="wear_rate",
        description="Wear rate or wear volume.",
        meaning=DP_MSE_VOCAB["wear_rate"])
    friction_coefficient = PermissibleValue(
        text="friction_coefficient",
        description="Coefficient of friction.",
        meaning=DP_MSE_VOCAB["friction_coefficient"])
    track_cross_section_geometry = PermissibleValue(
        text="track_cross_section_geometry",
        description="Width, height, penetration and areas of a track or bead cross-section.",
        meaning=DP_MSE_VOCAB["track_cross_section_geometry"])
    layer_height_measured = PermissibleValue(
        text="layer_height_measured",
        description="Measured layer height (state the definition used).",
        meaning=DP_MSE_VOCAB["layer_height_measured"])
    effective_wall_width = PermissibleValue(
        text="effective_wall_width",
        description="Wall width after machining to a flat wall; waviness.",
        meaning=DP_MSE_VOCAB["effective_wall_width"])
    part_dimensions = PermissibleValue(
        text="part_dimensions",
        description="As-built dimensions of the part.",
        meaning=DP_MSE_VOCAB["part_dimensions"])
    geometric_deviation = PermissibleValue(
        text="geometric_deviation",
        description="Deviation of the part from its CAD model.",
        meaning=DP_MSE_VOCAB["geometric_deviation"])
    distortion = PermissibleValue(
        text="distortion",
        description="Distortion of substrate and part after the build.",
        meaning=DP_MSE_VOCAB["distortion"])
    surface_roughness = PermissibleValue(
        text="surface_roughness",
        description="Roughness parameters (Ra, Rz) with measuring direction and filter.",
        meaning=DP_MSE_VOCAB["surface_roughness"])
    dilution = PermissibleValue(
        text="dilution",
        description="Dilution of a track by substrate or previous material, geometric or chemical (state which).",
        meaning=DP_MSE_VOCAB["dilution"])
    bulk_composition = PermissibleValue(
        text="bulk_composition",
        description="Bulk chemical composition of deposit or feedstock.",
        meaning=DP_MSE_VOCAB["bulk_composition"])
    local_composition = PermissibleValue(
        text="local_composition",
        description="Local composition from EDS, EPMA-WDS points, lines or maps.",
        meaning=DP_MSE_VOCAB["local_composition"])
    inclusion_composition = PermissibleValue(
        text="inclusion_composition",
        description="Type and composition of inclusions.",
        meaning=DP_MSE_VOCAB["inclusion_composition"])
    interstitial_content = PermissibleValue(
        text="interstitial_content",
        description="O, N and H content.",
        meaning=DP_MSE_VOCAB["interstitial_content"])
    internal_defects = PermissibleValue(
        text="internal_defects",
        description="Defects found by volumetric inspection (presence, count, size, location).",
        meaning=DP_MSE_VOCAB["internal_defects"])
    porosity = PermissibleValue(
        text="porosity",
        description="Porosity as area or volume fraction, with detection limit.",
        meaning=DP_MSE_VOCAB["porosity"])
    pore_statistics = PermissibleValue(
        text="pore_statistics",
        description="""Pore count, size distribution, equivalent diameter, sphericity, number density; lack-of-fusion length.""",
        meaning=DP_MSE_VOCAB["pore_statistics"])
    deposition_quality_class = PermissibleValue(
        text="deposition_quality_class",
        description="Visual acceptance class and process stability outcome (collapse, humping, unmelted particles).",
        meaning=DP_MSE_VOCAB["deposition_quality_class"])
    cracking = PermissibleValue(
        text="cracking",
        description="Cracks, delamination and lack of fusion — presence, location, density, mechanism.",
        meaning=DP_MSE_VOCAB["cracking"])
    relative_density = PermissibleValue(
        text="relative_density",
        description="Measured density relative to the fully dense material.",
        meaning=DP_MSE_VOCAB["relative_density"])
    phase_constitution = PermissibleValue(
        text="phase_constitution",
        description="Phases identified (XRD, EBSD), lattice parameters.",
        meaning=DP_MSE_VOCAB["phase_constitution"])
    phase_fraction = PermissibleValue(
        text="phase_fraction",
        description="Fraction of a phase (retained austenite, δ-ferrite, σ, martensite), with method.",
        meaning=DP_MSE_VOCAB["phase_fraction"])
    grain_size = PermissibleValue(
        text="grain_size",
        description="Grain or feature size with definition (EBSD statistics, ASTM number, line intersection).",
        meaning=DP_MSE_VOCAB["grain_size"])
    crystallographic_texture = PermissibleValue(
        text="crystallographic_texture",
        description="Crystal orientation distribution (IPF maps, pole figures, ODF).",
        meaning=DP_MSE_VOCAB["crystallographic_texture"])
    dendrite_arm_spacing = PermissibleValue(
        text="dendrite_arm_spacing",
        description="Primary or secondary dendrite arm spacing; solidification morphology.",
        meaning=DP_MSE_VOCAB["dendrite_arm_spacing"])
    solidification_time = PermissibleValue(
        text="solidification_time",
        description="""Local solidification time derived from dendrite arm spacing with a material constant (value role derived).""",
        meaning=DP_MSE_VOCAB["solidification_time"])
    micrograph = PermissibleValue(
        text="micrograph",
        description="Optical or electron micrograph with magnification and location.",
        meaning=DP_MSE_VOCAB["micrograph"])
    local_misorientation = PermissibleValue(
        text="local_misorientation",
        description="Kernel average misorientation and Schmid factor maps.",
        meaning=DP_MSE_VOCAB["local_misorientation"])
    heat_affected_band_width = PermissibleValue(
        text="heat_affected_band_width",
        description="Width of heat-affected or interlayer bands.",
        meaning=DP_MSE_VOCAB["heat_affected_band_width"])
    precipitation_state = PermissibleValue(
        text="precipitation_state",
        description="Type, size and distribution of precipitates and nanoscale segregation (SEM, STEM, APT, SANS).",
        meaning=DP_MSE_VOCAB["precipitation_state"])
    residual_stress = PermissibleValue(
        text="residual_stress",
        description="""Residual stress with method, location, direction and depth; each value carries a ResidualStressResult (kind, component, information depth).""",
        meaning=DP_MSE_VOCAB["residual_stress"])
    corrosion_behaviour = PermissibleValue(
        text="corrosion_behaviour",
        description="""Open-circuit potential, polarisation curves, pitting and passivation potentials, impedance fit parameters, corrosion rate.""",
        meaning=DP_MSE_VOCAB["corrosion_behaviour"])
    oxide_layer_thickness = PermissibleValue(
        text="oxide_layer_thickness",
        description="Thickness of the surface oxide layer.",
        meaning=DP_MSE_VOCAB["oxide_layer_thickness"])
    magnetic_susceptibility = PermissibleValue(
        text="magnetic_susceptibility",
        description="Initial magnetic susceptibility.",
        meaning=DP_MSE_VOCAB["magnetic_susceptibility"])
    coercivity_and_remanence = PermissibleValue(
        text="coercivity_and_remanence",
        description="Coercive force, remanent coercive force and saturation remanence.",
        meaning=DP_MSE_VOCAB["coercivity_and_remanence"])
    thermal_conductivity = PermissibleValue(
        text="thermal_conductivity",
        description="Thermal conductivity.",
        meaning=DP_MSE_VOCAB["thermal_conductivity"])
    phase_transition_temperature = PermissibleValue(
        text="phase_transition_temperature",
        description="Phase transition temperatures from thermal analysis (DSC).",
        meaning=DP_MSE_VOCAB["phase_transition_temperature"])
    temperature_annotated_geometry = PermissibleValue(
        text="temperature_annotated_geometry",
        description="""Point cloud or mesh of a hot workpiece with a temperature for each point (thermal image mapped onto the 3D data).""",
        meaning=DP_MSE_VOCAB["temperature_annotated_geometry"])
    fitted_form_elements = PermissibleValue(
        text="fitted_form_elements",
        description="""Form elements fitted to measured geometry (cylinder diameters and axes, sphere radius), with the residuals of the fit.""",
        meaning=DP_MSE_VOCAB["fitted_form_elements"])
    surface_material_zones = PermissibleValue(
        text="surface_material_zones",
        description="""Map of the material per point on a measured surface of a multi-material part, and the line of the joining zone, with the detection method.""",
        meaning=DP_MSE_VOCAB["surface_material_zones"])
    diffraction_line_broadening = PermissibleValue(
        text="diffraction_line_broadening",
        description="""Width of a diffraction line (FWHM or integral breadth) as a measure of micro residual stresses and cold work, with the fit function and instrument broadening.""",
        meaning=DP_MSE_VOCAB["diffraction_line_broadening"])
    residual_stress_relaxation = PermissibleValue(
        text="residual_stress_relaxation",
        description="Change of residual stress after cyclic or thermal loading, measured on the same specimen.",
        meaning=DP_MSE_VOCAB["residual_stress_relaxation"])

    _defn = EnumDefinition(
        name="InvestigatedPropertyEnum",
        description="""Properties whose values a dataset contains: values for investigated_property of a ProcessMonitoring, Characterization or Simulation. They name the property only; the values themselves are the data. The annotation \"group\" names the topic of each value.""",
    )

class JoiningMethodEnum(EnumDefinitionImpl):
    """
    How the zone was formed.
    """
    friction_welding = PermissibleValue(text="friction_welding")
    pta_deposition_welding = PermissibleValue(
        text="pta_deposition_welding",
        description="Plasma-transferred-arc deposition welding.")
    laser_hot_wire_cladding = PermissibleValue(text="laser_hot_wire_cladding")
    co_extrusion = PermissibleValue(text="co_extrusion")
    casting = PermissibleValue(text="casting")
    joining_during_forging = PermissibleValue(text="joining_during_forging")

    _defn = EnumDefinition(
        name="JoiningMethodEnum",
        description="How the zone was formed.",
    )

class LaserOperationModeEnum(EnumDefinitionImpl):
    """
    Whether the source emits continuously or in pulses.
    """
    continuous_wave = PermissibleValue(text="continuous_wave")
    pulsed = PermissibleValue(text="pulsed")

    _defn = EnumDefinition(
        name="LaserOperationModeEnum",
        description="Whether the source emits continuously or in pulses.",
    )

class LaserSourceTypeEnum(EnumDefinitionImpl):
    """
    Kind of laser source.
    """
    fibre = PermissibleValue(text="fibre")
    disc = PermissibleValue(text="disc")
    diode = PermissibleValue(text="diode")
    lamp_pumped_nd_yag = PermissibleValue(text="lamp_pumped_nd_yag")
    diode_pumped_nd_yag = PermissibleValue(text="diode_pumped_nd_yag")
    co2 = PermissibleValue(
        text="co2",
        description="CO2 laser.")

    _defn = EnumDefinition(
        name="LaserSourceTypeEnum",
        description="Kind of laser source.",
    )

class MaterialAttributeTypeEnum(EnumDefinitionImpl):
    """
    Types for the generic attributes of a Material lot or a Specimen (powder properties, substrate data, specimen
    features).
    """
    particle_size_d10 = PermissibleValue(
        text="particle_size_d10",
        description="Tenth percentile of the particle size distribution.",
        meaning=DP_MSE_VOCAB["particle_size_d10"])
    particle_size_d90 = PermissibleValue(
        text="particle_size_d90",
        description="Ninetieth percentile of the particle size distribution.",
        meaning=DP_MSE_VOCAB["particle_size_d90"])
    particle_internal_porosity = PermissibleValue(
        text="particle_internal_porosity",
        description="Porosity inside powder particles.",
        meaning=DP_MSE_VOCAB["particle_internal_porosity"])
    flowability = PermissibleValue(
        text="flowability",
        description="Flowability of a powder (e.g. Hall flow time), with the method.",
        meaning=DP_MSE_VOCAB["flowability"])
    apparent_density = PermissibleValue(
        text="apparent_density",
        description="Apparent (bulk) density of a loose powder.",
        meaning=DP_MSE_VOCAB["apparent_density"])
    substrate_thickness = PermissibleValue(
        text="substrate_thickness",
        description="Thickness of a substrate plate lot.",
        meaning=DP_MSE_VOCAB["substrate_thickness"])
    number_of_material_interfaces = PermissibleValue(
        text="number_of_material_interfaces",
        description="Number of material interfaces within the gauge section of a multi-material specimen.",
        meaning=DP_MSE_VOCAB["number_of_material_interfaces"])

    _defn = EnumDefinition(
        name="MaterialAttributeTypeEnum",
        description="""Types for the generic attributes of a Material lot or a Specimen (powder properties, substrate data, specimen features).""",
    )

class MaterialOriginEnum(EnumDefinitionImpl):
    """
    How the material of the workpiece was made; marks reference material tested alongside AM parts.
    """
    additive = PermissibleValue(text="additive")
    wrought = PermissibleValue(text="wrought")
    cast = PermissibleValue(text="cast")
    other = PermissibleValue(text="other")

    _defn = EnumDefinition(
        name="MaterialOriginEnum",
        description="How the material of the workpiece was made; marks reference material tested alongside AM parts.",
    )

class MicrostructuralZoneEnum(EnumDefinitionImpl):
    """
    Microstructural zone of a measurement point.
    """
    layer_centre = PermissibleValue(text="layer_centre")
    heat_affected_band = PermissibleValue(text="heat_affected_band")
    interface = PermissibleValue(text="interface")
    overlap_zone = PermissibleValue(text="overlap_zone")

    _defn = EnumDefinition(
        name="MicrostructuralZoneEnum",
        description="Microstructural zone of a measurement point.",
    )

class MotionSystemEnum(EnumDefinitionImpl):
    """
    Kind of motion system and whether the head or the table moves.
    """
    articulated_robot = PermissibleValue(text="articulated_robot")
    gantry = PermissibleValue(text="gantry")
    cnc_table = PermissibleValue(text="cnc_table")
    hybrid_machine = PermissibleValue(
        text="hybrid_machine",
        description="Machine tool combining deposition and machining.")

    _defn = EnumDefinition(
        name="MotionSystemEnum",
        description="Kind of motion system and whether the head or the table moves.",
    )

class NozzleTypeEnum(EnumDefinitionImpl):
    """
    Kind of powder nozzle.
    """
    lateral = PermissibleValue(text="lateral")
    continuous_coaxial = PermissibleValue(text="continuous_coaxial")
    discrete_coaxial = PermissibleValue(text="discrete_coaxial")

    _defn = EnumDefinition(
        name="NozzleTypeEnum",
        description="Kind of powder nozzle.",
    )

class ParameterSourceEnum(EnumDefinitionImpl):
    """
    Where the settings of this procedure came from.
    """
    previous_study = PermissibleValue(text="previous_study")
    screening = PermissibleValue(text="screening")
    design_of_experiments = PermissibleValue(text="design_of_experiments")
    model = PermissibleValue(
        text="model",
        description="Settings computed by a model.")
    vendor = PermissibleValue(
        text="vendor",
        description="Settings recommended by the machine or feedstock vendor.")
    proprietary_data = PermissibleValue(text="proprietary_data")
    trial_and_error = PermissibleValue(text="trial_and_error")

    _defn = EnumDefinition(
        name="ParameterSourceEnum",
        description="Where the settings of this procedure came from.",
    )

class ParticleMorphologyEnum(EnumDefinitionImpl):
    """
    Particle shape class of a powder.
    """
    spherical = PermissibleValue(text="spherical")
    spherical_with_satellites = PermissibleValue(text="spherical_with_satellites")
    irregular = PermissibleValue(text="irregular")
    angular = PermissibleValue(text="angular")

    _defn = EnumDefinition(
        name="ParticleMorphologyEnum",
        description="Particle shape class of a powder.",
    )

class ParticleSizeMethodEnum(EnumDefinitionImpl):
    """
    Method of the size data.
    """
    sieve_specification = PermissibleValue(
        text="sieve_specification",
        description="Size range as specified by sieving (nominal).")
    sieve_analysis = PermissibleValue(text="sieve_analysis")
    laser_diffraction = PermissibleValue(text="laser_diffraction")
    image_analysis = PermissibleValue(text="image_analysis")

    _defn = EnumDefinition(
        name="ParticleSizeMethodEnum",
        description="Method of the size data.",
    )

class PowerSourceCharacteristicEnum(EnumDefinitionImpl):
    """
    Static characteristic and control of the welding power source.
    """
    constant_voltage = PermissibleValue(text="constant_voltage")
    constant_current = PermissibleValue(text="constant_current")
    digitally_controlled = PermissibleValue(text="digitally_controlled")

    _defn = EnumDefinition(
        name="PowerSourceCharacteristicEnum",
        description="Static characteristic and control of the welding power source.",
    )

class ProductionRouteEnum(EnumDefinitionImpl):
    """
    How the feedstock was produced.
    """
    gas_atomisation = PermissibleValue(
        text="gas_atomisation",
        description="Gas atomisation (argon or nitrogen).")
    water_atomisation = PermissibleValue(text="water_atomisation")
    plasma_rotating_electrode = PermissibleValue(text="plasma_rotating_electrode")
    drawing = PermissibleValue(text="drawing")
    rolling = PermissibleValue(text="rolling")

    _defn = EnumDefinition(
        name="ProductionRouteEnum",
        description="How the feedstock was produced.",
    )

class RecoaterKindEnum(EnumDefinitionImpl):
    """
    Kind of recoater and powder supply.
    """
    hard_blade = PermissibleValue(text="hard_blade")
    soft_blade = PermissibleValue(text="soft_blade")
    brush = PermissibleValue(text="brush")
    roller = PermissibleValue(text="roller")
    rake = PermissibleValue(text="rake")

    _defn = EnumDefinition(
        name="RecoaterKindEnum",
        description="Kind of recoater and powder supply.",
    )

class SectionPlaneEnum(EnumDefinitionImpl):
    """
    Plane of a section or specimen face in the workpiece frame.
    """
    xy = PermissibleValue(text="xy")
    yz = PermissibleValue(text="yz")
    xz = PermissibleValue(text="xz")
    bd_td = PermissibleValue(
        text="bd_td",
        description="Plane spanned by build direction and travel direction.")
    bd_sd = PermissibleValue(
        text="bd_sd",
        description="Plane spanned by build direction and step-over direction.")
    td_sd = PermissibleValue(
        text="td_sd",
        description="Plane spanned by travel direction and step-over direction.")
    other = PermissibleValue(text="other")

    _defn = EnumDefinition(
        name="SectionPlaneEnum",
        description="Plane of a section or specimen face in the workpiece frame.",
    )

class SpecimenOrientationEnum(EnumDefinitionImpl):
    """
    Specimen axis relative to the workpiece frame.
    """
    along_build_direction = PermissibleValue(
        text="along_build_direction",
        description="Often called \"vertical\".")
    along_travel_direction = PermissibleValue(
        text="along_travel_direction",
        description="Often called \"horizontal\" or \"longitudinal\".")
    transverse = PermissibleValue(
        text="transverse",
        description="Perpendicular to both.")
    other = PermissibleValue(
        text="other",
        description="Use orientation_angle.")

    _defn = EnumDefinition(
        name="SpecimenOrientationEnum",
        description="Specimen axis relative to the workpiece frame.",
    )

class SpecimenSizeClassEnum(EnumDefinitionImpl):
    """
    Size class of the specimen.
    """
    standard = PermissibleValue(text="standard")
    sub_size = PermissibleValue(text="sub_size")
    miniature = PermissibleValue(text="miniature")
    micro = PermissibleValue(text="micro")

    _defn = EnumDefinition(
        name="SpecimenSizeClassEnum",
        description="Size class of the specimen.",
    )

class StatisticEnum(EnumDefinitionImpl):
    """
    Which statistic the value is.
    """
    mean = PermissibleValue(text="mean")
    rms = PermissibleValue(
        text="rms",
        description="Root mean square.")
    median = PermissibleValue(text="median")
    minimum = PermissibleValue(text="minimum")
    maximum = PermissibleValue(text="maximum")
    single_value = PermissibleValue(
        text="single_value",
        description="A single measured or stated value.")

    _defn = EnumDefinition(
        name="StatisticEnum",
        description="Which statistic the value is.",
    )

class SurfaceConditionEnum(EnumDefinitionImpl):
    """
    Surface condition at test.
    """
    as_built = PermissibleValue(text="as_built")
    machined = PermissibleValue(text="machined")
    ground = PermissibleValue(text="ground")
    polished = PermissibleValue(text="polished")

    _defn = EnumDefinition(
        name="SurfaceConditionEnum",
        description="Surface condition at test.",
    )

class TemplateStatusEnum(EnumDefinitionImpl):
    """
    Life-cycle status of a template.
    """
    draft = PermissibleValue(text="draft")
    active = PermissibleValue(text="active")
    retired = PermissibleValue(text="retired")

    _defn = EnumDefinition(
        name="TemplateStatusEnum",
        description="Life-cycle status of a template.",
    )

class TessellationEnum(EnumDefinitionImpl):
    """
    How cells fill the part.
    """
    periodic = PermissibleValue(text="periodic")
    conformal = PermissibleValue(
        text="conformal",
        description="Conformal to the outer geometry.")
    stochastic = PermissibleValue(
        text="stochastic",
        description="Stochastic, such as Voronoi.")

    _defn = EnumDefinition(
        name="TessellationEnum",
        description="How cells fill the part.",
    )

class UnitCellTypeEnum(EnumDefinitionImpl):
    """
    Type of unit cell, with sheet or skeletal variant for TPMS.
    """
    bcc = PermissibleValue(
        text="bcc",
        description="Body-centred cubic strut cell.")
    fcc = PermissibleValue(
        text="fcc",
        description="Face-centred cubic strut cell.")
    dodecahedron = PermissibleValue(text="dodecahedron")
    diamond = PermissibleValue(text="diamond")
    gyroid = PermissibleValue(
        text="gyroid",
        description="Gyroid TPMS (state sheet or skeletal variant in the description).")
    schwarz_primitive = PermissibleValue(
        text="schwarz_primitive",
        description="Schwarz primitive TPMS (state sheet or skeletal variant in the description).")
    honeycomb_like = PermissibleValue(text="honeycomb_like")
    other = PermissibleValue(text="other")

    _defn = EnumDefinition(
        name="UnitCellTypeEnum",
        description="Type of unit cell, with sheet or skeletal variant for TPMS.",
    )

class ValueRoleEnum(EnumDefinitionImpl):
    """
    Whether the value was specified, is nominal, was measured, or was derived.
    """
    specified = PermissibleValue(
        text="specified",
        description="Setpoint or prescribed value.")
    nominal = PermissibleValue(
        text="nominal",
        description="Datasheet, certificate or design value.")
    measured = PermissibleValue(
        text="measured",
        description="Measured value copied into the metadata (e.g. mean current from the machine log).")
    derived = PermissibleValue(
        text="derived",
        description="Calculated from other values; state how in derivation.")

    _defn = EnumDefinition(
        name="ValueRoleEnum",
        description="Whether the value was specified, is nominal, was measured, or was derived.",
    )

class ZoneClassEnum(EnumDefinitionImpl):
    """
    Position relative to transient zones.
    """
    start_transient = PermissibleValue(text="start_transient")
    steady_state = PermissibleValue(text="steady_state")
    end_transient = PermissibleValue(text="end_transient")
    first_layers = PermissibleValue(text="first_layers")

    _defn = EnumDefinition(
        name="ZoneClassEnum",
        description="Position relative to transient zones.",
    )

class BeamProfileEnum(EnumDefinitionImpl):
    """
    Intensity distribution of the beam in the working plane.
    """
    gaussian = PermissibleValue(text="gaussian")
    top_hat = PermissibleValue(
        text="top_hat",
        description="Flat-top intensity distribution.")
    tem00 = PermissibleValue(
        text="tem00",
        description="Fundamental transverse mode.")
    ring = PermissibleValue(
        text="ring",
        description="Ring (donut) intensity distribution.")

    _defn = EnumDefinition(
        name="BeamProfileEnum",
        description="Intensity distribution of the beam in the working plane.",
    )

class BuildEnvironmentEnum(EnumDefinitionImpl):
    """
    Kind of build atmosphere used in the run.
    """
    vacuum = PermissibleValue(text="vacuum")
    inert_chamber = PermissibleValue(
        text="inert_chamber",
        description="Closed chamber flooded with inert gas.")
    glove_box = PermissibleValue(
        text="glove_box",
        description="Glove box with gas purification.")
    local_shielding_only = PermissibleValue(
        text="local_shielding_only",
        description="Shielding by torch or nozzle gas only.")
    ambient = PermissibleValue(
        text="ambient",
        description="No shielding.")

    _defn = EnumDefinition(
        name="BuildEnvironmentEnum",
        description="Kind of build atmosphere used in the run.",
    )

class BuildJobLayoutEnum(EnumDefinitionImpl):
    """
    How several parts share the build.
    """
    single_part = PermissibleValue(text="single_part")
    in_series = PermissibleValue(
        text="in_series",
        description="Several parts built one after another.")
    in_parallel_interleaved = PermissibleValue(
        text="in_parallel_interleaved",
        description="Several parts built in parallel with interleaved layers.")

    _defn = EnumDefinition(
        name="BuildJobLayoutEnum",
        description="How several parts share the build.",
    )

class ControlModeEnum(EnumDefinitionImpl):
    """
    Whether the deposition runs open loop or closed loop.
    """
    open_loop = PermissibleValue(
        text="open_loop",
        description="Settings are fixed in advance.")
    closed_loop = PermissibleValue(
        text="closed_loop",
        description="A controller adjusts a setting from a measured process output.")

    _defn = EnumDefinition(
        name="ControlModeEnum",
        description="Whether the deposition runs open loop or closed loop.",
    )

class ControllerStructureEnum(EnumDefinitionImpl):
    """
    Structures of controllers in closed-loop deposition.
    """
    pid_controller = PermissibleValue(
        text="pid_controller",
        description="""Proportional, integral and derivative action on the control error, or a subset of them (P, PI).""",
        meaning=DP_MSE_VOCAB["pid_controller"])
    state_feedback_controller = PermissibleValue(
        text="state_feedback_controller",
        description="""Feedback of the (estimated) state, with a prefilter or an integral extension for reference tracking.""",
        meaning=DP_MSE_VOCAB["state_feedback_controller"])
    model_predictive_controller = PermissibleValue(
        text="model_predictive_controller",
        description="""Optimises the future inputs over a horizon with a process model, often with a disturbance model for offset-free tracking (MPC, GPC).""",
        meaning=DP_MSE_VOCAB["model_predictive_controller"])
    backstepping_controller = PermissibleValue(
        text="backstepping_controller",
        description="Nonlinear controller built step by step from Lyapunov functions of subsystems.",
        meaning=DP_MSE_VOCAB["backstepping_controller"])

    _defn = EnumDefinition(
        name="ControllerStructureEnum",
        description="Structures of controllers in closed-loop deposition.",
    )

class DepositionAttributeTypeEnum(EnumDefinitionImpl):
    """
    Types for the generic attributes of deposition plans and runs: arc details, derived energy inputs,
    construction-scale spraying and extrusion, consumption figures.
    """
    upslope_time = PermissibleValue(
        text="upslope_time",
        description="Time over which the current rises to its process value after ignition.",
        meaning=DP_MSE_VOCAB["upslope_time"])
    downslope_time = PermissibleValue(
        text="downslope_time",
        description="Time over which the current falls at the end of a bead (crater fill).",
        meaning=DP_MSE_VOCAB["downslope_time"])
    arc_start_settings = PermissibleValue(
        text="arc_start_settings",
        description="""Ignition and end-of-bead settings (ignition length or energy, crater-fill length, end current).""",
        meaning=DP_MSE_VOCAB["arc_start_settings"])
    electrode_diameter = PermissibleValue(
        text="electrode_diameter",
        description="Diameter of the tungsten electrode.",
        meaning=DP_MSE_VOCAB["electrode_diameter"])
    gas_cup_size = PermissibleValue(
        text="gas_cup_size",
        description="Inner diameter of the gas cup of a GTAW torch.",
        meaning=DP_MSE_VOCAB["gas_cup_size"])
    line_energy = PermissibleValue(
        text="line_energy",
        description="Energy input per unit path length — P/v, or η·U·I/v for arcs with the assumed efficiency η.",
        meaning=DP_MSE_VOCAB["line_energy"])
    area_energy_density = PermissibleValue(
        text="area_energy_density",
        description="""Energy input per unit area — P/(v·d) with d the beam diameter or a measured track width (state which).""",
        meaning=DP_MSE_VOCAB["area_energy_density"])
    volume_energy_density = PermissibleValue(
        text="volume_energy_density",
        description="Energy input per unit volume — P/(v·h·t) with hatch distance h and layer thickness t.",
        meaning=DP_MSE_VOCAB["volume_energy_density"])
    powder_specific_energy = PermissibleValue(
        text="powder_specific_energy",
        description="""Combined parameter S = P/(v·g) with powder feed rate g, used to compare laser DED parameter sets.""",
        meaning=DP_MSE_VOCAB["powder_specific_energy"])
    filament_diameter = PermissibleValue(
        text="filament_diameter",
        description="Nominal diameter of the filament (feedstock lot attribute).",
        meaning=DP_MSE_VOCAB["filament_diameter"])
    concrete_volume_flow = PermissibleValue(
        text="concrete_volume_flow",
        description="Volume flow of concrete to the nozzle.",
        meaning=DP_MSE_VOCAB["concrete_volume_flow"])
    air_volume_flow = PermissibleValue(
        text="air_volume_flow",
        description="Volume flow of the spraying air.",
        meaning=DP_MSE_VOCAB["air_volume_flow"])
    accelerator_dosage = PermissibleValue(
        text="accelerator_dosage",
        description="Dosage of set accelerator added at the nozzle.",
        meaning=DP_MSE_VOCAB["accelerator_dosage"])
    layer_inclination_angle = PermissibleValue(
        text="layer_inclination_angle",
        description="Inclination of the layer plane against the horizontal.",
        meaning=DP_MSE_VOCAB["layer_inclination_angle"])
    mix_design = PermissibleValue(
        text="mix_design",
        description="Recipe of the printed material (constituents and their proportions, e.g. kg/m³ of concrete).",
        meaning=DP_MSE_VOCAB["mix_design"])
    deposition_rate = PermissibleValue(
        text="deposition_rate",
        description="Deposited mass per time of the run.",
        meaning=DP_MSE_VOCAB["deposition_rate"])
    energy_consumption = PermissibleValue(
        text="energy_consumption",
        description="Electrical energy consumed by the step (input for cumulative energy demand).",
        meaning=DP_MSE_VOCAB["energy_consumption"])
    gas_consumption = PermissibleValue(
        text="gas_consumption",
        description="Volume of process gas consumed by the step.",
        meaning=DP_MSE_VOCAB["gas_consumption"])

    _defn = EnumDefinition(
        name="DepositionAttributeTypeEnum",
        description="""Types for the generic attributes of deposition plans and runs: arc details, derived energy inputs, construction-scale spraying and extrusion, consumption figures.""",
    )

class DepositionOrientationEnum(EnumDefinitionImpl):
    """
    Orientation of the deposition relative to gravity.
    """
    pa_flat = PermissibleValue(
        text="pa_flat",
        description="Welding position PA (flat) per ISO 6947.")
    pb_horizontal_vertical = PermissibleValue(
        text="pb_horizontal_vertical",
        description="Welding position PB per ISO 6947.")
    pc_horizontal = PermissibleValue(
        text="pc_horizontal",
        description="Welding position PC per ISO 6947.")
    pd_horizontal_overhead = PermissibleValue(
        text="pd_horizontal_overhead",
        description="Welding position PD per ISO 6947.")
    pe_overhead = PermissibleValue(
        text="pe_overhead",
        description="Welding position PE per ISO 6947.")
    pf_vertical_up = PermissibleValue(
        text="pf_vertical_up",
        description="Welding position PF per ISO 6947 [claude].")
    pg_vertical_down = PermissibleValue(
        text="pg_vertical_down",
        description="Welding position PG per ISO 6947 [claude].")
    reoriented_by_positioner = PermissibleValue(
        text="reoriented_by_positioner",
        description="The part is reoriented by a positioner during the build.")

    _defn = EnumDefinition(
        name="DepositionOrientationEnum",
        description="Orientation of the deposition relative to gravity.",
    )

class DepositionStrategyEnum(EnumDefinitionImpl):
    """
    Deposition pattern or scan strategy.
    """
    unidirectional = PermissibleValue(
        text="unidirectional",
        description="All tracks in the same direction.")
    bidirectional = PermissibleValue(
        text="bidirectional",
        description="""Alternating direction from track to track or layer to layer (also called meander or zigzag hatching).""")
    zigzag_with_return = PermissibleValue(
        text="zigzag_with_return",
        description="Deposition in one direction, return without deposition.")
    closed_loop = PermissibleValue(
        text="closed_loop",
        description="Closed path with the same start and end point.")
    continuous_spiral = PermissibleValue(
        text="continuous_spiral",
        description="One continuous spiral path without layer changes.")
    oscillation = PermissibleValue(
        text="oscillation",
        description="Weaving motion across the travel direction.")
    parallel_overlapping_beads = PermissibleValue(
        text="parallel_overlapping_beads",
        description="Several overlapping beads per layer.")
    contour_plus_infill = PermissibleValue(
        text="contour_plus_infill",
        description="Contour tracks followed by infill tracks.")
    cross_hatch = PermissibleValue(
        text="cross_hatch",
        description="Hatch direction rotated between layers.")

    _defn = EnumDefinition(
        name="DepositionStrategyEnum",
        description="Deposition pattern or scan strategy.",
    )

class DwellLogicEnum(EnumDefinitionImpl):
    """
    How the wait between layers is decided.
    """
    fixed_time = PermissibleValue(
        text="fixed_time",
        description="Wait a fixed time between layers.")
    temperature_triggered = PermissibleValue(
        text="temperature_triggered",
        description="Wait until the interpass temperature is reached.")
    scheduled_per_layer = PermissibleValue(
        text="scheduled_per_layer",
        description="A per-layer schedule, e.g. computed by a model; held in the toolpath program.")
    continuous = PermissibleValue(
        text="continuous",
        description="No dwell (continuous path).")
    build_job_consequence = PermissibleValue(
        text="build_job_consequence",
        description="The wait follows from the build job (e.g. other parts are built in between).")

    _defn = EnumDefinition(
        name="DwellLogicEnum",
        description="How the wait between layers is decided.",
    )

class FeedRoleEnum(EnumDefinitionImpl):
    """
    Role of the stream.
    """
    single = PermissibleValue(
        text="single",
        description="The only stream.")
    lead_wire = PermissibleValue(
        text="lead_wire",
        description="Leading wire of a tandem set-up.")
    trail_wire = PermissibleValue(
        text="trail_wire",
        description="Trailing wire of a tandem set-up.")
    primary_powder = PermissibleValue(text="primary_powder")
    secondary_powder = PermissibleValue(text="secondary_powder")

    _defn = EnumDefinition(
        name="FeedRoleEnum",
        description="Role of the stream.",
    )

class GradationLawEnum(EnumDefinitionImpl):
    """
    Mathematical law of a continuous gradient, with its parameters in gradation_exponent.
    """
    linear = PermissibleValue(text="linear")
    power_law = PermissibleValue(text="power_law")
    exponential = PermissibleValue(text="exponential")
    sigmoid = PermissibleValue(text="sigmoid")

    _defn = EnumDefinition(
        name="GradationLawEnum",
        description="Mathematical law of a continuous gradient, with its parameters in gradation_exponent.",
    )

class GradientDirectionEnum(EnumDefinitionImpl):
    """
    Direction in which the composition changes.
    """
    along_build_direction = PermissibleValue(text="along_build_direction")
    along_scan_direction = PermissibleValue(text="along_scan_direction")
    radial = PermissibleValue(text="radial")

    _defn = EnumDefinition(
        name="GradientDirectionEnum",
        description="Direction in which the composition changes.",
    )

class GradientProfileEnum(EnumDefinitionImpl):
    """
    How the composition changes.
    """
    direct_switch = PermissibleValue(
        text="direct_switch",
        description="Abrupt change from one material to the next.")
    steps = PermissibleValue(
        text="steps",
        description="Stepwise change in composition.")
    linear = PermissibleValue(text="linear")
    non_linear = PermissibleValue(text="non_linear")
    via_interlayer = PermissibleValue(
        text="via_interlayer",
        description="Change through an inserted interlayer material.")

    _defn = EnumDefinition(
        name="GradientProfileEnum",
        description="How the composition changes.",
    )

class GradientRepresentationEnum(EnumDefinitionImpl):
    """
    How the designed material distribution is represented.
    """
    layer_block_table = PermissibleValue(
        text="layer_block_table",
        description="Table of layer blocks with their compositions.")
    gradation_law = PermissibleValue(
        text="gradation_law",
        description="A mathematical law (see gradation_law).")
    voxel_model = PermissibleValue(text="voxel_model")
    function_of_position = PermissibleValue(text="function_of_position")

    _defn = EnumDefinition(
        name="GradientRepresentationEnum",
        description="How the designed material distribution is represented.",
    )

class PolarityEnum(EnumDefinitionImpl):
    """
    Electrode polarity.
    """
    dcep = PermissibleValue(
        text="dcep",
        description="Direct current, electrode positive.")
    dcen = PermissibleValue(
        text="dcen",
        description="Direct current, electrode negative.")
    ac = PermissibleValue(
        text="ac",
        description="Alternating current.")
    variable_polarity = PermissibleValue(text="variable_polarity")

    _defn = EnumDefinition(
        name="PolarityEnum",
        description="Electrode polarity.",
    )

class RegionKindEnum(EnumDefinitionImpl):
    """
    Region of the part the set applies to.
    """
    contour = PermissibleValue(text="contour")
    infill = PermissibleValue(
        text="infill",
        description="Infill or bulk.")
    support = PermissibleValue(text="support")
    up_skin = PermissibleValue(text="up_skin")
    down_skin = PermissibleValue(text="down_skin")
    preheat = PermissibleValue(
        text="preheat",
        description="Preheat scans (EB-PBF).")
    multibeam_contour = PermissibleValue(
        text="multibeam_contour",
        description="Contour exposed by a second beam (MultiBeam).")

    _defn = EnumDefinition(
        name="RegionKindEnum",
        description="Region of the part the set applies to.",
    )

class SlicingMethodEnum(EnumDefinitionImpl):
    """
    Ways of dividing a part into layers.
    """
    planar_slicing = PermissibleValue(
        text="planar_slicing",
        description="Parallel planar layers of constant height along one build direction.",
        meaning=DP_MSE_VOCAB["planar_slicing"])
    adaptive_slicing = PermissibleValue(
        text="adaptive_slicing",
        description="Parallel planar layers whose height varies with the local geometry.",
        meaning=DP_MSE_VOCAB["adaptive_slicing"])
    multi_direction_slicing = PermissibleValue(
        text="multi_direction_slicing",
        description="""The part is split into sub-volumes, each sliced in planar layers along its own build direction.""",
        meaning=DP_MSE_VOCAB["multi_direction_slicing"])
    curved_layer_slicing = PermissibleValue(
        text="curved_layer_slicing",
        description="""Non-planar layers, from offset surfaces of the part or from a model mapped onto a plane, sliced and mapped back.""",
        meaning=DP_MSE_VOCAB["curved_layer_slicing"])

    _defn = EnumDefinition(
        name="SlicingMethodEnum",
        description="Ways of dividing a part into layers.",
    )

class SpotDefinitionEnum(EnumDefinitionImpl):
    """
    Criterion and plane of the stated spot diameter.
    """
    one_over_e_squared = PermissibleValue(
        text="one_over_e_squared",
        description="Diameter at 1/e² of the peak intensity.")
    d86 = PermissibleValue(
        text="d86",
        description="Diameter containing 86 % of the power.")
    fwhm = PermissibleValue(
        text="fwhm",
        description="Full width at half maximum.")
    nominal = PermissibleValue(
        text="nominal",
        description="Nominal value without stated criterion.")
    at_focus = PermissibleValue(
        text="at_focus",
        description="Stated at the focal plane.")
    on_surface = PermissibleValue(
        text="on_surface",
        description="Stated on the workpiece surface.")

    _defn = EnumDefinition(
        name="SpotDefinitionEnum",
        description="Criterion and plane of the stated spot diameter.",
    )

class SupportTypeEnum(EnumDefinitionImpl):
    """
    Kind of support.
    """
    cone = PermissibleValue(text="cone")
    block = PermissibleValue(text="block")
    lattice = PermissibleValue(text="lattice")
    tree = PermissibleValue(text="tree")
    line = PermissibleValue(text="line")

    _defn = EnumDefinition(
        name="SupportTypeEnum",
        description="Kind of support.",
    )

class WireFeedDirectionEnum(EnumDefinitionImpl):
    """
    Side from which the wire enters the melt pool relative to the travel direction.
    """
    front = PermissibleValue(
        text="front",
        description="Wire enters ahead of the heat source.")
    back = PermissibleValue(
        text="back",
        description="Wire enters behind the heat source.")
    side = PermissibleValue(text="side")
    coaxial = PermissibleValue(text="coaxial")

    _defn = EnumDefinition(
        name="WireFeedDirectionEnum",
        description="Side from which the wire enters the melt pool relative to the travel direction.",
    )

class BilletPreparationEnum(EnumDefinitionImpl):
    """
    How the composite billet was made.
    """
    cast_around_insert = PermissibleValue(
        text="cast_around_insert",
        description="The matrix was cast around an insert.")
    core_inserted_into_drilled_billet = PermissibleValue(
        text="core_inserted_into_drilled_billet",
        description="A core was inserted into a drilled billet.")
    separate_feeding = PermissibleValue(
        text="separate_feeding",
        description="Matrix and reinforcement are fed separately.")

    _defn = EnumDefinition(
        name="BilletPreparationEnum",
        description="How the composite billet was made.",
    )

class CaseHardeningVariantEnum(EnumDefinitionImpl):
    """
    Variant of the treatment.
    """
    gas_carburising = PermissibleValue(text="gas_carburising")
    low_pressure_carburising = PermissibleValue(text="low_pressure_carburising")
    carbonitriding = PermissibleValue(text="carbonitriding")
    induction_hardening = PermissibleValue(text="induction_hardening")

    _defn = EnumDefinition(
        name="CaseHardeningVariantEnum",
        description="Variant of the treatment.",
    )

class CastingOrientationEnum(EnumDefinitionImpl):
    """
    Axis of mould rotation.
    """
    horizontal = PermissibleValue(
        text="horizontal",
        description="Horizontal axis of mould rotation.")
    vertical = PermissibleValue(
        text="vertical",
        description="Vertical axis of mould rotation.")

    _defn = EnumDefinition(
        name="CastingOrientationEnum",
        description="Axis of mould rotation.",
    )

class CoExtrusionVariantEnum(EnumDefinitionImpl):
    """
    Variant of the process.
    """
    direct_coextrusion = PermissibleValue(
        text="direct_coextrusion",
        description="Direct co-extrusion of a composite billet.")
    lateral_angular_coextrusion = PermissibleValue(
        text="lateral_angular_coextrusion",
        description="Lateral angular co-extrusion with fed reinforcement.")

    _defn = EnumDefinition(
        name="CoExtrusionVariantEnum",
        description="Variant of the process.",
    )

class ConsolidationEnum(EnumDefinitionImpl):
    """
    How the foamable precursor was consolidated.
    """
    cold_isostatic_pressing = PermissibleValue(text="cold_isostatic_pressing")
    extrusion = PermissibleValue(text="extrusion")
    hot_pressing = PermissibleValue(text="hot_pressing")
    powder_rolling = PermissibleValue(text="powder_rolling")

    _defn = EnumDefinition(
        name="ConsolidationEnum",
        description="How the foamable precursor was consolidated.",
    )

class CoolingMediumEnum(EnumDefinitionImpl):
    """
    Medium of a cooling or quenching segment.
    """
    water = PermissibleValue(text="water")
    oil = PermissibleValue(text="oil")
    air = PermissibleValue(text="air")
    furnace = PermissibleValue(
        text="furnace",
        description="Cooling in the furnace.")
    gas = PermissibleValue(
        text="gas",
        description="Gas quenching.")

    _defn = EnumDefinition(
        name="CoolingMediumEnum",
        description="Medium of a cooling or quenching segment.",
    )

class DebindingMethodEnum(EnumDefinitionImpl):
    """
    How the binder is removed, with the agent.
    """
    catalytic = PermissibleValue(text="catalytic")
    thermal = PermissibleValue(text="thermal")
    solvent = PermissibleValue(text="solvent")

    _defn = EnumDefinition(
        name="DebindingMethodEnum",
        description="How the binder is removed, with the agent.",
    )

class ExtractionMethodEnum(EnumDefinitionImpl):
    """
    How the specimen was cut out.
    """
    wire_edm = PermissibleValue(
        text="wire_edm",
        description="Wire electrical discharge machining.")
    water_jet = PermissibleValue(text="water_jet")
    saw = PermissibleValue(text="saw")
    milling = PermissibleValue(text="milling")
    turning = PermissibleValue(text="turning")

    _defn = EnumDefinition(
        name="ExtractionMethodEnum",
        description="How the specimen was cut out.",
    )

class FaceSheetBondingEnum(EnumDefinitionImpl):
    """
    How face sheets are joined to the foam core.
    """
    co_extrusion = PermissibleValue(text="co_extrusion")
    roll_cladding = PermissibleValue(text="roll_cladding")
    adhesive = PermissibleValue(text="adhesive")
    in_situ_foaming = PermissibleValue(text="in_situ_foaming")

    _defn = EnumDefinition(
        name="FaceSheetBondingEnum",
        description="How face sheets are joined to the foam core.",
    )

class FormingKindEnum(EnumDefinitionImpl):
    """
    Kind of forming step.
    """
    die_forging = PermissibleValue(text="die_forging")
    cross_wedge_rolling = PermissibleValue(text="cross_wedge_rolling")
    extrusion = PermissibleValue(text="extrusion")
    rolling = PermissibleValue(text="rolling")

    _defn = EnumDefinition(
        name="FormingKindEnum",
        description="Kind of forming step.",
    )

class GrindingKinematicsEnum(EnumDefinitionImpl):
    """
    Kinematics of grinding.
    """
    pendulum_grinding = PermissibleValue(text="pendulum_grinding")
    creep_feed_grinding = PermissibleValue(text="creep_feed_grinding")
    surface_grinding = PermissibleValue(text="surface_grinding")
    cylindrical_grinding = PermissibleValue(text="cylindrical_grinding")
    plunge_grinding = PermissibleValue(
        text="plunge_grinding",
        description="Plunge (infeed) grinding.")
    up_grinding = PermissibleValue(text="up_grinding")
    down_grinding = PermissibleValue(text="down_grinding")

    _defn = EnumDefinition(
        name="GrindingKinematicsEnum",
        description="Kinematics of grinding.",
    )

class GrindingVariantEnum(EnumDefinitionImpl):
    """
    Grinding variant of the final surface, with the standard that requires it.
    """
    plunge_grinding = PermissibleValue(
        text="plunge_grinding",
        description="Plunge (infeed) grinding.")
    longitudinal_grinding = PermissibleValue(text="longitudinal_grinding")

    _defn = EnumDefinition(
        name="GrindingVariantEnum",
        description="Grinding variant of the final surface, with the standard that requires it.",
    )

class HeatingMethodEnum(EnumDefinitionImpl):
    """
    How the workpiece is heated before forming.
    """
    induction = PermissibleValue(text="induction")
    furnace = PermissibleValue(text="furnace")
    conduction = PermissibleValue(text="conduction")

    _defn = EnumDefinition(
        name="HeatingMethodEnum",
        description="How the workpiece is heated before forming.",
    )

class LayerProcessEnum(EnumDefinitionImpl):
    """
    Process used for a layer.
    """
    tape_casting = PermissibleValue(text="tape_casting")
    screen_printing = PermissibleValue(text="screen_printing")
    plasma_spraying = PermissibleValue(text="plasma_spraying")
    eb_pvd = PermissibleValue(
        text="eb_pvd",
        description="Electron-beam physical vapour deposition.")

    _defn = EnumDefinition(
        name="LayerProcessEnum",
        description="Process used for a layer.",
    )

class MachiningKindEnum(EnumDefinitionImpl):
    """
    Kind of machining.
    """
    face_milling = PermissibleValue(text="face_milling")
    slot_milling = PermissibleValue(text="slot_milling")
    side_milling = PermissibleValue(text="side_milling")
    ball_end_milling = PermissibleValue(text="ball_end_milling")
    turning = PermissibleValue(text="turning")
    hard_turning = PermissibleValue(text="hard_turning")
    cryogenic_turning = PermissibleValue(text="cryogenic_turning")
    skive_hobbing = PermissibleValue(text="skive_hobbing")
    weld_recontouring = PermissibleValue(
        text="weld_recontouring",
        description="Re-contouring of welds or deposits.")

    _defn = EnumDefinition(
        name="MachiningKindEnum",
        description="Kind of machining.",
    )

class MountingEnum(EnumDefinitionImpl):
    """
    Embedding of the section.
    """
    hot = PermissibleValue(
        text="hot",
        description="Hot embedding.")
    cold = PermissibleValue(
        text="cold",
        description="Cold embedding.")
    none = PermissibleValue(
        text="none",
        description="Not embedded.")

    _defn = EnumDefinition(
        name="MountingEnum",
        description="Embedding of the section.",
    )

class PreparationKindEnum(EnumDefinitionImpl):
    """
    Kind of preparation.
    """
    blending = PermissibleValue(text="blending")
    ball_milling = PermissibleValue(text="ball_milling")
    sieving = PermissibleValue(text="sieving")
    drying = PermissibleValue(text="drying")
    baking = PermissibleValue(text="baking")

    _defn = EnumDefinition(
        name="PreparationKindEnum",
        description="Kind of preparation.",
    )

class ProcessingAttributeTypeEnum(EnumDefinitionImpl):
    """
    Types for the generic attributes of processing plans: porous-metal routes, layer and coating processes for graded
    layers, machining, grinding, heat treatment, feedstock and specimen preparation.
    """
    space_holder_material = PermissibleValue(
        text="space_holder_material",
        description="Material of the space holder (e.g. PMMA, NaCl, carbamide) and how it is removed.",
        meaning=DP_MSE_VOCAB["space_holder_material"])
    space_holder_size_fraction = PermissibleValue(
        text="space_holder_size_fraction",
        description="Particle size fraction of the space holder (lower and upper bound).",
        meaning=DP_MSE_VOCAB["space_holder_size_fraction"])
    space_holder_volume_fraction = PermissibleValue(
        text="space_holder_volume_fraction",
        description="Volume fraction of space holder in the powder mixture.",
        meaning=DP_MSE_VOCAB["space_holder_volume_fraction"])
    compaction_pressure = PermissibleValue(
        text="compaction_pressure",
        description="Pressure used to compact the powder or powder–holder mixture.",
        meaning=DP_MSE_VOCAB["compaction_pressure"])
    sheet_compression_ratio = PermissibleValue(
        text="sheet_compression_ratio",
        description="Thickness reduction applied to a porous sheet to set its porosity.",
        meaning=DP_MSE_VOCAB["sheet_compression_ratio"])
    cell_size_ppi = PermissibleValue(
        text="cell_size_ppi",
        description="Nominal cell size class of a purchased foam in pores per inch.",
        meaning=DP_MSE_VOCAB["cell_size_ppi"])
    coolant_type = PermissibleValue(
        text="coolant_type",
        description="""Cooling lubricant of a machining or grinding step (dry, emulsion, mineral oil, minimum quantity lubrication, cryogenic CO₂ or LN₂), with product name where given.""",
        meaning=DP_MSE_VOCAB["coolant_type"])
    feed_speed = PermissibleValue(
        text="feed_speed",
        description="Feed speed of the workpiece, table or tool (vw, vf).",
        meaning=DP_MSE_VOCAB["feed_speed"])
    layer_process_kind = PermissibleValue(
        text="layer_process_kind",
        description="Process used for a layer (tape casting, screen printing, plasma spraying, EB-PVD).",
        meaning=DP_MSE_VOCAB["layer_process_kind"])
    firing_temperature = PermissibleValue(
        text="firing_temperature",
        description="Co-firing or sintering temperature of a layer stack.",
        meaning=DP_MSE_VOCAB["firing_temperature"])
    layer_mass_ratio = PermissibleValue(
        text="layer_mass_ratio",
        description="Mass ratio of the constituents in one layer of a graded stack.",
        meaning=DP_MSE_VOCAB["layer_mass_ratio"])
    ball_to_powder_ratio = PermissibleValue(
        text="ball_to_powder_ratio",
        description="Mass ratio of milling balls to powder.",
        meaning=DP_MSE_VOCAB["ball_to_powder_ratio"])
    depth_of_cut = PermissibleValue(
        text="depth_of_cut",
        description="Depth of cut of the final machining pass.",
        meaning=DP_MSE_VOCAB["depth_of_cut"])
    cutting_speed = PermissibleValue(
        text="cutting_speed",
        description="Cutting speed of a machining step.",
        meaning=DP_MSE_VOCAB["cutting_speed"])
    feed_per_tooth = PermissibleValue(
        text="feed_per_tooth",
        description="Feed per tooth of a milling step.",
        meaning=DP_MSE_VOCAB["feed_per_tooth"])
    feed_per_revolution = PermissibleValue(
        text="feed_per_revolution",
        description="""Feed of the tool per revolution of the workpiece or the spindle in a cutting step (turning, boring, drilling). For deep rolling, use the named setting rolling_feed.""",
        meaning=DP_MSE_VOCAB["feed_per_revolution"])
    width_of_cut = PermissibleValue(
        text="width_of_cut",
        description="Radial width of cut of a milling step.",
        meaning=DP_MSE_VOCAB["width_of_cut"])
    milling_mode = PermissibleValue(
        text="milling_mode",
        description="Up or down milling, dry or with coolant.",
        meaning=DP_MSE_VOCAB["milling_mode"])
    cutting_tool = PermissibleValue(
        text="cutting_tool",
        description="""Cutting tool (type, diameter, number of teeth, helix, rake and clearance angles, coating, measured cutting-edge radius). Details and use history in CuttingTool (machining).""",
        meaning=DP_MSE_VOCAB["cutting_tool"])
    temperature_control_point = PermissibleValue(
        text="temperature_control_point",
        description="Where the controlling or recording thermocouple sat (furnace, load).",
        meaning=DP_MSE_VOCAB["temperature_control_point"])

    _defn = EnumDefinition(
        name="ProcessingAttributeTypeEnum",
        description="""Types for the generic attributes of processing plans: porous-metal routes, layer and coating processes for graded layers, machining, grinding, heat treatment, feedstock and specimen preparation.""",
    )

class SegmentKindEnum(EnumDefinitionImpl):
    """
    Kind of segment.
    """
    heating = PermissibleValue(text="heating")
    holding = PermissibleValue(text="holding")
    cooling = PermissibleValue(text="cooling")
    quenching = PermissibleValue(text="quenching")

    _defn = EnumDefinition(
        name="SegmentKindEnum",
        description="Kind of segment.",
    )

class SurfaceTreatmentEnum(EnumDefinitionImpl):
    """
    Surface treatment applied to the part or specimen.
    """
    pickling = PermissibleValue(text="pickling")
    shot_peening = PermissibleValue(text="shot_peening")
    micro_peening = PermissibleValue(text="micro_peening")
    laser_shock_peening = PermissibleValue(text="laser_shock_peening")
    deep_rolling = PermissibleValue(
        text="deep_rolling",
        description="Deep (or hydrostatic) rolling.")
    microtexturing = PermissibleValue(text="microtexturing")
    finishing_to_target_roughness = PermissibleValue(
        text="finishing_to_target_roughness",
        description="Finishing to a target roughness (see target_roughness).")

    _defn = EnumDefinition(
        name="SurfaceTreatmentEnum",
        description="Surface treatment applied to the part or specimen.",
    )

class TreatmentLoadEnum(EnumDefinitionImpl):
    """
    What was treated; decides which entity gets the new state.
    """
    whole_part = PermissibleValue(text="whole_part")
    section = PermissibleValue(text="section")
    individual_specimens = PermissibleValue(text="individual_specimens")

    _defn = EnumDefinition(
        name="TreatmentLoadEnum",
        description="What was treated; decides which entity gets the new state.",
    )

class CurrentSensorEnum(EnumDefinitionImpl):
    """
    Kind of current sensor.
    """
    hall_sensor = PermissibleValue(text="hall_sensor")
    clamp_meter = PermissibleValue(text="clamp_meter")
    shunt = PermissibleValue(text="shunt")
    machine_internal = PermissibleValue(
        text="machine_internal",
        description="Measured by the machine or power source itself.")

    _defn = EnumDefinition(
        name="CurrentSensorEnum",
        description="Kind of current sensor.",
    )

class MonitoringMethodEnum(EnumDefinitionImpl):
    """
    Methods that turn monitored signals into alarms.
    """
    control_chart = PermissibleValue(
        text="control_chart",
        description="""Control chart on one or several signals (Shewhart, CUSUM, EWMA, Hotelling T²) with limits from the spread of in-control data under a distribution assumption.""",
        meaning=DP_MSE_VOCAB["control_chart"])
    one_class_classifier = PermissibleValue(
        text="one_class_classifier",
        description="""Classifier trained on in-control data only (support vector data description, one-class support vector machine); any point outside the learnt region is out of control. Needs no distribution assumption.""",
        meaning=DP_MSE_VOCAB["one_class_classifier"])
    fixed_threshold = PermissibleValue(
        text="fixed_threshold",
        description="Fixed limit on a signal or feature, set by hand or from a specification.",
        meaning=DP_MSE_VOCAB["fixed_threshold"])

    _defn = EnumDefinition(
        name="MonitoringMethodEnum",
        description="Methods that turn monitored signals into alarms.",
    )

class PyrometerModeEnum(EnumDefinitionImpl):
    """
    One-colour or two-colour measurement.
    """
    one_colour = PermissibleValue(text="one_colour")
    two_colour = PermissibleValue(
        text="two_colour",
        description="Ratio pyrometry.")

    _defn = EnumDefinition(
        name="PyrometerModeEnum",
        description="One-colour or two-colour measurement.",
    )

class ScanModeEnum(EnumDefinitionImpl):
    """
    Whether deposition stops for the scan or the scan runs during deposition.
    """
    stop_and_scan = PermissibleValue(
        text="stop_and_scan",
        description="Deposition stops for the scan.")
    on_the_fly = PermissibleValue(
        text="on_the_fly",
        description="The scan runs during deposition.")

    _defn = EnumDefinition(
        name="ScanModeEnum",
        description="Whether deposition stops for the scan or the scan runs during deposition.",
    )

class SensorMountingEnum(EnumDefinitionImpl):
    """
    How the sensor is mounted relative to the heat source.
    """
    coaxial = PermissibleValue(
        text="coaxial",
        description="Coaxial with the heat source.")
    paraxial_leading = PermissibleValue(
        text="paraxial_leading",
        description="Paraxial, ahead of the heat source.")
    paraxial_trailing = PermissibleValue(
        text="paraxial_trailing",
        description="Paraxial, behind the heat source.")
    fixed_in_chamber = PermissibleValue(text="fixed_in_chamber")
    hand_held = PermissibleValue(text="hand_held")

    _defn = EnumDefinition(
        name="SensorMountingEnum",
        description="How the sensor is mounted relative to the heat source.",
    )

class ThermocoupleTypeEnum(EnumDefinitionImpl):
    """
    Thermocouple type.
    """
    type_k = PermissibleValue(text="type_k")
    type_j = PermissibleValue(text="type_j")
    type_n = PermissibleValue(text="type_n")
    type_t = PermissibleValue(text="type_t")
    type_e = PermissibleValue(text="type_e")
    type_r = PermissibleValue(text="type_r")
    type_s = PermissibleValue(text="type_s")
    type_b = PermissibleValue(text="type_b")
    type_c = PermissibleValue(
        text="type_c",
        description="Tungsten-rhenium (type C).")

    _defn = EnumDefinition(
        name="ThermocoupleTypeEnum",
        description="Thermocouple type.",
    )

class CharacterizationAttributeTypeEnum(EnumDefinitionImpl):
    """
    Types for the generic attributes of test and measurement procedures: rarer mechanical tests, cellular, interface
    and component tests, tribology, other characterisation techniques, surface texture and topography.
    """
    stress_reference_area = PermissibleValue(
        text="stress_reference_area",
        description="Area used to compute stress (total cross-section of the specimen or solid area).",
        meaning=DP_MSE_VOCAB["stress_reference_area"])
    plateau_strain_window = PermissibleValue(
        text="plateau_strain_window",
        description="Strain range over which the plateau stress is averaged (lower and upper bound).",
        meaning=DP_MSE_VOCAB["plateau_strain_window"])
    platen_condition = PermissibleValue(
        text="platen_condition",
        description="Platen lubrication or guidance (e.g. Teflon sheets, compression cage).",
        meaning=DP_MSE_VOCAB["platen_condition"])
    cells_across_specimen = PermissibleValue(
        text="cells_across_specimen",
        description="Number of cells across the smallest specimen dimension (size effect).",
        meaning=DP_MSE_VOCAB["cells_across_specimen"])
    test_slice_thickness = PermissibleValue(
        text="test_slice_thickness",
        description="Thickness of the slice tested in a push-out test (after plane-parallel machining).",
        meaning=DP_MSE_VOCAB["test_slice_thickness"])
    sampling_start_offset = PermissibleValue(
        text="sampling_start_offset",
        description="""Distance from a reference feature (e.g. where weld seams close) to the first sample of a sampling plan.""",
        meaning=DP_MSE_VOCAB["sampling_start_offset"])
    lubricant_temperature = PermissibleValue(
        text="lubricant_temperature",
        description="Temperature of the lubricant in a machine-element test rig.",
        meaning=DP_MSE_VOCAB["lubricant_temperature"])
    contact_pressure = PermissibleValue(
        text="contact_pressure",
        description="Hertzian contact pressure of the component test.",
        meaning=DP_MSE_VOCAB["contact_pressure"])
    damage_mode = PermissibleValue(
        text="damage_mode",
        description="""Kind of surface damage (pitting, peeling, chipping, scuffing, abrasion) and the wear phase (running-in, steady state, unstable).""",
        meaning=DP_MSE_VOCAB["damage_mode"])
    operating_behaviour = PermissibleValue(
        text="operating_behaviour",
        description="Class of the friction behaviour over the run (stable, metastable, unstable).",
        meaning=DP_MSE_VOCAB["operating_behaviour"])
    load_cell_capacity = PermissibleValue(
        text="load_cell_capacity",
        description="Capacity of the load cell used.",
        meaning=DP_MSE_VOCAB["load_cell_capacity"])
    maximum_indentation_load = PermissibleValue(
        text="maximum_indentation_load",
        description="Maximum load of an instrumented or nanoindentation test.",
        meaning=DP_MSE_VOCAB["maximum_indentation_load"])
    number_of_load_cycles = PermissibleValue(
        text="number_of_load_cycles",
        description="Number of load–unload cycles of a cyclic indentation test.",
        meaning=DP_MSE_VOCAB["number_of_load_cycles"])
    impact_notch_type = PermissibleValue(
        text="impact_notch_type",
        description="Notch type of an impact specimen (Charpy V, U).",
        meaning=DP_MSE_VOCAB["impact_notch_type"])
    pendulum_energy = PermissibleValue(
        text="pendulum_energy",
        description="Nominal energy of the impact pendulum.",
        meaning=DP_MSE_VOCAB["pendulum_energy"])
    compression_specimen_ratio = PermissibleValue(
        text="compression_specimen_ratio",
        description="Height-to-diameter ratio of a compression specimen.",
        meaning=DP_MSE_VOCAB["compression_specimen_ratio"])
    counter_body = PermissibleValue(
        text="counter_body",
        description="Counter-body of a wear test (material, shape, diameter).",
        meaning=DP_MSE_VOCAB["counter_body"])
    normal_load = PermissibleValue(
        text="normal_load",
        description="Normal load of a wear or friction test.",
        meaning=DP_MSE_VOCAB["normal_load"])
    sliding_speed = PermissibleValue(
        text="sliding_speed",
        description="Sliding speed of a wear test.",
        meaning=DP_MSE_VOCAB["sliding_speed"])
    sliding_distance = PermissibleValue(
        text="sliding_distance",
        description="Total sliding distance or number of cycles of a wear test.",
        meaning=DP_MSE_VOCAB["sliding_distance"])
    dic_setup = PermissibleValue(
        text="dic_setup",
        description="DIC configuration (2D or 3D, cameras, speckle pattern, software).",
        meaning=DP_MSE_VOCAB["dic_setup"])
    dic_subset_size = PermissibleValue(
        text="dic_subset_size",
        description="Subset size of the DIC correlation (with step size).",
        meaning=DP_MSE_VOCAB["dic_subset_size"])
    virtual_extensometer_length = PermissibleValue(
        text="virtual_extensometer_length",
        description="Length of a virtual extensometer evaluated from DIC.",
        meaning=DP_MSE_VOCAB["virtual_extensometer_length"])
    creep_stress = PermissibleValue(
        text="creep_stress",
        description="Constant stress of a creep test (test temperature in test_temperature).",
        meaning=DP_MSE_VOCAB["creep_stress"])
    creep_duration_limit = PermissibleValue(
        text="creep_duration_limit",
        description="Planned maximum duration of a creep test, or the rupture criterion.",
        meaning=DP_MSE_VOCAB["creep_duration_limit"])
    loading_amplitude_increment = PermissibleValue(
        text="loading_amplitude_increment",
        description="""Step of the stress amplitude in a load-increase fatigue test (with the cycles per step in load_step_cycles).""",
        meaning=DP_MSE_VOCAB["loading_amplitude_increment"])
    load_step_cycles = PermissibleValue(
        text="load_step_cycles",
        description="Number of cycles per load step of a load-increase or block-loading fatigue test.",
        meaning=DP_MSE_VOCAB["load_step_cycles"])
    proof_test_pressure = PermissibleValue(
        text="proof_test_pressure",
        description="Pressure applied in a component proof test, with hold time and test medium.",
        meaning=DP_MSE_VOCAB["proof_test_pressure"])
    leak_test_method = PermissibleValue(
        text="leak_test_method",
        description="""Leak-detection method and acceptance criterion (e.g. pressure decay, helium leak test), with the governing code.""",
        meaning=DP_MSE_VOCAB["leak_test_method"])
    extrusion_test_speed = PermissibleValue(
        text="extrusion_test_speed",
        description="Piston or extrusion speed of a paste extrusion test.",
        meaning=DP_MSE_VOCAB["extrusion_test_speed"])
    die_diameter = PermissibleValue(
        text="die_diameter",
        description="Diameter of the extrusion die or nozzle in a paste extrusion test.",
        meaning=DP_MSE_VOCAB["die_diameter"])
    imposed_elongation = PermissibleValue(
        text="imposed_elongation",
        description="Elongation imposed during a hot-cracking test, with its speed.",
        meaning=DP_MSE_VOCAB["imposed_elongation"])
    minimum_feature_size = PermissibleValue(
        text="minimum_feature_size",
        description="Smallest feature counted in an image analysis.",
        meaning=DP_MSE_VOCAB["minimum_feature_size"])
    number_of_fields = PermissibleValue(
        text="number_of_fields",
        description="Number of images or fields evaluated (and specimens they come from).",
        meaning=DP_MSE_VOCAB["number_of_fields"])
    alignment_method = PermissibleValue(
        text="alignment_method",
        description="How a scan or CMM data set was aligned to the CAD model.",
        meaning=DP_MSE_VOCAB["alignment_method"])
    stylus_tip_radius = PermissibleValue(
        text="stylus_tip_radius",
        description="Tip radius of a stylus profilometer.",
        meaning=DP_MSE_VOCAB["stylus_tip_radius"])
    cut_off_length = PermissibleValue(
        text="cut_off_length",
        description="Cut-off wavelength of the roughness filter.",
        meaning=DP_MSE_VOCAB["cut_off_length"])
    evaluation_length = PermissibleValue(
        text="evaluation_length",
        description="Evaluation length of a roughness measurement.",
        meaning=DP_MSE_VOCAB["evaluation_length"])
    measuring_direction = PermissibleValue(
        text="measuring_direction",
        description="Direction of a profile measurement relative to the layers (along or across).",
        meaning=DP_MSE_VOCAB["measuring_direction"])
    electrolyte = PermissibleValue(
        text="electrolyte",
        description="Electrolyte of a corrosion test (composition, concentration, temperature).",
        meaning=DP_MSE_VOCAB["electrolyte"])
    reference_electrode = PermissibleValue(
        text="reference_electrode",
        description="Reference electrode of the electrochemical measurement (e.g. SCE, Ag/AgCl).",
        meaning=DP_MSE_VOCAB["reference_electrode"])
    potential_scan_rate = PermissibleValue(
        text="potential_scan_rate",
        description="Scan rate of potentiodynamic polarisation.",
        meaning=DP_MSE_VOCAB["potential_scan_rate"])
    eis_frequency_range = PermissibleValue(
        text="eis_frequency_range",
        description="Frequency range (lower and upper bound) of an impedance measurement, with amplitude.",
        meaning=DP_MSE_VOCAB["eis_frequency_range"])
    exposed_area = PermissibleValue(
        text="exposed_area",
        description="Area of the specimen exposed to the electrolyte.",
        meaning=DP_MSE_VOCAB["exposed_area"])
    magnetising_field = PermissibleValue(
        text="magnetising_field",
        description="Field applied for magnetisation or demagnetisation (with frequency for AC demagnetisation).",
        meaning=DP_MSE_VOCAB["magnetising_field"])
    analysis_heating_rate = PermissibleValue(
        text="analysis_heating_rate",
        description="Heating rate of a thermal analysis.",
        meaning=DP_MSE_VOCAB["analysis_heating_rate"])
    facility_name = PermissibleValue(
        text="facility_name",
        description="""Large-scale facility and instrument or beamline (e.g. a neutron source and its SANS instrument).""",
        meaning=DP_MSE_VOCAB["facility_name"])
    probe_wavelength = PermissibleValue(
        text="probe_wavelength",
        description="Wavelength of the neutron or X-ray probe.",
        meaning=DP_MSE_VOCAB["probe_wavelength"])
    proposal_identifier = PermissibleValue(
        text="proposal_identifier",
        description="Identifier of the beamtime proposal, which links to the facility's own metadata.",
        meaning=DP_MSE_VOCAB["proposal_identifier"])
    powder_stream_measurement_setup = PermissibleValue(
        text="powder_stream_measurement_setup",
        description="""Light-sheet and camera set-up of a powder-stream measurement (plane spacing, luminosity thresholds, gas and feed settings).""",
        meaning=DP_MSE_VOCAB["powder_stream_measurement_setup"])
    immersion_fluid = PermissibleValue(
        text="immersion_fluid",
        description="Fluid and temperature of an Archimedes density measurement.",
        meaning=DP_MSE_VOCAB["immersion_fluid"])
    reference_density = PermissibleValue(
        text="reference_density",
        description="Density of the fully dense material used to compute relative density, with its source.",
        meaning=DP_MSE_VOCAB["reference_density"])
    short_wavelength_cutoff = PermissibleValue(
        text="short_wavelength_cutoff",
        description="""λs cut-off (profile) or S-filter nesting index (areal) that removes short wavelengths; to be matched to the lateral resolution or voxel size.""",
        meaning=DP_MSE_VOCAB["short_wavelength_cutoff"])
    lateral_sampling_interval = PermissibleValue(
        text="lateral_sampling_interval",
        description="Distance between measured points on the surface (or the voxel size after resampling).",
        meaning=DP_MSE_VOCAB["lateral_sampling_interval"])
    numerical_aperture = PermissibleValue(
        text="numerical_aperture",
        description="Numerical aperture of the objective of an optical topography instrument.",
        meaning=DP_MSE_VOCAB["numerical_aperture"])
    peak_position_method = PermissibleValue(
        text="peak_position_method",
        description="""How the peak position is found (pseudo-Voigt fit, centre of gravity), and the deconvolution of overlapping peaks.""",
        meaning=DP_MSE_VOCAB["peak_position_method"])

    _defn = EnumDefinition(
        name="CharacterizationAttributeTypeEnum",
        description="""Types for the generic attributes of test and measurement procedures: rarer mechanical tests, cellular, interface and component tests, tribology, other characterisation techniques, surface texture and topography.""",
    )

class CompositionMethodEnum(EnumDefinitionImpl):
    """
    Method.
    """
    spark_oes = PermissibleValue(
        text="spark_oes",
        description="Spark optical emission spectrometry.")
    icp_oes = PermissibleValue(
        text="icp_oes",
        description="Inductively coupled plasma optical emission spectrometry.")
    gdoes = PermissibleValue(
        text="gdoes",
        description="Glow-discharge optical emission spectrometry.")
    xrf = PermissibleValue(
        text="xrf",
        description="X-ray fluorescence.")
    wet_chemistry = PermissibleValue(text="wet_chemistry")
    combustion_analysis = PermissibleValue(
        text="combustion_analysis",
        description="Combustion analysis for carbon and sulphur.")
    inert_gas_fusion = PermissibleValue(
        text="inert_gas_fusion",
        description="Inert-gas fusion for oxygen, nitrogen and hydrogen.")
    eds = PermissibleValue(
        text="eds",
        description="Energy-dispersive X-ray spectroscopy.")
    epma_wds = PermissibleValue(
        text="epma_wds",
        description="Electron probe microanalysis with wavelength-dispersive spectroscopy.")

    _defn = EnumDefinition(
        name="CompositionMethodEnum",
        description="Method.",
    )

class ControlTypeEnum(EnumDefinitionImpl):
    """
    Controlled variable of the fatigue test.
    """
    load = PermissibleValue(
        text="load",
        description="Load (or stress) control.")
    strain = PermissibleValue(
        text="strain",
        description="Strain control.")
    displacement = PermissibleValue(
        text="displacement",
        description="Displacement control.")

    _defn = EnumDefinition(
        name="ControlTypeEnum",
        description="Controlled variable of the fatigue test.",
    )

class CrackLengthMethodEnum(EnumDefinitionImpl):
    """
    How crack length was measured.
    """
    compliance = PermissibleValue(text="compliance")
    potential_drop = PermissibleValue(text="potential_drop")
    optical = PermissibleValue(text="optical")

    _defn = EnumDefinition(
        name="CrackLengthMethodEnum",
        description="How crack length was measured.",
    )

class DamageModeEnum(EnumDefinitionImpl):
    """
    Kind of surface damage and the wear phase.
    """
    pitting = PermissibleValue(text="pitting")
    peeling = PermissibleValue(text="peeling")
    chipping = PermissibleValue(text="chipping")
    scuffing = PermissibleValue(text="scuffing")
    abrasion = PermissibleValue(text="abrasion")
    running_in_wear = PermissibleValue(
        text="running_in_wear",
        description="Wear phase during running-in.")
    steady_state_wear = PermissibleValue(
        text="steady_state_wear",
        description="Steady-state wear phase.")
    unstable_wear = PermissibleValue(
        text="unstable_wear",
        description="Unstable (progressive) wear phase.")

    _defn = EnumDefinition(
        name="DamageModeEnum",
        description="Kind of surface damage and the wear phase.",
    )

class DetectorEnum(EnumDefinitionImpl):
    """
    Detector used.
    """
    se = PermissibleValue(
        text="se",
        description="Secondary electron detector.")
    bse = PermissibleValue(
        text="bse",
        description="Backscattered electron detector.")
    eds = PermissibleValue(
        text="eds",
        description="Energy-dispersive X-ray detector.")
    wds = PermissibleValue(
        text="wds",
        description="Wavelength-dispersive X-ray detector.")
    ebsd = PermissibleValue(
        text="ebsd",
        description="Electron backscatter diffraction detector.")

    _defn = EnumDefinition(
        name="DetectorEnum",
        description="Detector used.",
    )

class HardnessScaleEnum(EnumDefinitionImpl):
    """
    Hardness method and scale.
    """
    hv = PermissibleValue(
        text="hv",
        description="Vickers; state the load in test_force (e.g. HV0.1, HV10).")
    hk = PermissibleValue(
        text="hk",
        description="Knoop.")
    hbw = PermissibleValue(
        text="hbw",
        description="Brinell with tungsten-carbide ball.")
    hra = PermissibleValue(
        text="hra",
        description="Rockwell A.")
    hrb = PermissibleValue(
        text="hrb",
        description="Rockwell B.")
    hrc = PermissibleValue(
        text="hrc",
        description="Rockwell C.")
    hm = PermissibleValue(
        text="hm",
        description="Martens hardness (instrumented indentation).")
    hit = PermissibleValue(
        text="hit",
        description="Indentation hardness HIT (instrumented indentation).")

    _defn = EnumDefinition(
        name="HardnessScaleEnum",
        description="Hardness method and scale.",
    )

class IndentationPatternEnum(EnumDefinitionImpl):
    """
    Arrangement of the indents.
    """
    line_profile = PermissibleValue(text="line_profile")
    grid = PermissibleValue(text="grid")
    single_points_per_zone = PermissibleValue(text="single_points_per_zone")

    _defn = EnumDefinition(
        name="IndentationPatternEnum",
        description="Arrangement of the indents.",
    )

class IndenterTypeEnum(EnumDefinitionImpl):
    """
    Indenter geometry.
    """
    vickers = PermissibleValue(text="vickers")
    knoop = PermissibleValue(text="knoop")
    berkovich = PermissibleValue(text="berkovich")
    ball = PermissibleValue(text="ball")
    cone = PermissibleValue(text="cone")

    _defn = EnumDefinition(
        name="IndenterTypeEnum",
        description="Indenter geometry.",
    )

class LoadingTypeEnum(EnumDefinitionImpl):
    """
    Loading type and path.
    """
    axial = PermissibleValue(text="axial")
    bending = PermissibleValue(text="bending")
    torsion = PermissibleValue(text="torsion")
    biaxial_in_phase = PermissibleValue(text="biaxial_in_phase")
    biaxial_out_of_phase = PermissibleValue(text="biaxial_out_of_phase")

    _defn = EnumDefinition(
        name="LoadingTypeEnum",
        description="Loading type and path.",
    )

class LubricationMethodEnum(EnumDefinitionImpl):
    """
    How the lubricant reaches the contact.
    """
    circulating = PermissibleValue(text="circulating")
    sump = PermissibleValue(
        text="sump",
        description="Oil sump; state the oil level.")
    injection = PermissibleValue(text="injection")
    applied_by_hand = PermissibleValue(text="applied_by_hand")
    impregnated = PermissibleValue(
        text="impregnated",
        description="Lubricant impregnated in the part.")
    grease_fill = PermissibleValue(text="grease_fill")
    solid_lubricant = PermissibleValue(text="solid_lubricant")

    _defn = EnumDefinition(
        name="LubricationMethodEnum",
        description="How the lubricant reaches the contact.",
    )

class OperatingBehaviourEnum(EnumDefinitionImpl):
    """
    Class of the friction behaviour over the run.
    """
    stable = PermissibleValue(text="stable")
    metastable = PermissibleValue(text="metastable")
    unstable = PermissibleValue(text="unstable")

    _defn = EnumDefinition(
        name="OperatingBehaviourEnum",
        description="Class of the friction behaviour over the run.",
    )

class PhaseQuantificationEnum(EnumDefinitionImpl):
    """
    How phase fractions were derived.
    """
    rietveld = PermissibleValue(text="rietveld")
    reference_intensity_ratio = PermissibleValue(text="reference_intensity_ratio")
    semi_quantitative_software = PermissibleValue(text="semi_quantitative_software")
    direct_comparison = PermissibleValue(text="direct_comparison")

    _defn = EnumDefinition(
        name="PhaseQuantificationEnum",
        description="How phase fractions were derived.",
    )

class ReferenceAreaEnum(EnumDefinitionImpl):
    """
    Area used to compute stress.
    """
    total_cross_section = PermissibleValue(
        text="total_cross_section",
        description="Total cross-section of the specimen.")
    solid_area = PermissibleValue(
        text="solid_area",
        description="Solid (load-bearing) area only.")

    _defn = EnumDefinition(
        name="ReferenceAreaEnum",
        description="Area used to compute stress.",
    )

class ResidualStressKindEnum(EnumDefinitionImpl):
    """
    Kind of residual stress.
    """
    kind_i = PermissibleValue(
        text="kind_i",
        description="Residual stress of the first kind (macro stress), after Macherauch.")
    kind_ii = PermissibleValue(
        text="kind_ii",
        description="Residual stress of the second kind (grain-scale), after Macherauch.")
    kind_iii = PermissibleValue(
        text="kind_iii",
        description="Residual stress of the third kind (atomic scale), after Macherauch.")
    phase_specific = PermissibleValue(
        text="phase_specific",
        description="Phase-specific value in a multiphase material (mix of kind I and kind II).")

    _defn = EnumDefinition(
        name="ResidualStressKindEnum",
        description="Kind of residual stress.",
    )

class TerminationReasonEnum(EnumDefinitionImpl):
    """
    Why the test ended; decides whether a life value is censored.
    """
    test_part_failure = PermissibleValue(
        text="test_part_failure",
        description="Failure of the test part (an uncensored life value).")
    stop_criterion_reached = PermissibleValue(text="stop_criterion_reached")
    other_part_failure = PermissibleValue(
        text="other_part_failure",
        description="Failure of another part of the assembly (the life value is censored).")
    manual_stop = PermissibleValue(text="manual_stop")
    planned_end = PermissibleValue(
        text="planned_end",
        description="Planned end without failure (run-out; the life value is censored).")

    _defn = EnumDefinition(
        name="TerminationReasonEnum",
        description="Why the test ended; decides whether a life value is censored.",
    )

class TestRateControlEnum(EnumDefinitionImpl):
    """
    What the test rate refers to — crosshead speed, strain rate or stress rate.
    """
    crosshead_speed = PermissibleValue(text="crosshead_speed")
    strain_rate = PermissibleValue(text="strain_rate")
    stress_rate = PermissibleValue(text="stress_rate")

    _defn = EnumDefinition(
        name="TestRateControlEnum",
        description="What the test rate refers to — crosshead speed, strain rate or stress rate.",
    )

class TestValidityEnum(EnumDefinitionImpl):
    """
    Outcome status of the test for one specimen.
    """
    valid = PermissibleValue(text="valid")
    invalid = PermissibleValue(text="invalid")
    excluded = PermissibleValue(
        text="excluded",
        description="Excluded, with the reason stated in the record.")
    run_out = PermissibleValue(
        text="run_out",
        description="Run-out (no failure within the limit).")

    _defn = EnumDefinition(
        name="TestValidityEnum",
        description="Outcome status of the test for one specimen.",
    )

class TribologicalTestCategoryEnum(EnumDefinitionImpl):
    """
    Category of the test from field test to simple specimen test.
    """
    category_i = PermissibleValue(
        text="category_i",
        description="Field test under operating conditions (DIN 50322).")
    category_ii = PermissibleValue(
        text="category_ii",
        description="Test-bench test with the complete machine (DIN 50322).")
    category_iii = PermissibleValue(
        text="category_iii",
        description="Test-bench test with an assembly or subassembly (DIN 50322).")
    category_iv = PermissibleValue(
        text="category_iv",
        description="Test with an unchanged component or a scaled-down assembly (DIN 50322).")
    category_v = PermissibleValue(
        text="category_v",
        description="Test with specimens under component-like stressing (DIN 50322).")
    category_vi = PermissibleValue(
        text="category_vi",
        description="Model test with simple specimens (DIN 50322).")

    _defn = EnumDefinition(
        name="TribologicalTestCategoryEnum",
        description="Category of the test from field test to simple specimen test.",
    )

class WaveformEnum(EnumDefinitionImpl):
    """
    Shape of the loading signal.
    """
    sinusoidal = PermissibleValue(text="sinusoidal")
    triangular = PermissibleValue(text="triangular")
    square = PermissibleValue(text="square")

    _defn = EnumDefinition(
        name="WaveformEnum",
        description="Shape of the loading signal.",
    )

class HeatSourceModelEnum(EnumDefinitionImpl):
    """
    Models of the energy input in welding and AM simulations.
    """
    gaussian_surface_flux = PermissibleValue(
        text="gaussian_surface_flux",
        description="Heat flux on the surface with a Gaussian distribution around the beam axis.",
        meaning=DP_MSE_VOCAB["gaussian_surface_flux"])
    double_ellipsoid_heat_source = PermissibleValue(
        text="double_ellipsoid_heat_source",
        description="""Volumetric Gaussian heat source after Goldak, made of a front and a rear quarter ellipsoid with semi-axes a, b, c_f, c_r and fractions f_f + f_r = 2.""",
        meaning=DP_MSE_VOCAB["double_ellipsoid_heat_source"])
    ray_tracing_heat_source = PermissibleValue(
        text="ray_tracing_heat_source",
        description="""Energy deposited by traced rays, with absorption at each reflection on a resolved or tracked surface.""",
        meaning=DP_MSE_VOCAB["ray_tracing_heat_source"])
    prescribed_melt_pool_region = PermissibleValue(
        text="prescribed_melt_pool_region",
        description="""Region of the melt-pool shape (e.g. from a prior flow simulation) held at the melting temperature as a Dirichlet condition.""",
        meaning=DP_MSE_VOCAB["prescribed_melt_pool_region"])

    _defn = EnumDefinition(
        name="HeatSourceModelEnum",
        description="Models of the energy input in welding and AM simulations.",
    )

class ModelKindEnum(EnumDefinitionImpl):
    """
    Kinds of process and material simulation.
    """
    thermal_fe_simulation = PermissibleValue(
        text="thermal_fe_simulation",
        description="""Transient heat conduction by finite elements with an equivalent heat source; melt flow neglected.""",
        meaning=DP_MSE_VOCAB["thermal_fe_simulation"])
    thermomechanical_fe_simulation = PermissibleValue(
        text="thermomechanical_fe_simulation",
        description="Temperatures, stresses and distortion by finite elements, possibly with phase transformations.",
        meaning=DP_MSE_VOCAB["thermomechanical_fe_simulation"])
    melt_pool_flow_simulation = PermissibleValue(
        text="melt_pool_flow_simulation",
        description="Heat transfer and melt flow with a tracked free surface (ALE, volume of fluid or level set).",
        meaning=DP_MSE_VOCAB["melt_pool_flow_simulation"])
    discrete_element_simulation = PermissibleValue(
        text="discrete_element_simulation",
        description="Motion of individual particles with contact models (e.g. powder spreading, bulk flow).",
        meaning=DP_MSE_VOCAB["discrete_element_simulation"])
    cellular_automaton_simulation = PermissibleValue(
        text="cellular_automaton_simulation",
        description="Nucleation and growth of grains on a cell grid, driven by a temperature field.",
        meaning=DP_MSE_VOCAB["cellular_automaton_simulation"])
    phase_field_simulation = PermissibleValue(
        text="phase_field_simulation",
        description="Evolution of phases and precipitates from free-energy and mobility data.",
        meaning=DP_MSE_VOCAB["phase_field_simulation"])
    fft_micromechanics_simulation = PermissibleValue(
        text="fft_micromechanics_simulation",
        description="""Full-field elastic or elasto-plastic response of a microstructure, computed with an FFT-based solver.""",
        meaning=DP_MSE_VOCAB["fft_micromechanics_simulation"])
    inherent_strain_simulation = PermissibleValue(
        text="inherent_strain_simulation",
        description="""Part distortion and residual stress from layer-wise inherent strains obtained from detailed simulations.""",
        meaning=DP_MSE_VOCAB["inherent_strain_simulation"])

    _defn = EnumDefinition(
        name="ModelKindEnum",
        description="Kinds of process and material simulation.",
    )

class ModelStructureEnum(EnumDefinitionImpl):
    """
    Structures of identified process models.
    """
    fir_model = PermissibleValue(
        text="fir_model",
        description="Finite impulse response model; the output depends on past inputs only.",
        meaning=DP_MSE_VOCAB["fir_model"])
    arx_model = PermissibleValue(
        text="arx_model",
        description="Autoregressive model with exogenous input; the equation error is assumed to be white noise.",
        meaning=DP_MSE_VOCAB["arx_model"])
    output_error_model = PermissibleValue(
        text="output_error_model",
        description="""Model whose disturbance acts only on the measured output; includes adaptive IIR filters in output-error form.""",
        meaning=DP_MSE_VOCAB["output_error_model"])
    hammerstein_model = PermissibleValue(
        text="hammerstein_model",
        description="Static nonlinearity followed by a linear dynamic model.",
        meaning=DP_MSE_VOCAB["hammerstein_model"])
    state_space_model = PermissibleValue(
        text="state_space_model",
        description="Model in state-space form, continuous or discrete in time.",
        meaning=DP_MSE_VOCAB["state_space_model"])

    _defn = EnumDefinition(
        name="ModelStructureEnum",
        description="Structures of identified process models.",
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
                   model_uri=DP_MSE.started_at_time, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.ended_at_time = Slot(uri=PROV.endedAtTime, name="ended_at_time", curie=PROV.curie('endedAtTime'),
                   model_uri=DP_MSE.ended_at_time, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.precedes = Slot(uri=DP_MSE.precedes, name="precedes", curie=DP_MSE.curie('precedes'),
                   model_uri=DP_MSE.precedes, domain=None, range=Optional[Union[Union[str, ActivityId], list[Union[str, ActivityId]]]])

slots.used_machine = Slot(uri=PROV.wasAssociatedWith, name="used_machine", curie=PROV.curie('wasAssociatedWith'),
                   model_uri=DP_MSE.used_machine, domain=None, range=Optional[Union[Union[str, MachineId], list[Union[str, MachineId]]]])

slots.used_tool = Slot(uri=PROV.wasAssociatedWith, name="used_tool", curie=PROV.curie('wasAssociatedWith'),
                   model_uri=DP_MSE.used_tool, domain=None, range=Optional[Union[Union[str, ToolId], list[Union[str, ToolId]]]])

slots.uses_configuration = Slot(uri=DP_MSE.uses_configuration, name="uses_configuration", curie=DP_MSE.curie('uses_configuration'),
                   model_uri=DP_MSE.uses_configuration, domain=None, range=Optional[Union[dict[Union[str, DeviceConfigurationId], Union[dict, DeviceConfiguration]], list[Union[dict, DeviceConfiguration]]]])

slots.machine_condition = Slot(uri=DP_MSE.machine_condition, name="machine_condition", curie=DP_MSE.curie('machine_condition'),
                   model_uri=DP_MSE.machine_condition, domain=None, range=Optional[str])

slots.record_type = Slot(uri=DP_MSE.record_type, name="record_type", curie=DP_MSE.curie('record_type'),
                   model_uri=DP_MSE.record_type, domain=None, range=Optional[str])

slots.based_on = Slot(uri=PROV.wasDerivedFrom, name="based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.based_on, domain=None, range=Optional[str])

slots.previous_version = Slot(uri=PROV.wasRevisionOf, name="previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.previous_version, domain=None, range=Optional[str])

slots.template_version = Slot(uri=DCAT.version, name="template_version", curie=DCAT.curie('version'),
                   model_uri=DP_MSE.template_version, domain=None, range=Optional[str])

slots.template_status = Slot(uri=DP_MSE.template_status, name="template_status", curie=DP_MSE.curie('template_status'),
                   model_uri=DP_MSE.template_status, domain=None, range=Optional[Union[str, "TemplateStatusEnum"]])

slots.document_reference = Slot(uri=FOAF.page, name="document_reference", curie=FOAF.curie('page'),
                   model_uri=DP_MSE.document_reference, domain=None, range=Optional[Union[dict[Union[str, DocumentId], Union[dict, Document]], list[Union[dict, Document]]]])

slots.manufacturer = Slot(uri=SCHEMA.manufacturer, name="manufacturer", curie=SCHEMA.curie('manufacturer'),
                   model_uri=DP_MSE.manufacturer, domain=None, range=Optional[str])

slots.model_name = Slot(uri=SCHEMA.model, name="model_name", curie=SCHEMA.curie('model'),
                   model_uri=DP_MSE.model_name, domain=None, range=Optional[str])

slots.serial_number = Slot(uri=SCHEMA.serialNumber, name="serial_number", curie=SCHEMA.curie('serialNumber'),
                   model_uri=DP_MSE.serial_number, domain=None, range=Optional[str])

slots.located_in = Slot(uri=PROV.atLocation, name="located_in", curie=PROV.curie('atLocation'),
                   model_uri=DP_MSE.located_in, domain=None, range=Optional[Union[dict, Surrounding]])

slots.capable_of = Slot(uri=DP_MSE.capable_of, name="capable_of", curie=DP_MSE.curie('capable_of'),
                   model_uri=DP_MSE.capable_of, domain=None, range=Optional[Union[dict[Union[str, DefinedTermId], Union[dict, DefinedTerm]], list[Union[dict, DefinedTerm]]]])

slots.standard_configuration = Slot(uri=DP_MSE.standard_configuration, name="standard_configuration", curie=DP_MSE.curie('standard_configuration'),
                   model_uri=DP_MSE.standard_configuration, domain=None, range=Optional[Union[str, DeviceConfigurationId]])

slots.value_role = Slot(uri=DP_MSE.value_role, name="value_role", curie=DP_MSE.curie('value_role'),
                   model_uri=DP_MSE.value_role, domain=None, range=Optional[Union[str, "ValueRoleEnum"]])

slots.lower_bound = Slot(uri=DP_MSE.lower_bound, name="lower_bound", curie=DP_MSE.curie('lower_bound'),
                   model_uri=DP_MSE.lower_bound, domain=None, range=Optional[float])

slots.upper_bound = Slot(uri=DP_MSE.upper_bound, name="upper_bound", curie=DP_MSE.curie('upper_bound'),
                   model_uri=DP_MSE.upper_bound, domain=None, range=Optional[float])

slots.reported_value = Slot(uri=DP_MSE.reported_value, name="reported_value", curie=DP_MSE.curie('reported_value'),
                   model_uri=DP_MSE.reported_value, domain=None, range=Optional[str])

slots.uncertainty = Slot(uri=DP_MSE.uncertainty, name="uncertainty", curie=DP_MSE.curie('uncertainty'),
                   model_uri=DP_MSE.uncertainty, domain=None, range=Optional[float])

slots.number_of_values = Slot(uri=DP_MSE.number_of_values, name="number_of_values", curie=DP_MSE.curie('number_of_values'),
                   model_uri=DP_MSE.number_of_values, domain=None, range=Optional[int])

slots.statistic = Slot(uri=DP_MSE.statistic, name="statistic", curie=DP_MSE.curie('statistic'),
                   model_uri=DP_MSE.statistic, domain=None, range=Optional[Union[str, "StatisticEnum"]])

slots.derivation = Slot(uri=DP_MSE.derivation, name="derivation", curie=DP_MSE.curie('derivation'),
                   model_uri=DP_MSE.derivation, domain=None, range=Optional[Union[dict, Derivation]])

slots.firmware_version = Slot(uri=DP_MSE.firmware_version, name="firmware_version", curie=DP_MSE.curie('firmware_version'),
                   model_uri=DP_MSE.firmware_version, domain=None, range=Optional[str])

slots.is_consumable = Slot(uri=DP_MSE.is_consumable, name="is_consumable", curie=DP_MSE.curie('is_consumable'),
                   model_uri=DP_MSE.is_consumable, domain=None, range=Optional[Union[bool, Bool]])

slots.parameter_source = Slot(uri=DP_MSE.parameter_source, name="parameter_source", curie=DP_MSE.curie('parameter_source'),
                   model_uri=DP_MSE.parameter_source, domain=None, range=Optional[Union[str, "ParameterSourceEnum"]])

slots.parameter_source_reference = Slot(uri=DP_MSE.parameter_source_reference, name="parameter_source_reference", curie=DP_MSE.curie('parameter_source_reference'),
                   model_uri=DP_MSE.parameter_source_reference, domain=None, range=Optional[Union[dict, Document]])

slots.configures = Slot(uri=DP_MSE.configures, name="configures", curie=DP_MSE.curie('configures'),
                   model_uri=DP_MSE.configures, domain=None, range=Optional[Union[str, DeviceId]])

slots.configuration_file = Slot(uri=DP_MSE.configuration_file, name="configuration_file", curie=DP_MSE.curie('configuration_file'),
                   model_uri=DP_MSE.configuration_file, domain=None, range=Optional[Union[dict[Union[str, DocumentId], Union[dict, Document]], list[Union[dict, Document]]]])

slots.sampling_rate = Slot(uri=DP_MSE.sampling_rate, name="sampling_rate", curie=DP_MSE.curie('sampling_rate'),
                   model_uri=DP_MSE.sampling_rate, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.material_designation = Slot(uri=DP_MSE.material_designation, name="material_designation", curie=DP_MSE.curie('material_designation'),
                   model_uri=DP_MSE.material_designation, domain=None, range=Optional[str])

slots.lot_number = Slot(uri=DP_MSE.lot_number, name="lot_number", curie=DP_MSE.curie('lot_number'),
                   model_uri=DP_MSE.lot_number, domain=None, range=Optional[str])

slots.supplier = Slot(uri=DP_MSE.supplier, name="supplier", curie=DP_MSE.curie('supplier'),
                   model_uri=DP_MSE.supplier, domain=None, range=Optional[str])

slots.certificate = Slot(uri=DP_MSE.certificate, name="certificate", curie=DP_MSE.curie('certificate'),
                   model_uri=DP_MSE.certificate, domain=None, range=Optional[Union[dict, Document]])

slots.feedstock_form = Slot(uri=DP_MSE.feedstock_form, name="feedstock_form", curie=DP_MSE.curie('feedstock_form'),
                   model_uri=DP_MSE.feedstock_form, domain=None, range=Optional[Union[str, "FeedstockFormEnum"]])

slots.wire_diameter = Slot(uri=DP_MSE.wire_diameter, name="wire_diameter", curie=DP_MSE.curie('wire_diameter'),
                   model_uri=DP_MSE.wire_diameter, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.chemical_composition = Slot(uri=DP_MSE.chemical_composition, name="chemical_composition", curie=DP_MSE.curie('chemical_composition'),
                   model_uri=DP_MSE.chemical_composition, domain=None, range=Optional[Union[Union[dict, ChemicalComposition], list[Union[dict, ChemicalComposition]]]])

slots.delivery_condition = Slot(uri=DP_MSE.delivery_condition, name="delivery_condition", curie=DP_MSE.curie('delivery_condition'),
                   model_uri=DP_MSE.delivery_condition, domain=None, range=Optional[str])

slots.particle_size_range = Slot(uri=DP_MSE.particle_size_range, name="particle_size_range", curie=DP_MSE.curie('particle_size_range'),
                   model_uri=DP_MSE.particle_size_range, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.particle_size_d50 = Slot(uri=DP_MSE.particle_size_d50, name="particle_size_d50", curie=DP_MSE.curie('particle_size_d50'),
                   model_uri=DP_MSE.particle_size_d50, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.particle_size_method = Slot(uri=DP_MSE.particle_size_method, name="particle_size_method", curie=DP_MSE.curie('particle_size_method'),
                   model_uri=DP_MSE.particle_size_method, domain=None, range=Optional[Union[str, "ParticleSizeMethodEnum"]])

slots.particle_morphology = Slot(uri=DP_MSE.particle_morphology, name="particle_morphology", curie=DP_MSE.curie('particle_morphology'),
                   model_uri=DP_MSE.particle_morphology, domain=None, range=Optional[Union[str, "ParticleMorphologyEnum"]])

slots.production_route = Slot(uri=DP_MSE.production_route, name="production_route", curie=DP_MSE.curie('production_route'),
                   model_uri=DP_MSE.production_route, domain=None, range=Optional[Union[str, "ProductionRouteEnum"]])

slots.reuse_count = Slot(uri=DP_MSE.reuse_count, name="reuse_count", curie=DP_MSE.curie('reuse_count'),
                   model_uri=DP_MSE.reuse_count, domain=None, range=Optional[int])

slots.virgin_fraction = Slot(uri=DP_MSE.virgin_fraction, name="virgin_fraction", curie=DP_MSE.curie('virgin_fraction'),
                   model_uri=DP_MSE.virgin_fraction, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.derived_from = Slot(uri=PROV.wasDerivedFrom, name="derived_from", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.derived_from, domain=None, range=Optional[Union[str, EvaluatedEntityId]])

slots.made_of = Slot(uri=DP_MSE.made_of, name="made_of", curie=DP_MSE.curie('made_of'),
                   model_uri=DP_MSE.made_of, domain=None, range=Optional[Union[Union[str, MaterialId], list[Union[str, MaterialId]]]])

slots.integrated_sensor = Slot(uri=DP_MSE.integrated_sensor, name="integrated_sensor", curie=DP_MSE.curie('integrated_sensor'),
                   model_uri=DP_MSE.integrated_sensor, domain=None, range=Optional[Union[dict, IntegratedSensor]])

slots.workpiece_frame = Slot(uri=DP_MSE.workpiece_frame, name="workpiece_frame", curie=DP_MSE.curie('workpiece_frame'),
                   model_uri=DP_MSE.workpiece_frame, domain=None, range=Optional[Union[dict, WorkpieceFrame]])

slots.build_orientation_angle = Slot(uri=DP_MSE.build_orientation_angle, name="build_orientation_angle", curie=DP_MSE.curie('build_orientation_angle'),
                   model_uri=DP_MSE.build_orientation_angle, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.build_plate_position = Slot(uri=DP_MSE.build_plate_position, name="build_plate_position", curie=DP_MSE.curie('build_plate_position'),
                   model_uri=DP_MSE.build_plate_position, domain=None, range=Optional[str])

slots.condition_designation = Slot(uri=DP_MSE.condition_designation, name="condition_designation", curie=DP_MSE.curie('condition_designation'),
                   model_uri=DP_MSE.condition_designation, domain=None, range=Optional[Union[dict, DefinedTerm]])

slots.material_origin = Slot(uri=DP_MSE.material_origin, name="material_origin", curie=DP_MSE.curie('material_origin'),
                   model_uri=DP_MSE.material_origin, domain=None, range=Optional[Union[str, "MaterialOriginEnum"]])

slots.joining_zones = Slot(uri=DP_MSE.joining_zones, name="joining_zones", curie=DP_MSE.curie('joining_zones'),
                   model_uri=DP_MSE.joining_zones, domain=None, range=Optional[Union[Union[dict, JoiningZone], list[Union[dict, JoiningZone]]]])

slots.cellular_architecture = Slot(uri=DP_MSE.cellular_architecture, name="cellular_architecture", curie=DP_MSE.curie('cellular_architecture'),
                   model_uri=DP_MSE.cellular_architecture, domain=None, range=Optional[Union[dict, CellularArchitecture]])

slots.extraction_location = Slot(uri=DP_MSE.extraction_location, name="extraction_location", curie=DP_MSE.curie('extraction_location'),
                   model_uri=DP_MSE.extraction_location, domain=None, range=Optional[Union[dict, LocationInPart]])

slots.specimen_orientation = Slot(uri=DP_MSE.specimen_orientation, name="specimen_orientation", curie=DP_MSE.curie('specimen_orientation'),
                   model_uri=DP_MSE.specimen_orientation, domain=None, range=Optional[Union[str, "SpecimenOrientationEnum"]])

slots.surface_condition = Slot(uri=DP_MSE.surface_condition, name="surface_condition", curie=DP_MSE.curie('surface_condition'),
                   model_uri=DP_MSE.surface_condition, domain=None, range=Optional[Union[str, "SurfaceConditionEnum"]])

slots.specimen_geometry = Slot(uri=DP_MSE.specimen_geometry, name="specimen_geometry", curie=DP_MSE.curie('specimen_geometry'),
                   model_uri=DP_MSE.specimen_geometry, domain=None, range=Optional[str])

slots.orientation_angle = Slot(uri=DP_MSE.orientation_angle, name="orientation_angle", curie=DP_MSE.curie('orientation_angle'),
                   model_uri=DP_MSE.orientation_angle, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.section_plane = Slot(uri=DP_MSE.section_plane, name="section_plane", curie=DP_MSE.curie('section_plane'),
                   model_uri=DP_MSE.section_plane, domain=None, range=Optional[Union[str, "SectionPlaneEnum"]])

slots.specimen_size_class = Slot(uri=DP_MSE.specimen_size_class, name="specimen_size_class", curie=DP_MSE.curie('specimen_size_class'),
                   model_uri=DP_MSE.specimen_size_class, domain=None, range=Optional[Union[str, "SpecimenSizeClassEnum"]])

slots.specimen_standard = Slot(uri=DP_MSE.specimen_standard, name="specimen_standard", curie=DP_MSE.curie('specimen_standard'),
                   model_uri=DP_MSE.specimen_standard, domain=None, range=Optional[Union[dict, Standard]])

slots.measured_cross_section = Slot(uri=DP_MSE.measured_cross_section, name="measured_cross_section", curie=DP_MSE.curie('measured_cross_section'),
                   model_uri=DP_MSE.measured_cross_section, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.replicate_group = Slot(uri=DP_MSE.replicate_group, name="replicate_group", curie=DP_MSE.curie('replicate_group'),
                   model_uri=DP_MSE.replicate_group, domain=None, range=Optional[str])

slots.selection_rule = Slot(uri=DP_MSE.selection_rule, name="selection_rule", curie=DP_MSE.curie('selection_rule'),
                   model_uri=DP_MSE.selection_rule, domain=None, range=Optional[str])

slots.region_label = Slot(uri=DP_MSE.region_label, name="region_label", curie=DP_MSE.curie('region_label'),
                   model_uri=DP_MSE.region_label, domain=None, range=Optional[str])

slots.height_above_substrate = Slot(uri=DP_MSE.height_above_substrate, name="height_above_substrate", curie=DP_MSE.curie('height_above_substrate'),
                   model_uri=DP_MSE.height_above_substrate, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.position_along_path = Slot(uri=DP_MSE.position_along_path, name="position_along_path", curie=DP_MSE.curie('position_along_path'),
                   model_uri=DP_MSE.position_along_path, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.distance_from_side = Slot(uri=DP_MSE.distance_from_side, name="distance_from_side", curie=DP_MSE.curie('distance_from_side'),
                   model_uri=DP_MSE.distance_from_side, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.layer_range = Slot(uri=DP_MSE.layer_range, name="layer_range", curie=DP_MSE.curie('layer_range'),
                   model_uri=DP_MSE.layer_range, domain=None, range=Optional[str])

slots.zone_class = Slot(uri=DP_MSE.zone_class, name="zone_class", curie=DP_MSE.curie('zone_class'),
                   model_uri=DP_MSE.zone_class, domain=None, range=Optional[Union[str, "ZoneClassEnum"]])

slots.material_zone_label = Slot(uri=DP_MSE.material_zone_label, name="material_zone_label", curie=DP_MSE.curie('material_zone_label'),
                   model_uri=DP_MSE.material_zone_label, domain=None, range=Optional[str])

slots.microstructural_zone = Slot(uri=DP_MSE.microstructural_zone, name="microstructural_zone", curie=DP_MSE.curie('microstructural_zone'),
                   model_uri=DP_MSE.microstructural_zone, domain=None, range=Optional[Union[str, "MicrostructuralZoneEnum"]])

slots.used_material = Slot(uri=PROV.used, name="used_material", curie=PROV.curie('used'),
                   model_uri=DP_MSE.used_material, domain=None, range=Optional[Union[Union[str, MaterialId], list[Union[str, MaterialId]]]])

slots.used_workpiece = Slot(uri=PROV.used, name="used_workpiece", curie=PROV.curie('used'),
                   model_uri=DP_MSE.used_workpiece, domain=None, range=Optional[Union[Union[str, EvaluatedEntityId], list[Union[str, EvaluatedEntityId]]]])

slots.generated_item = Slot(uri=PROV.generated, name="generated_item", curie=PROV.curie('generated'),
                   model_uri=DP_MSE.generated_item, domain=None, range=Optional[Union[Union[str, EvaluatedEntityId], list[Union[str, EvaluatedEntityId]]]])

slots.part_of_design = Slot(uri=DP_MSE.part_of_design, name="part_of_design", curie=DP_MSE.curie('part_of_design'),
                   model_uri=DP_MSE.part_of_design, domain=None, range=Optional[Union[str, ExperimentalDesignId]])

slots.design_point = Slot(uri=DP_MSE.design_point, name="design_point", curie=DP_MSE.curie('design_point'),
                   model_uri=DP_MSE.design_point, domain=None, range=Optional[str])

slots.investigated_property = Slot(uri=DP_MSE.investigated_property, name="investigated_property", curie=DP_MSE.curie('investigated_property'),
                   model_uri=DP_MSE.investigated_property, domain=None, range=Optional[Union[dict[Union[str, DefinedTermId], Union[dict, DefinedTerm]], list[Union[dict, DefinedTerm]]]])

slots.machines = Slot(uri=DP_MSE.machines, name="machines", curie=DP_MSE.curie('machines'),
                   model_uri=DP_MSE.machines, domain=None, range=Optional[Union[dict[Union[str, MachineId], Union[dict, Machine]], list[Union[dict, Machine]]]])

slots.tools = Slot(uri=DP_MSE.tools, name="tools", curie=DP_MSE.curie('tools'),
                   model_uri=DP_MSE.tools, domain=None, range=Optional[Union[dict[Union[str, ToolId], Union[dict, Tool]], list[Union[dict, Tool]]]])

slots.materials = Slot(uri=DP_MSE.materials, name="materials", curie=DP_MSE.curie('materials'),
                   model_uri=DP_MSE.materials, domain=None, range=Optional[Union[dict[Union[str, MaterialId], Union[dict, Material]], list[Union[dict, Material]]]])

slots.procedures = Slot(uri=DP_MSE.procedures, name="procedures", curie=DP_MSE.curie('procedures'),
                   model_uri=DP_MSE.procedures, domain=None, range=Optional[Union[dict[Union[str, ProcedureId], Union[dict, Procedure]], list[Union[dict, Procedure]]]])

slots.device_configurations = Slot(uri=DP_MSE.device_configurations, name="device_configurations", curie=DP_MSE.curie('device_configurations'),
                   model_uri=DP_MSE.device_configurations, domain=None, range=Optional[Union[dict[Union[str, DeviceConfigurationId], Union[dict, DeviceConfiguration]], list[Union[dict, DeviceConfiguration]]]])

slots.workpieces = Slot(uri=DP_MSE.workpieces, name="workpieces", curie=DP_MSE.curie('workpieces'),
                   model_uri=DP_MSE.workpieces, domain=None, range=Optional[Union[dict[Union[str, WorkpieceId], Union[dict, Workpiece]], list[Union[dict, Workpiece]]]])

slots.specimens = Slot(uri=DP_MSE.specimens, name="specimens", curie=DP_MSE.curie('specimens'),
                   model_uri=DP_MSE.specimens, domain=None, range=Optional[Union[dict[Union[str, SpecimenId], Union[dict, Specimen]], list[Union[dict, Specimen]]]])

slots.process_steps = Slot(uri=DP_MSE.process_steps, name="process_steps", curie=DP_MSE.curie('process_steps'),
                   model_uri=DP_MSE.process_steps, domain=None, range=Optional[Union[dict[Union[str, ManufacturingProcessId], Union[dict, ManufacturingProcess]], list[Union[dict, ManufacturingProcess]]]])

slots.experimental_designs = Slot(uri=DP_MSE.experimental_designs, name="experimental_designs", curie=DP_MSE.curie('experimental_designs'),
                   model_uri=DP_MSE.experimental_designs, domain=None, range=Optional[Union[dict[Union[str, ExperimentalDesignId], Union[dict, ExperimentalDesign]], list[Union[dict, ExperimentalDesign]]]])

slots.derivation_method = Slot(uri=DP_MSE.derivation_method, name="derivation_method", curie=DP_MSE.curie('derivation_method'),
                   model_uri=DP_MSE.derivation_method, domain=None, range=Optional[Union[dict, DefinedTerm]])

slots.validation_reference = Slot(uri=DP_MSE.validation_reference, name="validation_reference", curie=DP_MSE.curie('validation_reference'),
                   model_uri=DP_MSE.validation_reference, domain=None, range=Optional[str])

slots.derivation_input = Slot(uri=DP_MSE.derivation_input, name="derivation_input", curie=DP_MSE.curie('derivation_input'),
                   model_uri=DP_MSE.derivation_input, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.assumed_constant = Slot(uri=DP_MSE.assumed_constant, name="assumed_constant", curie=DP_MSE.curie('assumed_constant'),
                   model_uri=DP_MSE.assumed_constant, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.dataset_fusion = Slot(uri=DP_MSE.dataset_fusion, name="dataset_fusion", curie=DP_MSE.curie('dataset_fusion'),
                   model_uri=DP_MSE.dataset_fusion, domain=None, range=Optional[Union[dict, DatasetFusion]])

slots.element = Slot(uri=DP_MSE.element, name="element", curie=DP_MSE.curie('element'),
                   model_uri=DP_MSE.element, domain=None, range=Optional[Union[str, "ChemicalElementEnum"]])

slots.fraction = Slot(uri=DP_MSE.fraction, name="fraction", curie=DP_MSE.curie('fraction'),
                   model_uri=DP_MSE.fraction, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.composition_basis = Slot(uri=DP_MSE.composition_basis, name="composition_basis", curie=DP_MSE.curie('composition_basis'),
                   model_uri=DP_MSE.composition_basis, domain=None, range=Optional[Union[str, "CompositionBasisEnum"]])

slots.fraction_qualifier = Slot(uri=DP_MSE.fraction_qualifier, name="fraction_qualifier", curie=DP_MSE.curie('fraction_qualifier'),
                   model_uri=DP_MSE.fraction_qualifier, domain=None, range=Optional[Union[str, "FractionQualifierEnum"]])

slots.composition_source = Slot(uri=DP_MSE.composition_source, name="composition_source", curie=DP_MSE.curie('composition_source'),
                   model_uri=DP_MSE.composition_source, domain=None, range=Optional[Union[str, "CompositionSourceEnum"]])

slots.compound_formula = Slot(uri=DP_MSE.compound_formula, name="compound_formula", curie=DP_MSE.curie('compound_formula'),
                   model_uri=DP_MSE.compound_formula, domain=None, range=Optional[str])

slots.event_type = Slot(uri=DP_MSE.event_type, name="event_type", curie=DP_MSE.curie('event_type'),
                   model_uri=DP_MSE.event_type, domain=None, range=Optional[Union[str, "EventTypeEnum"]])

slots.event_time = Slot(uri=DP_MSE.event_time, name="event_time", curie=DP_MSE.curie('event_time'),
                   model_uri=DP_MSE.event_time, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.at_layer = Slot(uri=DP_MSE.at_layer, name="at_layer", curie=DP_MSE.curie('at_layer'),
                   model_uri=DP_MSE.at_layer, domain=None, range=Optional[int])

slots.at_position = Slot(uri=DP_MSE.at_position, name="at_position", curie=DP_MSE.curie('at_position'),
                   model_uri=DP_MSE.at_position, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.affected_setting = Slot(uri=DP_MSE.affected_setting, name="affected_setting", curie=DP_MSE.curie('affected_setting'),
                   model_uri=DP_MSE.affected_setting, domain=None, range=Optional[str])

slots.fixturing = Slot(uri=DP_MSE.fixturing, name="fixturing", curie=DP_MSE.curie('fixturing'),
                   model_uri=DP_MSE.fixturing, domain=None, range=Optional[str])

slots.unit_cell_type = Slot(uri=DP_MSE.unit_cell_type, name="unit_cell_type", curie=DP_MSE.curie('unit_cell_type'),
                   model_uri=DP_MSE.unit_cell_type, domain=None, range=Optional[Union[str, "UnitCellTypeEnum"]])

slots.unit_cell_size = Slot(uri=DP_MSE.unit_cell_size, name="unit_cell_size", curie=DP_MSE.curie('unit_cell_size'),
                   model_uri=DP_MSE.unit_cell_size, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.design_volume_fraction = Slot(uri=DP_MSE.design_volume_fraction, name="design_volume_fraction", curie=DP_MSE.curie('design_volume_fraction'),
                   model_uri=DP_MSE.design_volume_fraction, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.nominal_strut_thickness = Slot(uri=DP_MSE.nominal_strut_thickness, name="nominal_strut_thickness", curie=DP_MSE.curie('nominal_strut_thickness'),
                   model_uri=DP_MSE.nominal_strut_thickness, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.nominal_pore_size = Slot(uri=DP_MSE.nominal_pore_size, name="nominal_pore_size", curie=DP_MSE.curie('nominal_pore_size'),
                   model_uri=DP_MSE.nominal_pore_size, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.cell_tessellation = Slot(uri=DP_MSE.cell_tessellation, name="cell_tessellation", curie=DP_MSE.curie('cell_tessellation'),
                   model_uri=DP_MSE.cell_tessellation, domain=None, range=Optional[Union[str, "TessellationEnum"]])

slots.skin_thickness = Slot(uri=DP_MSE.skin_thickness, name="skin_thickness", curie=DP_MSE.curie('skin_thickness'),
                   model_uri=DP_MSE.skin_thickness, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.relative_density_gradient = Slot(uri=DP_MSE.relative_density_gradient, name="relative_density_gradient", curie=DP_MSE.curie('relative_density_gradient'),
                   model_uri=DP_MSE.relative_density_gradient, domain=None, range=Optional[Union[dict, Document]])

slots.architecture_design_software = Slot(uri=DP_MSE.architecture_design_software, name="architecture_design_software", curie=DP_MSE.curie('architecture_design_software'),
                   model_uri=DP_MSE.architecture_design_software, domain=None, range=Optional[str])

slots.accelerating_voltage = Slot(uri=DP_MSE.accelerating_voltage, name="accelerating_voltage", curie=DP_MSE.curie('accelerating_voltage'),
                   model_uri=DP_MSE.accelerating_voltage, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.joined_materials = Slot(uri=DP_MSE.joined_materials, name="joined_materials", curie=DP_MSE.curie('joined_materials'),
                   model_uri=DP_MSE.joined_materials, domain=None, range=Optional[Union[Union[str, MaterialId], list[Union[str, MaterialId]]]])

slots.joining_method = Slot(uri=DP_MSE.joining_method, name="joining_method", curie=DP_MSE.curie('joining_method'),
                   model_uri=DP_MSE.joining_method, domain=None, range=Optional[Union[str, "JoiningMethodEnum"]])

slots.bond_type = Slot(uri=DP_MSE.bond_type, name="bond_type", curie=DP_MSE.curie('bond_type'),
                   model_uri=DP_MSE.bond_type, domain=None, range=Optional[Union[str, "BondTypeEnum"]])

slots.zone_location = Slot(uri=DP_MSE.zone_location, name="zone_location", curie=DP_MSE.curie('zone_location'),
                   model_uri=DP_MSE.zone_location, domain=None, range=Optional[Union[dict, LocationInPart]])

slots.functional_region_materials = Slot(uri=DP_MSE.functional_region_materials, name="functional_region_materials", curie=DP_MSE.curie('functional_region_materials'),
                   model_uri=DP_MSE.functional_region_materials, domain=None, range=Optional[str])

slots.lubricant_designation = Slot(uri=DP_MSE.lubricant_designation, name="lubricant_designation", curie=DP_MSE.curie('lubricant_designation'),
                   model_uri=DP_MSE.lubricant_designation, domain=None, range=Optional[str])

slots.viscosity_grade = Slot(uri=DP_MSE.viscosity_grade, name="viscosity_grade", curie=DP_MSE.curie('viscosity_grade'),
                   model_uri=DP_MSE.viscosity_grade, domain=None, range=Optional[str])

slots.base_oil = Slot(uri=DP_MSE.base_oil, name="base_oil", curie=DP_MSE.curie('base_oil'),
                   model_uri=DP_MSE.base_oil, domain=None, range=Optional[Union[str, "BaseOilEnum"]])

slots.kinematic_viscosity = Slot(uri=DP_MSE.kinematic_viscosity, name="kinematic_viscosity", curie=DP_MSE.curie('kinematic_viscosity'),
                   model_uri=DP_MSE.kinematic_viscosity, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.lubricant_density = Slot(uri=DP_MSE.lubricant_density, name="lubricant_density", curie=DP_MSE.curie('lubricant_density'),
                   model_uri=DP_MSE.lubricant_density, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.build_direction = Slot(uri=DP_MSE.build_direction, name="build_direction", curie=DP_MSE.curie('build_direction'),
                   model_uri=DP_MSE.build_direction, domain=None, range=Optional[Union[str, "AxisEnum"]])

slots.travel_direction = Slot(uri=DP_MSE.travel_direction, name="travel_direction", curie=DP_MSE.curie('travel_direction'),
                   model_uri=DP_MSE.travel_direction, domain=None, range=Optional[Union[str, "AxisEnum"]])

slots.step_over_direction = Slot(uri=DP_MSE.step_over_direction, name="step_over_direction", curie=DP_MSE.curie('step_over_direction'),
                   model_uri=DP_MSE.step_over_direction, domain=None, range=Optional[Union[str, "AxisEnum"]])

slots.frame_origin = Slot(uri=DP_MSE.frame_origin, name="frame_origin", curie=DP_MSE.curie('frame_origin'),
                   model_uri=DP_MSE.frame_origin, domain=None, range=Optional[str])

slots.frame_definition_method = Slot(uri=DP_MSE.frame_definition_method, name="frame_definition_method", curie=DP_MSE.curie('frame_definition_method'),
                   model_uri=DP_MSE.frame_definition_method, domain=None, range=Optional[Union[str, "FrameMethodEnum"]])

slots.integration_route = Slot(uri=DP_MSE.integration_route, name="integration_route", curie=DP_MSE.curie('integration_route'),
                   model_uri=DP_MSE.integration_route, domain=None, range=Optional[Union[dict, DefinedTerm]])

slots.integrated_during = Slot(uri=DP_MSE.integrated_during, name="integrated_during", curie=DP_MSE.curie('integrated_during'),
                   model_uri=DP_MSE.integrated_during, domain=None, range=Optional[Union[str, ActivityId]])

slots.sensor_location = Slot(uri=DP_MSE.sensor_location, name="sensor_location", curie=DP_MSE.curie('sensor_location'),
                   model_uri=DP_MSE.sensor_location, domain=None, range=Optional[Union[dict, LocationInPart]])

slots.insulation_and_connection = Slot(uri=DP_MSE.insulation_and_connection, name="insulation_and_connection", curie=DP_MSE.curie('insulation_and_connection'),
                   model_uri=DP_MSE.insulation_and_connection, domain=None, range=Optional[str])

slots.characteristics_before_integration = Slot(uri=DP_MSE.characteristics_before_integration, name="characteristics_before_integration", curie=DP_MSE.curie('characteristics_before_integration'),
                   model_uri=DP_MSE.characteristics_before_integration, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.characteristics_after_integration = Slot(uri=DP_MSE.characteristics_after_integration, name="characteristics_after_integration", curie=DP_MSE.curie('characteristics_after_integration'),
                   model_uri=DP_MSE.characteristics_after_integration, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.settling_cycles = Slot(uri=DP_MSE.settling_cycles, name="settling_cycles", curie=DP_MSE.curie('settling_cycles'),
                   model_uri=DP_MSE.settling_cycles, domain=None, range=Optional[int])

slots.design_type = Slot(uri=DP_MSE.design_type, name="design_type", curie=DP_MSE.curie('design_type'),
                   model_uri=DP_MSE.design_type, domain=None, range=Optional[Union[str, "DesignTypeEnum"]])

slots.design_factors = Slot(uri=DP_MSE.design_factors, name="design_factors", curie=DP_MSE.curie('design_factors'),
                   model_uri=DP_MSE.design_factors, domain=None, range=Optional[Union[Union[dict, DesignFactor], list[Union[dict, DesignFactor]]]])

slots.design_responses = Slot(uri=DP_MSE.design_responses, name="design_responses", curie=DP_MSE.curie('design_responses'),
                   model_uri=DP_MSE.design_responses, domain=None, range=Optional[Union[dict[Union[str, DefinedTermId], Union[dict, DefinedTerm]], list[Union[dict, DefinedTerm]]]])

slots.number_of_runs = Slot(uri=DP_MSE.number_of_runs, name="number_of_runs", curie=DP_MSE.curie('number_of_runs'),
                   model_uri=DP_MSE.number_of_runs, domain=None, range=Optional[int])

slots.number_of_replicates = Slot(uri=DP_MSE.number_of_replicates, name="number_of_replicates", curie=DP_MSE.curie('number_of_replicates'),
                   model_uri=DP_MSE.number_of_replicates, domain=None, range=Optional[int])

slots.acceptance_criterion = Slot(uri=DP_MSE.acceptance_criterion, name="acceptance_criterion", curie=DP_MSE.curie('acceptance_criterion'),
                   model_uri=DP_MSE.acceptance_criterion, domain=None, range=Optional[str])

slots.process_window = Slot(uri=DP_MSE.process_window, name="process_window", curie=DP_MSE.curie('process_window'),
                   model_uri=DP_MSE.process_window, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.emissivity = Slot(uri=DP_MSE.emissivity, name="emissivity", curie=DP_MSE.curie('emissivity'),
                   model_uri=DP_MSE.emissivity, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.calibration_date = Slot(uri=DP_MSE.calibration_date, name="calibration_date", curie=DP_MSE.curie('calibration_date'),
                   model_uri=DP_MSE.calibration_date, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.calibration_method = Slot(uri=DP_MSE.calibration_method, name="calibration_method", curie=DP_MSE.curie('calibration_method'),
                   model_uri=DP_MSE.calibration_method, domain=None, range=Optional[str])

slots.calibration_reference = Slot(uri=DP_MSE.calibration_reference, name="calibration_reference", curie=DP_MSE.curie('calibration_reference'),
                   model_uri=DP_MSE.calibration_reference, domain=None, range=Optional[Union[dict, Document]])

slots.calibration_accuracy = Slot(uri=DP_MSE.calibration_accuracy, name="calibration_accuracy", curie=DP_MSE.curie('calibration_accuracy'),
                   model_uri=DP_MSE.calibration_accuracy, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.topography_calibration = Slot(uri=DP_MSE.topography_calibration, name="topography_calibration", curie=DP_MSE.curie('topography_calibration'),
                   model_uri=DP_MSE.topography_calibration, domain=None, range=Optional[Union[dict, TopographyCalibration]])

slots.material_measure = Slot(uri=DP_MSE.material_measure, name="material_measure", curie=DP_MSE.curie('material_measure'),
                   model_uri=DP_MSE.material_measure, domain=None, range=Optional[str])

slots.metrological_characteristics = Slot(uri=DP_MSE.metrological_characteristics, name="metrological_characteristics", curie=DP_MSE.curie('metrological_characteristics'),
                   model_uri=DP_MSE.metrological_characteristics, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.source_datasets = Slot(uri=DP_MSE.source_datasets, name="source_datasets", curie=DP_MSE.curie('source_datasets'),
                   model_uri=DP_MSE.source_datasets, domain=None, range=Optional[Union[Union[str, DatasetId], list[Union[str, DatasetId]]]])

slots.fusion_kind = Slot(uri=DP_MSE.fusion_kind, name="fusion_kind", curie=DP_MSE.curie('fusion_kind'),
                   model_uri=DP_MSE.fusion_kind, domain=None, range=Optional[str])

slots.registration_procedure = Slot(uri=DP_MSE.registration_procedure, name="registration_procedure", curie=DP_MSE.curie('registration_procedure'),
                   model_uri=DP_MSE.registration_procedure, domain=None, range=Optional[str])

slots.registration_residual = Slot(uri=DP_MSE.registration_residual, name="registration_residual", curie=DP_MSE.curie('registration_residual'),
                   model_uri=DP_MSE.registration_residual, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.overlap_rule = Slot(uri=DP_MSE.overlap_rule, name="overlap_rule", curie=DP_MSE.curie('overlap_rule'),
                   model_uri=DP_MSE.overlap_rule, domain=None, range=Optional[str])

slots.factor_setting = Slot(uri=DP_MSE.factor_setting, name="factor_setting", curie=DP_MSE.curie('factor_setting'),
                   model_uri=DP_MSE.factor_setting, domain=None, range=Optional[str])

slots.factor_levels = Slot(uri=DP_MSE.factor_levels, name="factor_levels", curie=DP_MSE.curie('factor_levels'),
                   model_uri=DP_MSE.factor_levels, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.factor_level_labels = Slot(uri=DP_MSE.factor_level_labels, name="factor_level_labels", curie=DP_MSE.curie('factor_level_labels'),
                   model_uri=DP_MSE.factor_level_labels, domain=None, range=Optional[Union[str, list[str]]])

slots.build_job_layout = Slot(uri=DP_MSE.build_job_layout, name="build_job_layout", curie=DP_MSE.curie('build_job_layout'),
                   model_uri=DP_MSE.build_job_layout, domain=None, range=Optional[Union[str, "BuildJobLayoutEnum"]])

slots.deposition_time = Slot(uri=DP_MSE.deposition_time, name="deposition_time", curie=DP_MSE.curie('deposition_time'),
                   model_uri=DP_MSE.deposition_time, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.total_build_time = Slot(uri=DP_MSE.total_build_time, name="total_build_time", curie=DP_MSE.curie('total_build_time'),
                   model_uri=DP_MSE.total_build_time, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.process_events = Slot(uri=DP_MSE.process_events, name="process_events", curie=DP_MSE.curie('process_events'),
                   model_uri=DP_MSE.process_events, domain=None, range=Optional[Union[Union[dict, ProcessEvent], list[Union[dict, ProcessEvent]]]])

slots.deposition_efficiency = Slot(uri=DP_MSE.deposition_efficiency, name="deposition_efficiency", curie=DP_MSE.curie('deposition_efficiency'),
                   model_uri=DP_MSE.deposition_efficiency, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.ambient_temperature = Slot(uri=DP_MSE.ambient_temperature, name="ambient_temperature", curie=DP_MSE.curie('ambient_temperature'),
                   model_uri=DP_MSE.ambient_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.ambient_humidity = Slot(uri=DP_MSE.ambient_humidity, name="ambient_humidity", curie=DP_MSE.curie('ambient_humidity'),
                   model_uri=DP_MSE.ambient_humidity, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.deposition_process_type = Slot(uri=DP_MSE.deposition_process_type, name="deposition_process_type", curie=DP_MSE.curie('deposition_process_type'),
                   model_uri=DP_MSE.deposition_process_type, domain=None, range=Optional[Union[dict, DefinedTerm]])

slots.material_feeds = Slot(uri=DP_MSE.material_feeds, name="material_feeds", curie=DP_MSE.curie('material_feeds'),
                   model_uri=DP_MSE.material_feeds, domain=None, range=Optional[Union[Union[dict, MaterialFeed], list[Union[dict, MaterialFeed]]]])

slots.layer_schedule = Slot(uri=DP_MSE.layer_schedule, name="layer_schedule", curie=DP_MSE.curie('layer_schedule'),
                   model_uri=DP_MSE.layer_schedule, domain=None, range=Optional[Union[Union[dict, LayerBlock], list[Union[dict, LayerBlock]]]])

slots.control_mode = Slot(uri=DP_MSE.control_mode, name="control_mode", curie=DP_MSE.curie('control_mode'),
                   model_uri=DP_MSE.control_mode, domain=None, range=Optional[Union[str, "ControlModeEnum"]])

slots.controlled_variable = Slot(uri=DP_MSE.controlled_variable, name="controlled_variable", curie=DP_MSE.curie('controlled_variable'),
                   model_uri=DP_MSE.controlled_variable, domain=None, range=Optional[Union[dict, DefinedTerm]])

slots.manipulated_variable = Slot(uri=DP_MSE.manipulated_variable, name="manipulated_variable", curie=DP_MSE.curie('manipulated_variable'),
                   model_uri=DP_MSE.manipulated_variable, domain=None, range=Optional[Union[dict, DefinedTerm]])

slots.controller_parameters = Slot(uri=DP_MSE.controller_parameters, name="controller_parameters", curie=DP_MSE.curie('controller_parameters'),
                   model_uri=DP_MSE.controller_parameters, domain=None, range=Optional[Union[dict, Document]])

slots.controller_structure = Slot(uri=DP_MSE.controller_structure, name="controller_structure", curie=DP_MSE.curie('controller_structure'),
                   model_uri=DP_MSE.controller_structure, domain=None, range=Optional[Union[dict, DefinedTerm]])

slots.control_sampling_time = Slot(uri=DP_MSE.control_sampling_time, name="control_sampling_time", curie=DP_MSE.curie('control_sampling_time'),
                   model_uri=DP_MSE.control_sampling_time, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.substrate_preparation = Slot(uri=DP_MSE.substrate_preparation, name="substrate_preparation", curie=DP_MSE.curie('substrate_preparation'),
                   model_uri=DP_MSE.substrate_preparation, domain=None, range=Optional[Union[str, list[str]]])

slots.reference_trajectory = Slot(uri=DP_MSE.reference_trajectory, name="reference_trajectory", curie=DP_MSE.curie('reference_trajectory'),
                   model_uri=DP_MSE.reference_trajectory, domain=None, range=Optional[Union[dict, Document]])

slots.hybrid_build_schedule = Slot(uri=DP_MSE.hybrid_build_schedule, name="hybrid_build_schedule", curie=DP_MSE.curie('hybrid_build_schedule'),
                   model_uri=DP_MSE.hybrid_build_schedule, domain=None, range=Optional[Union[dict, HybridBuildSchedule]])

slots.travel_speed = Slot(uri=DP_MSE.travel_speed, name="travel_speed", curie=DP_MSE.curie('travel_speed'),
                   model_uri=DP_MSE.travel_speed, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.deposition_strategy = Slot(uri=DP_MSE.deposition_strategy, name="deposition_strategy", curie=DP_MSE.curie('deposition_strategy'),
                   model_uri=DP_MSE.deposition_strategy, domain=None, range=Optional[Union[str, "DepositionStrategyEnum"]])

slots.programmed_layer_height = Slot(uri=DP_MSE.programmed_layer_height, name="programmed_layer_height", curie=DP_MSE.curie('programmed_layer_height'),
                   model_uri=DP_MSE.programmed_layer_height, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.number_of_layers = Slot(uri=DP_MSE.number_of_layers, name="number_of_layers", curie=DP_MSE.curie('number_of_layers'),
                   model_uri=DP_MSE.number_of_layers, domain=None, range=Optional[int])

slots.toolpath_program = Slot(uri=DP_MSE.toolpath_program, name="toolpath_program", curie=DP_MSE.curie('toolpath_program'),
                   model_uri=DP_MSE.toolpath_program, domain=None, range=Optional[Union[dict, Document]])

slots.layer_rotation_angle = Slot(uri=DP_MSE.layer_rotation_angle, name="layer_rotation_angle", curie=DP_MSE.curie('layer_rotation_angle'),
                   model_uri=DP_MSE.layer_rotation_angle, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.start_point_rule = Slot(uri=DP_MSE.start_point_rule, name="start_point_rule", curie=DP_MSE.curie('start_point_rule'),
                   model_uri=DP_MSE.start_point_rule, domain=None, range=Optional[str])

slots.oscillation_amplitude = Slot(uri=DP_MSE.oscillation_amplitude, name="oscillation_amplitude", curie=DP_MSE.curie('oscillation_amplitude'),
                   model_uri=DP_MSE.oscillation_amplitude, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.oscillation_frequency = Slot(uri=DP_MSE.oscillation_frequency, name="oscillation_frequency", curie=DP_MSE.curie('oscillation_frequency'),
                   model_uri=DP_MSE.oscillation_frequency, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.hatch_distance = Slot(uri=DP_MSE.hatch_distance, name="hatch_distance", curie=DP_MSE.curie('hatch_distance'),
                   model_uri=DP_MSE.hatch_distance, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.track_overlap = Slot(uri=DP_MSE.track_overlap, name="track_overlap", curie=DP_MSE.curie('track_overlap'),
                   model_uri=DP_MSE.track_overlap, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.slicing_method = Slot(uri=DP_MSE.slicing_method, name="slicing_method", curie=DP_MSE.curie('slicing_method'),
                   model_uri=DP_MSE.slicing_method, domain=None, range=Optional[Union[dict, DefinedTerm]])

slots.torch_angle = Slot(uri=DP_MSE.torch_angle, name="torch_angle", curie=DP_MSE.curie('torch_angle'),
                   model_uri=DP_MSE.torch_angle, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.deposition_orientation = Slot(uri=DP_MSE.deposition_orientation, name="deposition_orientation", curie=DP_MSE.curie('deposition_orientation'),
                   model_uri=DP_MSE.deposition_orientation, domain=None, range=Optional[Union[str, "DepositionOrientationEnum"]])

slots.target_geometry = Slot(uri=DP_MSE.target_geometry, name="target_geometry", curie=DP_MSE.curie('target_geometry'),
                   model_uri=DP_MSE.target_geometry, domain=None, range=Optional[Union[dict, Document]])

slots.bead_sequence = Slot(uri=DP_MSE.bead_sequence, name="bead_sequence", curie=DP_MSE.curie('bead_sequence'),
                   model_uri=DP_MSE.bead_sequence, domain=None, range=Optional[str])

slots.gradient_direction = Slot(uri=DP_MSE.gradient_direction, name="gradient_direction", curie=DP_MSE.curie('gradient_direction'),
                   model_uri=DP_MSE.gradient_direction, domain=None, range=Optional[Union[str, "GradientDirectionEnum"]])

slots.gradient_profile = Slot(uri=DP_MSE.gradient_profile, name="gradient_profile", curie=DP_MSE.curie('gradient_profile'),
                   model_uri=DP_MSE.gradient_profile, domain=None, range=Optional[Union[str, "GradientProfileEnum"]])

slots.composition_step = Slot(uri=DP_MSE.composition_step, name="composition_step", curie=DP_MSE.curie('composition_step'),
                   model_uri=DP_MSE.composition_step, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.layers_per_composition = Slot(uri=DP_MSE.layers_per_composition, name="layers_per_composition", curie=DP_MSE.curie('layers_per_composition'),
                   model_uri=DP_MSE.layers_per_composition, domain=None, range=Optional[int])

slots.interlayer_material = Slot(uri=DP_MSE.interlayer_material, name="interlayer_material", curie=DP_MSE.curie('interlayer_material'),
                   model_uri=DP_MSE.interlayer_material, domain=None, range=Optional[Union[str, MaterialId]])

slots.designed_composition_profile = Slot(uri=DP_MSE.designed_composition_profile, name="designed_composition_profile", curie=DP_MSE.curie('designed_composition_profile'),
                   model_uri=DP_MSE.designed_composition_profile, domain=None, range=Optional[Union[dict, Document]])

slots.gradient_representation = Slot(uri=DP_MSE.gradient_representation, name="gradient_representation", curie=DP_MSE.curie('gradient_representation'),
                   model_uri=DP_MSE.gradient_representation, domain=None, range=Optional[Union[str, "GradientRepresentationEnum"]])

slots.gradation_law = Slot(uri=DP_MSE.gradation_law, name="gradation_law", curie=DP_MSE.curie('gradation_law'),
                   model_uri=DP_MSE.gradation_law, domain=None, range=Optional[Union[str, "GradationLawEnum"]])

slots.gradation_exponent = Slot(uri=DP_MSE.gradation_exponent, name="gradation_exponent", curie=DP_MSE.curie('gradation_exponent'),
                   model_uri=DP_MSE.gradation_exponent, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.designed_distribution_file = Slot(uri=DP_MSE.designed_distribution_file, name="designed_distribution_file", curie=DP_MSE.curie('designed_distribution_file'),
                   model_uri=DP_MSE.designed_distribution_file, domain=None, range=Optional[Union[dict, Document]])

slots.gradient_design_basis = Slot(uri=DP_MSE.gradient_design_basis, name="gradient_design_basis", curie=DP_MSE.curie('gradient_design_basis'),
                   model_uri=DP_MSE.gradient_design_basis, domain=None, range=Optional[Union[dict, Derivation]])

slots.first_layer = Slot(uri=DP_MSE.first_layer, name="first_layer", curie=DP_MSE.curie('first_layer'),
                   model_uri=DP_MSE.first_layer, domain=None, range=Optional[int])

slots.last_layer = Slot(uri=DP_MSE.last_layer, name="last_layer", curie=DP_MSE.curie('last_layer'),
                   model_uri=DP_MSE.last_layer, domain=None, range=Optional[int])

slots.fed_material = Slot(uri=DP_MSE.fed_material, name="fed_material", curie=DP_MSE.curie('fed_material'),
                   model_uri=DP_MSE.fed_material, domain=None, range=Optional[Union[str, MaterialId]])

slots.feeding_device = Slot(uri=DP_MSE.feeding_device, name="feeding_device", curie=DP_MSE.curie('feeding_device'),
                   model_uri=DP_MSE.feeding_device, domain=None, range=Optional[Union[str, DeviceId]])

slots.feed_rate = Slot(uri=DP_MSE.feed_rate, name="feed_rate", curie=DP_MSE.curie('feed_rate'),
                   model_uri=DP_MSE.feed_rate, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.feeder_setpoint = Slot(uri=DP_MSE.feeder_setpoint, name="feeder_setpoint", curie=DP_MSE.curie('feeder_setpoint'),
                   model_uri=DP_MSE.feeder_setpoint, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.designed_fraction = Slot(uri=DP_MSE.designed_fraction, name="designed_fraction", curie=DP_MSE.curie('designed_fraction'),
                   model_uri=DP_MSE.designed_fraction, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.feed_role = Slot(uri=DP_MSE.feed_role, name="feed_role", curie=DP_MSE.curie('feed_role'),
                   model_uri=DP_MSE.feed_role, domain=None, range=Optional[Union[str, "FeedRoleEnum"]])

slots.arc_process_variant = Slot(uri=DP_MSE.arc_process_variant, name="arc_process_variant", curie=DP_MSE.curie('arc_process_variant'),
                   model_uri=DP_MSE.arc_process_variant, domain=None, range=Optional[Union[Union[dict, QualitativeAttribute], list[Union[dict, QualitativeAttribute]]]])

slots.contact_tip_to_work_distance = Slot(uri=DP_MSE.contact_tip_to_work_distance, name="contact_tip_to_work_distance", curie=DP_MSE.curie('contact_tip_to_work_distance'),
                   model_uri=DP_MSE.contact_tip_to_work_distance, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.synergic_program = Slot(uri=DP_MSE.synergic_program, name="synergic_program", curie=DP_MSE.curie('synergic_program'),
                   model_uri=DP_MSE.synergic_program, domain=None, range=Optional[str])

slots.arc_current = Slot(uri=DP_MSE.arc_current, name="arc_current", curie=DP_MSE.curie('arc_current'),
                   model_uri=DP_MSE.arc_current, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.arc_voltage = Slot(uri=DP_MSE.arc_voltage, name="arc_voltage", curie=DP_MSE.curie('arc_voltage'),
                   model_uri=DP_MSE.arc_voltage, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.arc_length_correction = Slot(uri=DP_MSE.arc_length_correction, name="arc_length_correction", curie=DP_MSE.curie('arc_length_correction'),
                   model_uri=DP_MSE.arc_length_correction, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.pulse_peak_current = Slot(uri=DP_MSE.pulse_peak_current, name="pulse_peak_current", curie=DP_MSE.curie('pulse_peak_current'),
                   model_uri=DP_MSE.pulse_peak_current, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.pulse_base_current = Slot(uri=DP_MSE.pulse_base_current, name="pulse_base_current", curie=DP_MSE.curie('pulse_base_current'),
                   model_uri=DP_MSE.pulse_base_current, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.pulse_frequency = Slot(uri=DP_MSE.pulse_frequency, name="pulse_frequency", curie=DP_MSE.curie('pulse_frequency'),
                   model_uri=DP_MSE.pulse_frequency, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.pulse_peak_time = Slot(uri=DP_MSE.pulse_peak_time, name="pulse_peak_time", curie=DP_MSE.curie('pulse_peak_time'),
                   model_uri=DP_MSE.pulse_peak_time, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.waveform_file = Slot(uri=DP_MSE.waveform_file, name="waveform_file", curie=DP_MSE.curie('waveform_file'),
                   model_uri=DP_MSE.waveform_file, domain=None, range=Optional[Union[dict, Document]])

slots.polarity = Slot(uri=DP_MSE.polarity, name="polarity", curie=DP_MSE.curie('polarity'),
                   model_uri=DP_MSE.polarity, domain=None, range=Optional[Union[str, "PolarityEnum"]])

slots.tungsten_electrode = Slot(uri=DP_MSE.tungsten_electrode, name="tungsten_electrode", curie=DP_MSE.curie('tungsten_electrode'),
                   model_uri=DP_MSE.tungsten_electrode, domain=None, range=Optional[str])

slots.arc_length = Slot(uri=DP_MSE.arc_length, name="arc_length", curie=DP_MSE.curie('arc_length'),
                   model_uri=DP_MSE.arc_length, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.plasma_gas = Slot(uri=DP_MSE.plasma_gas, name="plasma_gas", curie=DP_MSE.curie('plasma_gas'),
                   model_uri=DP_MSE.plasma_gas, domain=None, range=Optional[Union[Union[dict, QualitativeAttribute], list[Union[dict, QualitativeAttribute]]]])

slots.plasma_gas_flow_rate = Slot(uri=DP_MSE.plasma_gas_flow_rate, name="plasma_gas_flow_rate", curie=DP_MSE.curie('plasma_gas_flow_rate'),
                   model_uri=DP_MSE.plasma_gas_flow_rate, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.laser_power = Slot(uri=DP_MSE.laser_power, name="laser_power", curie=DP_MSE.curie('laser_power'),
                   model_uri=DP_MSE.laser_power, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.laser_spot_diameter = Slot(uri=DP_MSE.laser_spot_diameter, name="laser_spot_diameter", curie=DP_MSE.curie('laser_spot_diameter'),
                   model_uri=DP_MSE.laser_spot_diameter, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.spot_definition = Slot(uri=DP_MSE.spot_definition, name="spot_definition", curie=DP_MSE.curie('spot_definition'),
                   model_uri=DP_MSE.spot_definition, domain=None, range=Optional[Union[Union[str, "SpotDefinitionEnum"], list[Union[str, "SpotDefinitionEnum"]]]])

slots.focus_offset = Slot(uri=DP_MSE.focus_offset, name="focus_offset", curie=DP_MSE.curie('focus_offset'),
                   model_uri=DP_MSE.focus_offset, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.beam_intensity_profile = Slot(uri=DP_MSE.beam_intensity_profile, name="beam_intensity_profile", curie=DP_MSE.curie('beam_intensity_profile'),
                   model_uri=DP_MSE.beam_intensity_profile, domain=None, range=Optional[Union[str, "BeamProfileEnum"]])

slots.laser_pulse_energy = Slot(uri=DP_MSE.laser_pulse_energy, name="laser_pulse_energy", curie=DP_MSE.curie('laser_pulse_energy'),
                   model_uri=DP_MSE.laser_pulse_energy, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.laser_pulse_duration = Slot(uri=DP_MSE.laser_pulse_duration, name="laser_pulse_duration", curie=DP_MSE.curie('laser_pulse_duration'),
                   model_uri=DP_MSE.laser_pulse_duration, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.laser_pulse_frequency = Slot(uri=DP_MSE.laser_pulse_frequency, name="laser_pulse_frequency", curie=DP_MSE.curie('laser_pulse_frequency'),
                   model_uri=DP_MSE.laser_pulse_frequency, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.beam_current = Slot(uri=DP_MSE.beam_current, name="beam_current", curie=DP_MSE.curie('beam_current'),
                   model_uri=DP_MSE.beam_current, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.beam_spot_diameter = Slot(uri=DP_MSE.beam_spot_diameter, name="beam_spot_diameter", curie=DP_MSE.curie('beam_spot_diameter'),
                   model_uri=DP_MSE.beam_spot_diameter, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.beam_deflection_frequency = Slot(uri=DP_MSE.beam_deflection_frequency, name="beam_deflection_frequency", curie=DP_MSE.curie('beam_deflection_frequency'),
                   model_uri=DP_MSE.beam_deflection_frequency, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.chamber_pressure = Slot(uri=DP_MSE.chamber_pressure, name="chamber_pressure", curie=DP_MSE.curie('chamber_pressure'),
                   model_uri=DP_MSE.chamber_pressure, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.machining_interval_layers = Slot(uri=DP_MSE.machining_interval_layers, name="machining_interval_layers", curie=DP_MSE.curie('machining_interval_layers'),
                   model_uri=DP_MSE.machining_interval_layers, domain=None, range=Optional[int])

slots.slice_thickness_after_machining = Slot(uri=DP_MSE.slice_thickness_after_machining, name="slice_thickness_after_machining", curie=DP_MSE.curie('slice_thickness_after_machining'),
                   model_uri=DP_MSE.slice_thickness_after_machining, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.machining_allowance = Slot(uri=DP_MSE.machining_allowance, name="machining_allowance", curie=DP_MSE.curie('machining_allowance'),
                   model_uri=DP_MSE.machining_allowance, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.removed_stock = Slot(uri=DP_MSE.removed_stock, name="removed_stock", curie=DP_MSE.curie('removed_stock'),
                   model_uri=DP_MSE.removed_stock, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.head_spindle_offset = Slot(uri=DP_MSE.head_spindle_offset, name="head_spindle_offset", curie=DP_MSE.curie('head_spindle_offset'),
                   model_uri=DP_MSE.head_spindle_offset, domain=None, range=Optional[str])

slots.nozzle_temperature = Slot(uri=DP_MSE.nozzle_temperature, name="nozzle_temperature", curie=DP_MSE.curie('nozzle_temperature'),
                   model_uri=DP_MSE.nozzle_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.nozzle_diameter = Slot(uri=DP_MSE.nozzle_diameter, name="nozzle_diameter", curie=DP_MSE.curie('nozzle_diameter'),
                   model_uri=DP_MSE.nozzle_diameter, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.extrusion_multiplier = Slot(uri=DP_MSE.extrusion_multiplier, name="extrusion_multiplier", curie=DP_MSE.curie('extrusion_multiplier'),
                   model_uri=DP_MSE.extrusion_multiplier, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.part_cooling_fan = Slot(uri=DP_MSE.part_cooling_fan, name="part_cooling_fan", curie=DP_MSE.curie('part_cooling_fan'),
                   model_uri=DP_MSE.part_cooling_fan, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.slicer_software = Slot(uri=DP_MSE.slicer_software, name="slicer_software", curie=DP_MSE.curie('slicer_software'),
                   model_uri=DP_MSE.slicer_software, domain=None, range=Optional[str])

slots.pbf_process_type = Slot(uri=DP_MSE.pbf_process_type, name="pbf_process_type", curie=DP_MSE.curie('pbf_process_type'),
                   model_uri=DP_MSE.pbf_process_type, domain=None, range=Optional[Union[dict, DefinedTerm]])

slots.exposure_parameter_sets = Slot(uri=DP_MSE.exposure_parameter_sets, name="exposure_parameter_sets", curie=DP_MSE.curie('exposure_parameter_sets'),
                   model_uri=DP_MSE.exposure_parameter_sets, domain=None, range=Optional[Union[Union[dict, ExposureParameterSet], list[Union[dict, ExposureParameterSet]]]])

slots.support_specification = Slot(uri=DP_MSE.support_specification, name="support_specification", curie=DP_MSE.curie('support_specification'),
                   model_uri=DP_MSE.support_specification, domain=None, range=Optional[Union[dict, SupportSpecification]])

slots.recoater_speed = Slot(uri=DP_MSE.recoater_speed, name="recoater_speed", curie=DP_MSE.curie('recoater_speed'),
                   model_uri=DP_MSE.recoater_speed, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.powder_dosing_factor = Slot(uri=DP_MSE.powder_dosing_factor, name="powder_dosing_factor", curie=DP_MSE.curie('powder_dosing_factor'),
                   model_uri=DP_MSE.powder_dosing_factor, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.recoating_passes = Slot(uri=DP_MSE.recoating_passes, name="recoating_passes", curie=DP_MSE.curie('recoating_passes'),
                   model_uri=DP_MSE.recoating_passes, domain=None, range=Optional[int])

slots.build_platform_temperature = Slot(uri=DP_MSE.build_platform_temperature, name="build_platform_temperature", curie=DP_MSE.curie('build_platform_temperature'),
                   model_uri=DP_MSE.build_platform_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.scan_field_size = Slot(uri=DP_MSE.scan_field_size, name="scan_field_size", curie=DP_MSE.curie('scan_field_size'),
                   model_uri=DP_MSE.scan_field_size, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.initial_scan_rotation = Slot(uri=DP_MSE.initial_scan_rotation, name="initial_scan_rotation", curie=DP_MSE.curie('initial_scan_rotation'),
                   model_uri=DP_MSE.initial_scan_rotation, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.contour_count = Slot(uri=DP_MSE.contour_count, name="contour_count", curie=DP_MSE.curie('contour_count'),
                   model_uri=DP_MSE.contour_count, domain=None, range=Optional[int])

slots.layer_preheat_stages = Slot(uri=DP_MSE.layer_preheat_stages, name="layer_preheat_stages", curie=DP_MSE.curie('layer_preheat_stages'),
                   model_uri=DP_MSE.layer_preheat_stages, domain=None, range=Optional[Union[Union[dict, ExposureParameterSet], list[Union[dict, ExposureParameterSet]]]])

slots.gas_flow_velocity = Slot(uri=DP_MSE.gas_flow_velocity, name="gas_flow_velocity", curie=DP_MSE.curie('gas_flow_velocity'),
                   model_uri=DP_MSE.gas_flow_velocity, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.region_kind = Slot(uri=DP_MSE.region_kind, name="region_kind", curie=DP_MSE.curie('region_kind'),
                   model_uri=DP_MSE.region_kind, domain=None, range=Optional[Union[str, "RegionKindEnum"]])

slots.support_type = Slot(uri=DP_MSE.support_type, name="support_type", curie=DP_MSE.curie('support_type'),
                   model_uri=DP_MSE.support_type, domain=None, range=Optional[Union[str, "SupportTypeEnum"]])

slots.support_height = Slot(uri=DP_MSE.support_height, name="support_height", curie=DP_MSE.curie('support_height'),
                   model_uri=DP_MSE.support_height, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.support_spacing = Slot(uri=DP_MSE.support_spacing, name="support_spacing", curie=DP_MSE.curie('support_spacing'),
                   model_uri=DP_MSE.support_spacing, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.support_contact_diameter = Slot(uri=DP_MSE.support_contact_diameter, name="support_contact_diameter", curie=DP_MSE.curie('support_contact_diameter'),
                   model_uri=DP_MSE.support_contact_diameter, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.support_removal_method = Slot(uri=DP_MSE.support_removal_method, name="support_removal_method", curie=DP_MSE.curie('support_removal_method'),
                   model_uri=DP_MSE.support_removal_method, domain=None, range=Optional[str])

slots.shielding_gas = Slot(uri=DP_MSE.shielding_gas, name="shielding_gas", curie=DP_MSE.curie('shielding_gas'),
                   model_uri=DP_MSE.shielding_gas, domain=None, range=Optional[Union[Union[dict, QualitativeAttribute], list[Union[dict, QualitativeAttribute]]]])

slots.shielding_gas_flow_rate = Slot(uri=DP_MSE.shielding_gas_flow_rate, name="shielding_gas_flow_rate", curie=DP_MSE.curie('shielding_gas_flow_rate'),
                   model_uri=DP_MSE.shielding_gas_flow_rate, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.gas_purity = Slot(uri=DP_MSE.gas_purity, name="gas_purity", curie=DP_MSE.curie('gas_purity'),
                   model_uri=DP_MSE.gas_purity, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.gas_postflow_time = Slot(uri=DP_MSE.gas_postflow_time, name="gas_postflow_time", curie=DP_MSE.curie('gas_postflow_time'),
                   model_uri=DP_MSE.gas_postflow_time, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.oxygen_limit = Slot(uri=DP_MSE.oxygen_limit, name="oxygen_limit", curie=DP_MSE.curie('oxygen_limit'),
                   model_uri=DP_MSE.oxygen_limit, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.moisture_limit = Slot(uri=DP_MSE.moisture_limit, name="moisture_limit", curie=DP_MSE.curie('moisture_limit'),
                   model_uri=DP_MSE.moisture_limit, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.build_environment = Slot(uri=DP_MSE.build_environment, name="build_environment", curie=DP_MSE.curie('build_environment'),
                   model_uri=DP_MSE.build_environment, domain=None, range=Optional[Union[str, "BuildEnvironmentEnum"]])

slots.additional_shielding = Slot(uri=DP_MSE.additional_shielding, name="additional_shielding", curie=DP_MSE.curie('additional_shielding'),
                   model_uri=DP_MSE.additional_shielding, domain=None, range=Optional[str])

slots.gas_supply_pressure = Slot(uri=DP_MSE.gas_supply_pressure, name="gas_supply_pressure", curie=DP_MSE.curie('gas_supply_pressure'),
                   model_uri=DP_MSE.gas_supply_pressure, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.interpass_temperature = Slot(uri=DP_MSE.interpass_temperature, name="interpass_temperature", curie=DP_MSE.curie('interpass_temperature'),
                   model_uri=DP_MSE.interpass_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.interlayer_dwell_logic = Slot(uri=DP_MSE.interlayer_dwell_logic, name="interlayer_dwell_logic", curie=DP_MSE.curie('interlayer_dwell_logic'),
                   model_uri=DP_MSE.interlayer_dwell_logic, domain=None, range=Optional[Union[str, "DwellLogicEnum"]])

slots.interlayer_dwell_time = Slot(uri=DP_MSE.interlayer_dwell_time, name="interlayer_dwell_time", curie=DP_MSE.curie('interlayer_dwell_time'),
                   model_uri=DP_MSE.interlayer_dwell_time, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.preheat_temperature = Slot(uri=DP_MSE.preheat_temperature, name="preheat_temperature", curie=DP_MSE.curie('preheat_temperature'),
                   model_uri=DP_MSE.preheat_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.coolant_temperature = Slot(uri=DP_MSE.coolant_temperature, name="coolant_temperature", curie=DP_MSE.curie('coolant_temperature'),
                   model_uri=DP_MSE.coolant_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.substrate_insulation = Slot(uri=DP_MSE.substrate_insulation, name="substrate_insulation", curie=DP_MSE.curie('substrate_insulation'),
                   model_uri=DP_MSE.substrate_insulation, domain=None, range=Optional[Union[Union[dict, QualitativeAttribute], list[Union[dict, QualitativeAttribute]]]])

slots.wire_feed_speed = Slot(uri=DP_MSE.wire_feed_speed, name="wire_feed_speed", curie=DP_MSE.curie('wire_feed_speed'),
                   model_uri=DP_MSE.wire_feed_speed, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.wire_feed_angle = Slot(uri=DP_MSE.wire_feed_angle, name="wire_feed_angle", curie=DP_MSE.curie('wire_feed_angle'),
                   model_uri=DP_MSE.wire_feed_angle, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.wire_feed_direction = Slot(uri=DP_MSE.wire_feed_direction, name="wire_feed_direction", curie=DP_MSE.curie('wire_feed_direction'),
                   model_uri=DP_MSE.wire_feed_direction, domain=None, range=Optional[Union[str, "WireFeedDirectionEnum"]])

slots.wire_tip_position = Slot(uri=DP_MSE.wire_tip_position, name="wire_tip_position", curie=DP_MSE.curie('wire_tip_position'),
                   model_uri=DP_MSE.wire_tip_position, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.powder_feed_rate = Slot(uri=DP_MSE.powder_feed_rate, name="powder_feed_rate", curie=DP_MSE.curie('powder_feed_rate'),
                   model_uri=DP_MSE.powder_feed_rate, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.powder_feeder_setpoint = Slot(uri=DP_MSE.powder_feeder_setpoint, name="powder_feeder_setpoint", curie=DP_MSE.curie('powder_feeder_setpoint'),
                   model_uri=DP_MSE.powder_feeder_setpoint, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.feeder_calibration = Slot(uri=DP_MSE.feeder_calibration, name="feeder_calibration", curie=DP_MSE.curie('feeder_calibration'),
                   model_uri=DP_MSE.feeder_calibration, domain=None, range=Optional[Union[str, DeviceConfigurationId]])

slots.carrier_gas = Slot(uri=DP_MSE.carrier_gas, name="carrier_gas", curie=DP_MSE.curie('carrier_gas'),
                   model_uri=DP_MSE.carrier_gas, domain=None, range=Optional[Union[Union[dict, QualitativeAttribute], list[Union[dict, QualitativeAttribute]]]])

slots.carrier_gas_flow_rate = Slot(uri=DP_MSE.carrier_gas_flow_rate, name="carrier_gas_flow_rate", curie=DP_MSE.curie('carrier_gas_flow_rate'),
                   model_uri=DP_MSE.carrier_gas_flow_rate, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.secondary_gas_flow_rate = Slot(uri=DP_MSE.secondary_gas_flow_rate, name="secondary_gas_flow_rate", curie=DP_MSE.curie('secondary_gas_flow_rate'),
                   model_uri=DP_MSE.secondary_gas_flow_rate, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.optics_protection_gas_flow_rate = Slot(uri=DP_MSE.optics_protection_gas_flow_rate, name="optics_protection_gas_flow_rate", curie=DP_MSE.curie('optics_protection_gas_flow_rate'),
                   model_uri=DP_MSE.optics_protection_gas_flow_rate, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.working_distance = Slot(uri=DP_MSE.working_distance, name="working_distance", curie=DP_MSE.curie('working_distance'),
                   model_uri=DP_MSE.working_distance, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.powder_focus_offset = Slot(uri=DP_MSE.powder_focus_offset, name="powder_focus_offset", curie=DP_MSE.curie('powder_focus_offset'),
                   model_uri=DP_MSE.powder_focus_offset, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.powder_spot_diameter = Slot(uri=DP_MSE.powder_spot_diameter, name="powder_spot_diameter", curie=DP_MSE.curie('powder_spot_diameter'),
                   model_uri=DP_MSE.powder_spot_diameter, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.precursor_consolidation = Slot(uri=DP_MSE.precursor_consolidation, name="precursor_consolidation", curie=DP_MSE.curie('precursor_consolidation'),
                   model_uri=DP_MSE.precursor_consolidation, domain=None, range=Optional[Union[str, "ConsolidationEnum"]])

slots.precursor_relative_density = Slot(uri=DP_MSE.precursor_relative_density, name="precursor_relative_density", curie=DP_MSE.curie('precursor_relative_density'),
                   model_uri=DP_MSE.precursor_relative_density, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.blowing_agent = Slot(uri=DP_MSE.blowing_agent, name="blowing_agent", curie=DP_MSE.curie('blowing_agent'),
                   model_uri=DP_MSE.blowing_agent, domain=None, range=Optional[Union[str, MaterialId]])

slots.blowing_agent_content = Slot(uri=DP_MSE.blowing_agent_content, name="blowing_agent_content", curie=DP_MSE.curie('blowing_agent_content'),
                   model_uri=DP_MSE.blowing_agent_content, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.foaming_temperature = Slot(uri=DP_MSE.foaming_temperature, name="foaming_temperature", curie=DP_MSE.curie('foaming_temperature'),
                   model_uri=DP_MSE.foaming_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.foaming_time = Slot(uri=DP_MSE.foaming_time, name="foaming_time", curie=DP_MSE.curie('foaming_time'),
                   model_uri=DP_MSE.foaming_time, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.face_sheet_bonding = Slot(uri=DP_MSE.face_sheet_bonding, name="face_sheet_bonding", curie=DP_MSE.curie('face_sheet_bonding'),
                   model_uri=DP_MSE.face_sheet_bonding, domain=None, range=Optional[Union[str, "FaceSheetBondingEnum"]])

slots.coextrusion_variant = Slot(uri=DP_MSE.coextrusion_variant, name="coextrusion_variant", curie=DP_MSE.curie('coextrusion_variant'),
                   model_uri=DP_MSE.coextrusion_variant, domain=None, range=Optional[Union[str, "CoExtrusionVariantEnum"]])

slots.billet_preparation = Slot(uri=DP_MSE.billet_preparation, name="billet_preparation", curie=DP_MSE.curie('billet_preparation'),
                   model_uri=DP_MSE.billet_preparation, domain=None, range=Optional[Union[str, "BilletPreparationEnum"]])

slots.billet_preheat_temperature = Slot(uri=DP_MSE.billet_preheat_temperature, name="billet_preheat_temperature", curie=DP_MSE.curie('billet_preheat_temperature'),
                   model_uri=DP_MSE.billet_preheat_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.billet_preheat_time = Slot(uri=DP_MSE.billet_preheat_time, name="billet_preheat_time", curie=DP_MSE.curie('billet_preheat_time'),
                   model_uri=DP_MSE.billet_preheat_time, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.tool_temperature = Slot(uri=DP_MSE.tool_temperature, name="tool_temperature", curie=DP_MSE.curie('tool_temperature'),
                   model_uri=DP_MSE.tool_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.container_temperature = Slot(uri=DP_MSE.container_temperature, name="container_temperature", curie=DP_MSE.curie('container_temperature'),
                   model_uri=DP_MSE.container_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.ram_speed = Slot(uri=DP_MSE.ram_speed, name="ram_speed", curie=DP_MSE.curie('ram_speed'),
                   model_uri=DP_MSE.ram_speed, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.extrusion_ratio = Slot(uri=DP_MSE.extrusion_ratio, name="extrusion_ratio", curie=DP_MSE.curie('extrusion_ratio'),
                   model_uri=DP_MSE.extrusion_ratio, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.reinforcement_content = Slot(uri=DP_MSE.reinforcement_content, name="reinforcement_content", curie=DP_MSE.curie('reinforcement_content'),
                   model_uri=DP_MSE.reinforcement_content, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.forming_kind = Slot(uri=DP_MSE.forming_kind, name="forming_kind", curie=DP_MSE.curie('forming_kind'),
                   model_uri=DP_MSE.forming_kind, domain=None, range=Optional[Union[str, "FormingKindEnum"]])

slots.workpiece_heating_method = Slot(uri=DP_MSE.workpiece_heating_method, name="workpiece_heating_method", curie=DP_MSE.curie('workpiece_heating_method'),
                   model_uri=DP_MSE.workpiece_heating_method, domain=None, range=Optional[Union[str, "HeatingMethodEnum"]])

slots.forming_temperature = Slot(uri=DP_MSE.forming_temperature, name="forming_temperature", curie=DP_MSE.curie('forming_temperature'),
                   model_uri=DP_MSE.forming_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.maximum_forming_force = Slot(uri=DP_MSE.maximum_forming_force, name="maximum_forming_force", curie=DP_MSE.curie('maximum_forming_force'),
                   model_uri=DP_MSE.maximum_forming_force, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.transfer_time = Slot(uri=DP_MSE.transfer_time, name="transfer_time", curie=DP_MSE.curie('transfer_time'),
                   model_uri=DP_MSE.transfer_time, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.machining_kind = Slot(uri=DP_MSE.machining_kind, name="machining_kind", curie=DP_MSE.curie('machining_kind'),
                   model_uri=DP_MSE.machining_kind, domain=None, range=Optional[Union[str, "MachiningKindEnum"]])

slots.relocation_method = Slot(uri=DP_MSE.relocation_method, name="relocation_method", curie=DP_MSE.curie('relocation_method'),
                   model_uri=DP_MSE.relocation_method, domain=None, range=Optional[str])

slots.workpiece_temperature_at_start = Slot(uri=DP_MSE.workpiece_temperature_at_start, name="workpiece_temperature_at_start", curie=DP_MSE.curie('workpiece_temperature_at_start'),
                   model_uri=DP_MSE.workpiece_temperature_at_start, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.grinding_kinematics = Slot(uri=DP_MSE.grinding_kinematics, name="grinding_kinematics", curie=DP_MSE.curie('grinding_kinematics'),
                   model_uri=DP_MSE.grinding_kinematics, domain=None, range=Optional[Union[Union[str, "GrindingKinematicsEnum"], list[Union[str, "GrindingKinematicsEnum"]]]])

slots.grinding_wheel = Slot(uri=DP_MSE.grinding_wheel, name="grinding_wheel", curie=DP_MSE.curie('grinding_wheel'),
                   model_uri=DP_MSE.grinding_wheel, domain=None, range=Optional[Union[dict, GrindingWheel]])

slots.coolant_nozzles = Slot(uri=DP_MSE.coolant_nozzles, name="coolant_nozzles", curie=DP_MSE.curie('coolant_nozzles'),
                   model_uri=DP_MSE.coolant_nozzles, domain=None, range=Optional[str])

slots.coolant_flow_rate = Slot(uri=DP_MSE.coolant_flow_rate, name="coolant_flow_rate", curie=DP_MSE.curie('coolant_flow_rate'),
                   model_uri=DP_MSE.coolant_flow_rate, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.coolant_jet_speed = Slot(uri=DP_MSE.coolant_jet_speed, name="coolant_jet_speed", curie=DP_MSE.curie('coolant_jet_speed'),
                   model_uri=DP_MSE.coolant_jet_speed, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.dressing = Slot(uri=DP_MSE.dressing, name="dressing", curie=DP_MSE.curie('dressing'),
                   model_uri=DP_MSE.dressing, domain=None, range=Optional[Union[dict, DressingSpecification]])

slots.abrasive_type = Slot(uri=DP_MSE.abrasive_type, name="abrasive_type", curie=DP_MSE.curie('abrasive_type'),
                   model_uri=DP_MSE.abrasive_type, domain=None, range=Optional[str])

slots.grain_size_designation = Slot(uri=DP_MSE.grain_size_designation, name="grain_size_designation", curie=DP_MSE.curie('grain_size_designation'),
                   model_uri=DP_MSE.grain_size_designation, domain=None, range=Optional[str])

slots.grain_concentration = Slot(uri=DP_MSE.grain_concentration, name="grain_concentration", curie=DP_MSE.curie('grain_concentration'),
                   model_uri=DP_MSE.grain_concentration, domain=None, range=Optional[str])

slots.wheel_bond = Slot(uri=DP_MSE.wheel_bond, name="wheel_bond", curie=DP_MSE.curie('wheel_bond'),
                   model_uri=DP_MSE.wheel_bond, domain=None, range=Optional[str])

slots.wheel_shape = Slot(uri=DP_MSE.wheel_shape, name="wheel_shape", curie=DP_MSE.curie('wheel_shape'),
                   model_uri=DP_MSE.wheel_shape, domain=None, range=Optional[str])

slots.wheel_dimensions = Slot(uri=DP_MSE.wheel_dimensions, name="wheel_dimensions", curie=DP_MSE.curie('wheel_dimensions'),
                   model_uri=DP_MSE.wheel_dimensions, domain=None, range=Optional[str])

slots.dressing_tool = Slot(uri=DP_MSE.dressing_tool, name="dressing_tool", curie=DP_MSE.curie('dressing_tool'),
                   model_uri=DP_MSE.dressing_tool, domain=None, range=Optional[str])

slots.dressing_depth = Slot(uri=DP_MSE.dressing_depth, name="dressing_depth", curie=DP_MSE.curie('dressing_depth'),
                   model_uri=DP_MSE.dressing_depth, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.dressing_feed_speed = Slot(uri=DP_MSE.dressing_feed_speed, name="dressing_feed_speed", curie=DP_MSE.curie('dressing_feed_speed'),
                   model_uri=DP_MSE.dressing_feed_speed, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.dressing_speed = Slot(uri=DP_MSE.dressing_speed, name="dressing_speed", curie=DP_MSE.curie('dressing_speed'),
                   model_uri=DP_MSE.dressing_speed, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.dressing_interval = Slot(uri=DP_MSE.dressing_interval, name="dressing_interval", curie=DP_MSE.curie('dressing_interval'),
                   model_uri=DP_MSE.dressing_interval, domain=None, range=Optional[str])

slots.tool_kind = Slot(uri=DP_MSE.tool_kind, name="tool_kind", curie=DP_MSE.curie('tool_kind'),
                   model_uri=DP_MSE.tool_kind, domain=None, range=Optional[str])

slots.tool_diameter = Slot(uri=DP_MSE.tool_diameter, name="tool_diameter", curie=DP_MSE.curie('tool_diameter'),
                   model_uri=DP_MSE.tool_diameter, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.number_of_cutting_edges = Slot(uri=DP_MSE.number_of_cutting_edges, name="number_of_cutting_edges", curie=DP_MSE.curie('number_of_cutting_edges'),
                   model_uri=DP_MSE.number_of_cutting_edges, domain=None, range=Optional[int])

slots.cutting_material = Slot(uri=DP_MSE.cutting_material, name="cutting_material", curie=DP_MSE.curie('cutting_material'),
                   model_uri=DP_MSE.cutting_material, domain=None, range=Optional[str])

slots.tool_coating = Slot(uri=DP_MSE.tool_coating, name="tool_coating", curie=DP_MSE.curie('tool_coating'),
                   model_uri=DP_MSE.tool_coating, domain=None, range=Optional[str])

slots.measured_edge_radius = Slot(uri=DP_MSE.measured_edge_radius, name="measured_edge_radius", curie=DP_MSE.curie('measured_edge_radius'),
                   model_uri=DP_MSE.measured_edge_radius, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.tool_geometry_model = Slot(uri=DP_MSE.tool_geometry_model, name="tool_geometry_model", curie=DP_MSE.curie('tool_geometry_model'),
                   model_uri=DP_MSE.tool_geometry_model, domain=None, range=Optional[Union[dict, Document]])

slots.tool_state_at_start = Slot(uri=DP_MSE.tool_state_at_start, name="tool_state_at_start", curie=DP_MSE.curie('tool_state_at_start'),
                   model_uri=DP_MSE.tool_state_at_start, domain=None, range=Optional[str])

slots.tool_exchange_rule = Slot(uri=DP_MSE.tool_exchange_rule, name="tool_exchange_rule", curie=DP_MSE.curie('tool_exchange_rule'),
                   model_uri=DP_MSE.tool_exchange_rule, domain=None, range=Optional[str])

slots.tool_bending_stiffness = Slot(uri=DP_MSE.tool_bending_stiffness, name="tool_bending_stiffness", curie=DP_MSE.curie('tool_bending_stiffness'),
                   model_uri=DP_MSE.tool_bending_stiffness, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.debinding_method = Slot(uri=DP_MSE.debinding_method, name="debinding_method", curie=DP_MSE.curie('debinding_method'),
                   model_uri=DP_MSE.debinding_method, domain=None, range=Optional[Union[str, "DebindingMethodEnum"]])

slots.debinding_atmosphere = Slot(uri=DP_MSE.debinding_atmosphere, name="debinding_atmosphere", curie=DP_MSE.curie('debinding_atmosphere'),
                   model_uri=DP_MSE.debinding_atmosphere, domain=None, range=Optional[Union[Union[dict, QualitativeAttribute], list[Union[dict, QualitativeAttribute]]]])

slots.debinding_temperature = Slot(uri=DP_MSE.debinding_temperature, name="debinding_temperature", curie=DP_MSE.curie('debinding_temperature'),
                   model_uri=DP_MSE.debinding_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.expected_shrinkage = Slot(uri=DP_MSE.expected_shrinkage, name="expected_shrinkage", curie=DP_MSE.curie('expected_shrinkage'),
                   model_uri=DP_MSE.expected_shrinkage, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.casting_orientation = Slot(uri=DP_MSE.casting_orientation, name="casting_orientation", curie=DP_MSE.curie('casting_orientation'),
                   model_uri=DP_MSE.casting_orientation, domain=None, range=Optional[Union[str, "CastingOrientationEnum"]])

slots.mould_rotation_speed = Slot(uri=DP_MSE.mould_rotation_speed, name="mould_rotation_speed", curie=DP_MSE.curie('mould_rotation_speed'),
                   model_uri=DP_MSE.mould_rotation_speed, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.pouring_temperature = Slot(uri=DP_MSE.pouring_temperature, name="pouring_temperature", curie=DP_MSE.curie('pouring_temperature'),
                   model_uri=DP_MSE.pouring_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.mould_preheat_temperature = Slot(uri=DP_MSE.mould_preheat_temperature, name="mould_preheat_temperature", curie=DP_MSE.curie('mould_preheat_temperature'),
                   model_uri=DP_MSE.mould_preheat_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.pouring_time = Slot(uri=DP_MSE.pouring_time, name="pouring_time", curie=DP_MSE.curie('pouring_time'),
                   model_uri=DP_MSE.pouring_time, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.melt_treatment = Slot(uri=DP_MSE.melt_treatment, name="melt_treatment", curie=DP_MSE.curie('melt_treatment'),
                   model_uri=DP_MSE.melt_treatment, domain=None, range=Optional[str])

slots.mixing_ratio = Slot(uri=DP_MSE.mixing_ratio, name="mixing_ratio", curie=DP_MSE.curie('mixing_ratio'),
                   model_uri=DP_MSE.mixing_ratio, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.powder_grade = Slot(uri=DP_MSE.powder_grade, name="powder_grade", curie=DP_MSE.curie('powder_grade'),
                   model_uri=DP_MSE.powder_grade, domain=None, range=Optional[str])

slots.sintered_density = Slot(uri=DP_MSE.sintered_density, name="sintered_density", curie=DP_MSE.curie('sintered_density'),
                   model_uri=DP_MSE.sintered_density, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.sintering_temperature = Slot(uri=DP_MSE.sintering_temperature, name="sintering_temperature", curie=DP_MSE.curie('sintering_temperature'),
                   model_uri=DP_MSE.sintering_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.sintering_time = Slot(uri=DP_MSE.sintering_time, name="sintering_time", curie=DP_MSE.curie('sintering_time'),
                   model_uri=DP_MSE.sintering_time, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.sintering_pressure = Slot(uri=DP_MSE.sintering_pressure, name="sintering_pressure", curie=DP_MSE.curie('sintering_pressure'),
                   model_uri=DP_MSE.sintering_pressure, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.impregnation_lubricant = Slot(uri=DP_MSE.impregnation_lubricant, name="impregnation_lubricant", curie=DP_MSE.curie('impregnation_lubricant'),
                   model_uri=DP_MSE.impregnation_lubricant, domain=None, range=Optional[Union[str, LubricantId]])

slots.furnace_atmosphere = Slot(uri=DP_MSE.furnace_atmosphere, name="furnace_atmosphere", curie=DP_MSE.curie('furnace_atmosphere'),
                   model_uri=DP_MSE.furnace_atmosphere, domain=None, range=Optional[Union[Union[dict, QualitativeAttribute], list[Union[dict, QualitativeAttribute]]]])

slots.peening_media = Slot(uri=DP_MSE.peening_media, name="peening_media", curie=DP_MSE.curie('peening_media'),
                   model_uri=DP_MSE.peening_media, domain=None, range=Optional[str])

slots.impact_velocity = Slot(uri=DP_MSE.impact_velocity, name="impact_velocity", curie=DP_MSE.curie('impact_velocity'),
                   model_uri=DP_MSE.impact_velocity, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.peening_distance = Slot(uri=DP_MSE.peening_distance, name="peening_distance", curie=DP_MSE.curie('peening_distance'),
                   model_uri=DP_MSE.peening_distance, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.peening_intensity = Slot(uri=DP_MSE.peening_intensity, name="peening_intensity", curie=DP_MSE.curie('peening_intensity'),
                   model_uri=DP_MSE.peening_intensity, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.peening_coverage = Slot(uri=DP_MSE.peening_coverage, name="peening_coverage", curie=DP_MSE.curie('peening_coverage'),
                   model_uri=DP_MSE.peening_coverage, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.rolling_elements = Slot(uri=DP_MSE.rolling_elements, name="rolling_elements", curie=DP_MSE.curie('rolling_elements'),
                   model_uri=DP_MSE.rolling_elements, domain=None, range=Optional[str])

slots.rolling_pressure = Slot(uri=DP_MSE.rolling_pressure, name="rolling_pressure", curie=DP_MSE.curie('rolling_pressure'),
                   model_uri=DP_MSE.rolling_pressure, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.rolling_speed = Slot(uri=DP_MSE.rolling_speed, name="rolling_speed", curie=DP_MSE.curie('rolling_speed'),
                   model_uri=DP_MSE.rolling_speed, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.rolling_feed = Slot(uri=DP_MSE.rolling_feed, name="rolling_feed", curie=DP_MSE.curie('rolling_feed'),
                   model_uri=DP_MSE.rolling_feed, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.rolling_passes = Slot(uri=DP_MSE.rolling_passes, name="rolling_passes", curie=DP_MSE.curie('rolling_passes'),
                   model_uri=DP_MSE.rolling_passes, domain=None, range=Optional[int])

slots.texture_geometry = Slot(uri=DP_MSE.texture_geometry, name="texture_geometry", curie=DP_MSE.curie('texture_geometry'),
                   model_uri=DP_MSE.texture_geometry, domain=None, range=Optional[str])

slots.target_roughness = Slot(uri=DP_MSE.target_roughness, name="target_roughness", curie=DP_MSE.curie('target_roughness'),
                   model_uri=DP_MSE.target_roughness, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.grinding_variant = Slot(uri=DP_MSE.grinding_variant, name="grinding_variant", curie=DP_MSE.curie('grinding_variant'),
                   model_uri=DP_MSE.grinding_variant, domain=None, range=Optional[Union[str, "GrindingVariantEnum"]])

slots.coating_thickness = Slot(uri=DP_MSE.coating_thickness, name="coating_thickness", curie=DP_MSE.curie('coating_thickness'),
                   model_uri=DP_MSE.coating_thickness, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.treatment_duration = Slot(uri=DP_MSE.treatment_duration, name="treatment_duration", curie=DP_MSE.curie('treatment_duration'),
                   model_uri=DP_MSE.treatment_duration, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.surface_treatment_kind = Slot(uri=DP_MSE.surface_treatment_kind, name="surface_treatment_kind", curie=DP_MSE.curie('surface_treatment_kind'),
                   model_uri=DP_MSE.surface_treatment_kind, domain=None, range=Optional[Union[str, "SurfaceTreatmentEnum"]])

slots.case_hardening_variant = Slot(uri=DP_MSE.case_hardening_variant, name="case_hardening_variant", curie=DP_MSE.curie('case_hardening_variant'),
                   model_uri=DP_MSE.case_hardening_variant, domain=None, range=Optional[Union[str, "CaseHardeningVariantEnum"]])

slots.case_hardening_depth = Slot(uri=DP_MSE.case_hardening_depth, name="case_hardening_depth", curie=DP_MSE.curie('case_hardening_depth'),
                   model_uri=DP_MSE.case_hardening_depth, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.case_depth_threshold_hardness = Slot(uri=DP_MSE.case_depth_threshold_hardness, name="case_depth_threshold_hardness", curie=DP_MSE.curie('case_depth_threshold_hardness'),
                   model_uri=DP_MSE.case_depth_threshold_hardness, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.target_surface_hardness = Slot(uri=DP_MSE.target_surface_hardness, name="target_surface_hardness", curie=DP_MSE.curie('target_surface_hardness'),
                   model_uri=DP_MSE.target_surface_hardness, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.preparation_kind = Slot(uri=DP_MSE.preparation_kind, name="preparation_kind", curie=DP_MSE.curie('preparation_kind'),
                   model_uri=DP_MSE.preparation_kind, domain=None, range=Optional[Union[str, "PreparationKindEnum"]])

slots.rotation_speed = Slot(uri=DP_MSE.rotation_speed, name="rotation_speed", curie=DP_MSE.curie('rotation_speed'),
                   model_uri=DP_MSE.rotation_speed, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.treatment_temperature = Slot(uri=DP_MSE.treatment_temperature, name="treatment_temperature", curie=DP_MSE.curie('treatment_temperature'),
                   model_uri=DP_MSE.treatment_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.treatment_atmosphere = Slot(uri=DP_MSE.treatment_atmosphere, name="treatment_atmosphere", curie=DP_MSE.curie('treatment_atmosphere'),
                   model_uri=DP_MSE.treatment_atmosphere, domain=None, range=Optional[Union[Union[dict, QualitativeAttribute], list[Union[dict, QualitativeAttribute]]]])

slots.retained_size_fraction = Slot(uri=DP_MSE.retained_size_fraction, name="retained_size_fraction", curie=DP_MSE.curie('retained_size_fraction'),
                   model_uri=DP_MSE.retained_size_fraction, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.blend_verification = Slot(uri=DP_MSE.blend_verification, name="blend_verification", curie=DP_MSE.curie('blend_verification'),
                   model_uri=DP_MSE.blend_verification, domain=None, range=Optional[Union[str, ActivityId]])

slots.extraction_method = Slot(uri=DP_MSE.extraction_method, name="extraction_method", curie=DP_MSE.curie('extraction_method'),
                   model_uri=DP_MSE.extraction_method, domain=None, range=Optional[Union[str, "ExtractionMethodEnum"]])

slots.material_removed = Slot(uri=DP_MSE.material_removed, name="material_removed", curie=DP_MSE.curie('material_removed'),
                   model_uri=DP_MSE.material_removed, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.grinding_polishing_sequence = Slot(uri=DP_MSE.grinding_polishing_sequence, name="grinding_polishing_sequence", curie=DP_MSE.curie('grinding_polishing_sequence'),
                   model_uri=DP_MSE.grinding_polishing_sequence, domain=None, range=Optional[str])

slots.mounting_method = Slot(uri=DP_MSE.mounting_method, name="mounting_method", curie=DP_MSE.curie('mounting_method'),
                   model_uri=DP_MSE.mounting_method, domain=None, range=Optional[Union[str, "MountingEnum"]])

slots.etchant = Slot(uri=DP_MSE.etchant, name="etchant", curie=DP_MSE.curie('etchant'),
                   model_uri=DP_MSE.etchant, domain=None, range=Optional[str])

slots.etching_time = Slot(uri=DP_MSE.etching_time, name="etching_time", curie=DP_MSE.curie('etching_time'),
                   model_uri=DP_MSE.etching_time, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.electrolytic_voltage = Slot(uri=DP_MSE.electrolytic_voltage, name="electrolytic_voltage", curie=DP_MSE.curie('electrolytic_voltage'),
                   model_uri=DP_MSE.electrolytic_voltage, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.treatment_designation = Slot(uri=DP_MSE.treatment_designation, name="treatment_designation", curie=DP_MSE.curie('treatment_designation'),
                   model_uri=DP_MSE.treatment_designation, domain=None, range=Optional[Union[dict, DefinedTerm]])

slots.treatment_segments = Slot(uri=DP_MSE.treatment_segments, name="treatment_segments", curie=DP_MSE.curie('treatment_segments'),
                   model_uri=DP_MSE.treatment_segments, domain=None, range=Optional[Union[Union[dict, HeatTreatmentSegment], list[Union[dict, HeatTreatmentSegment]]]])

slots.treatment_load = Slot(uri=DP_MSE.treatment_load, name="treatment_load", curie=DP_MSE.curie('treatment_load'),
                   model_uri=DP_MSE.treatment_load, domain=None, range=Optional[Union[str, "TreatmentLoadEnum"]])

slots.case_hardening = Slot(uri=DP_MSE.case_hardening, name="case_hardening", curie=DP_MSE.curie('case_hardening'),
                   model_uri=DP_MSE.case_hardening, domain=None, range=Optional[Union[dict, CaseHardeningSpecification]])

slots.segment_kind = Slot(uri=DP_MSE.segment_kind, name="segment_kind", curie=DP_MSE.curie('segment_kind'),
                   model_uri=DP_MSE.segment_kind, domain=None, range=Optional[Union[str, "SegmentKindEnum"]])

slots.target_temperature = Slot(uri=DP_MSE.target_temperature, name="target_temperature", curie=DP_MSE.curie('target_temperature'),
                   model_uri=DP_MSE.target_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.temperature_change_rate = Slot(uri=DP_MSE.temperature_change_rate, name="temperature_change_rate", curie=DP_MSE.curie('temperature_change_rate'),
                   model_uri=DP_MSE.temperature_change_rate, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.holding_time = Slot(uri=DP_MSE.holding_time, name="holding_time", curie=DP_MSE.curie('holding_time'),
                   model_uri=DP_MSE.holding_time, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.cooling_medium = Slot(uri=DP_MSE.cooling_medium, name="cooling_medium", curie=DP_MSE.curie('cooling_medium'),
                   model_uri=DP_MSE.cooling_medium, domain=None, range=Optional[Union[str, "CoolingMediumEnum"]])

slots.spatial_registration_method = Slot(uri=DP_MSE.spatial_registration_method, name="spatial_registration_method", curie=DP_MSE.curie('spatial_registration_method'),
                   model_uri=DP_MSE.spatial_registration_method, domain=None, range=Optional[str])

slots.time_synchronisation = Slot(uri=DP_MSE.time_synchronisation, name="time_synchronisation", curie=DP_MSE.curie('time_synchronisation'),
                   model_uri=DP_MSE.time_synchronisation, domain=None, range=Optional[str])

slots.data_quality_annotations = Slot(uri=DP_MSE.data_quality_annotations, name="data_quality_annotations", curie=DP_MSE.curie('data_quality_annotations'),
                   model_uri=DP_MSE.data_quality_annotations, domain=None, range=Optional[Union[Union[dict, ProcessEvent], list[Union[dict, ProcessEvent]]]])

slots.machine_logs = Slot(uri=DP_MSE.machine_logs, name="machine_logs", curie=DP_MSE.curie('machine_logs'),
                   model_uri=DP_MSE.machine_logs, domain=None, range=Optional[Union[Union[dict, MachineLog], list[Union[dict, MachineLog]]]])

slots.statistical_monitoring = Slot(uri=DP_MSE.statistical_monitoring, name="statistical_monitoring", curie=DP_MSE.curie('statistical_monitoring'),
                   model_uri=DP_MSE.statistical_monitoring, domain=None, range=Optional[Union[Union[dict, StatisticalMonitoring], list[Union[dict, StatisticalMonitoring]]]])

slots.sensor_mounting = Slot(uri=DP_MSE.sensor_mounting, name="sensor_mounting", curie=DP_MSE.curie('sensor_mounting'),
                   model_uri=DP_MSE.sensor_mounting, domain=None, range=Optional[Union[str, "SensorMountingEnum"]])

slots.viewing_angle = Slot(uri=DP_MSE.viewing_angle, name="viewing_angle", curie=DP_MSE.curie('viewing_angle'),
                   model_uri=DP_MSE.viewing_angle, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.sensor_distance = Slot(uri=DP_MSE.sensor_distance, name="sensor_distance", curie=DP_MSE.curie('sensor_distance'),
                   model_uri=DP_MSE.sensor_distance, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.signal_filter = Slot(uri=DP_MSE.signal_filter, name="signal_filter", curie=DP_MSE.curie('signal_filter'),
                   model_uri=DP_MSE.signal_filter, domain=None, range=Optional[str])

slots.signal_evaluation_window = Slot(uri=DP_MSE.signal_evaluation_window, name="signal_evaluation_window", curie=DP_MSE.curie('signal_evaluation_window'),
                   model_uri=DP_MSE.signal_evaluation_window, domain=None, range=Optional[str])

slots.exposure_time = Slot(uri=DP_MSE.exposure_time, name="exposure_time", curie=DP_MSE.curie('exposure_time'),
                   model_uri=DP_MSE.exposure_time, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.image_resolution = Slot(uri=DP_MSE.image_resolution, name="image_resolution", curie=DP_MSE.curie('image_resolution'),
                   model_uri=DP_MSE.image_resolution, domain=None, range=Optional[str])

slots.pixel_size = Slot(uri=DP_MSE.pixel_size, name="pixel_size", curie=DP_MSE.curie('pixel_size'),
                   model_uri=DP_MSE.pixel_size, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.bit_depth = Slot(uri=DP_MSE.bit_depth, name="bit_depth", curie=DP_MSE.curie('bit_depth'),
                   model_uri=DP_MSE.bit_depth, domain=None, range=Optional[int])

slots.spectral_band = Slot(uri=DP_MSE.spectral_band, name="spectral_band", curie=DP_MSE.curie('spectral_band'),
                   model_uri=DP_MSE.spectral_band, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.optical_filter = Slot(uri=DP_MSE.optical_filter, name="optical_filter", curie=DP_MSE.curie('optical_filter'),
                   model_uri=DP_MSE.optical_filter, domain=None, range=Optional[str])

slots.pyrometer_mode = Slot(uri=DP_MSE.pyrometer_mode, name="pyrometer_mode", curie=DP_MSE.curie('pyrometer_mode'),
                   model_uri=DP_MSE.pyrometer_mode, domain=None, range=Optional[Union[str, "PyrometerModeEnum"]])

slots.measuring_range = Slot(uri=DP_MSE.measuring_range, name="measuring_range", curie=DP_MSE.curie('measuring_range'),
                   model_uri=DP_MSE.measuring_range, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.thermocouple_type = Slot(uri=DP_MSE.thermocouple_type, name="thermocouple_type", curie=DP_MSE.curie('thermocouple_type'),
                   model_uri=DP_MSE.thermocouple_type, domain=None, range=Optional[Union[str, "ThermocoupleTypeEnum"]])

slots.sensor_position = Slot(uri=DP_MSE.sensor_position, name="sensor_position", curie=DP_MSE.curie('sensor_position'),
                   model_uri=DP_MSE.sensor_position, domain=None, range=Optional[Union[dict, LocationInPart]])

slots.electrical_measuring_points = Slot(uri=DP_MSE.electrical_measuring_points, name="electrical_measuring_points", curie=DP_MSE.curie('electrical_measuring_points'),
                   model_uri=DP_MSE.electrical_measuring_points, domain=None, range=Optional[str])

slots.current_sensor_type = Slot(uri=DP_MSE.current_sensor_type, name="current_sensor_type", curie=DP_MSE.curie('current_sensor_type'),
                   model_uri=DP_MSE.current_sensor_type, domain=None, range=Optional[Union[str, "CurrentSensorEnum"]])

slots.points_per_profile = Slot(uri=DP_MSE.points_per_profile, name="points_per_profile", curie=DP_MSE.curie('points_per_profile'),
                   model_uri=DP_MSE.points_per_profile, domain=None, range=Optional[int])

slots.profile_spacing = Slot(uri=DP_MSE.profile_spacing, name="profile_spacing", curie=DP_MSE.curie('profile_spacing'),
                   model_uri=DP_MSE.profile_spacing, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.scan_interval_layers = Slot(uri=DP_MSE.scan_interval_layers, name="scan_interval_layers", curie=DP_MSE.curie('scan_interval_layers'),
                   model_uri=DP_MSE.scan_interval_layers, domain=None, range=Optional[int])

slots.scan_mode = Slot(uri=DP_MSE.scan_mode, name="scan_mode", curie=DP_MSE.curie('scan_mode'),
                   model_uri=DP_MSE.scan_mode, domain=None, range=Optional[Union[str, "ScanModeEnum"]])

slots.evaluation_threshold = Slot(uri=DP_MSE.evaluation_threshold, name="evaluation_threshold", curie=DP_MSE.curie('evaluation_threshold'),
                   model_uri=DP_MSE.evaluation_threshold, domain=None, range=Optional[str])

slots.gas_sampling_point = Slot(uri=DP_MSE.gas_sampling_point, name="gas_sampling_point", curie=DP_MSE.curie('gas_sampling_point'),
                   model_uri=DP_MSE.gas_sampling_point, domain=None, range=Optional[str])

slots.fringe_projection = Slot(uri=DP_MSE.fringe_projection, name="fringe_projection", curie=DP_MSE.curie('fringe_projection'),
                   model_uri=DP_MSE.fringe_projection, domain=None, range=Optional[Union[dict, FringeProjectionSettings]])

slots.log_source = Slot(uri=DP_MSE.log_source, name="log_source", curie=DP_MSE.curie('log_source'),
                   model_uri=DP_MSE.log_source, domain=None, range=Optional[str])

slots.logged_variable = Slot(uri=DP_MSE.logged_variable, name="logged_variable", curie=DP_MSE.curie('logged_variable'),
                   model_uri=DP_MSE.logged_variable, domain=None, range=Optional[Union[str, list[str]]])

slots.log_index = Slot(uri=DP_MSE.log_index, name="log_index", curie=DP_MSE.curie('log_index'),
                   model_uri=DP_MSE.log_index, domain=None, range=Optional[str])

slots.log_file = Slot(uri=DP_MSE.log_file, name="log_file", curie=DP_MSE.curie('log_file'),
                   model_uri=DP_MSE.log_file, domain=None, range=Optional[Union[dict, Document]])

slots.monitored_signals = Slot(uri=DP_MSE.monitored_signals, name="monitored_signals", curie=DP_MSE.curie('monitored_signals'),
                   model_uri=DP_MSE.monitored_signals, domain=None, range=Optional[Union[str, list[str]]])

slots.monitoring_method = Slot(uri=DP_MSE.monitoring_method, name="monitoring_method", curie=DP_MSE.curie('monitoring_method'),
                   model_uri=DP_MSE.monitoring_method, domain=None, range=Optional[Union[dict, DefinedTerm]])

slots.reference_runs = Slot(uri=DP_MSE.reference_runs, name="reference_runs", curie=DP_MSE.curie('reference_runs'),
                   model_uri=DP_MSE.reference_runs, domain=None, range=Optional[Union[Union[str, DatasetId], list[Union[str, DatasetId]]]])

slots.control_limit = Slot(uri=DP_MSE.control_limit, name="control_limit", curie=DP_MSE.curie('control_limit'),
                   model_uri=DP_MSE.control_limit, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.raised_alarms = Slot(uri=DP_MSE.raised_alarms, name="raised_alarms", curie=DP_MSE.curie('raised_alarms'),
                   model_uri=DP_MSE.raised_alarms, domain=None, range=Optional[Union[Union[dict, ProcessEvent], list[Union[dict, ProcessEvent]]]])

slots.service_conditions = Slot(uri=DP_MSE.service_conditions, name="service_conditions", curie=DP_MSE.curie('service_conditions'),
                   model_uri=DP_MSE.service_conditions, domain=None, range=Optional[str])

slots.projection_wavelength = Slot(uri=DP_MSE.projection_wavelength, name="projection_wavelength", curie=DP_MSE.curie('projection_wavelength'),
                   model_uri=DP_MSE.projection_wavelength, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.fringe_sequence = Slot(uri=DP_MSE.fringe_sequence, name="fringe_sequence", curie=DP_MSE.curie('fringe_sequence'),
                   model_uri=DP_MSE.fringe_sequence, domain=None, range=Optional[str])

slots.camera_lens_type = Slot(uri=DP_MSE.camera_lens_type, name="camera_lens_type", curie=DP_MSE.curie('camera_lens_type'),
                   model_uri=DP_MSE.camera_lens_type, domain=None, range=Optional[str])

slots.triangulation_angle = Slot(uri=DP_MSE.triangulation_angle, name="triangulation_angle", curie=DP_MSE.curie('triangulation_angle'),
                   model_uri=DP_MSE.triangulation_angle, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.protective_window = Slot(uri=DP_MSE.protective_window, name="protective_window", curie=DP_MSE.curie('protective_window'),
                   model_uri=DP_MSE.protective_window, domain=None, range=Optional[str])

slots.verification_measurement = Slot(uri=DP_MSE.verification_measurement, name="verification_measurement", curie=DP_MSE.curie('verification_measurement'),
                   model_uri=DP_MSE.verification_measurement, domain=None, range=Optional[str])

slots.test_standard = Slot(uri=DCTERMS.conformsTo, name="test_standard", curie=DCTERMS.curie('conformsTo'),
                   model_uri=DP_MSE.test_standard, domain=None, range=Optional[Union[Union[dict, Standard], list[Union[dict, Standard]]]])

slots.test_rate_control = Slot(uri=DP_MSE.test_rate_control, name="test_rate_control", curie=DP_MSE.curie('test_rate_control'),
                   model_uri=DP_MSE.test_rate_control, domain=None, range=Optional[Union[str, "TestRateControlEnum"]])

slots.test_rate = Slot(uri=DP_MSE.test_rate, name="test_rate", curie=DP_MSE.curie('test_rate'),
                   model_uri=DP_MSE.test_rate, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.test_temperature = Slot(uri=DP_MSE.test_temperature, name="test_temperature", curie=DP_MSE.curie('test_temperature'),
                   model_uri=DP_MSE.test_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.rate_schedule = Slot(uri=DP_MSE.rate_schedule, name="rate_schedule", curie=DP_MSE.curie('rate_schedule'),
                   model_uri=DP_MSE.rate_schedule, domain=None, range=Optional[Union[Union[dict, RateSegment], list[Union[dict, RateSegment]]]])

slots.extensometer_gauge_length = Slot(uri=DP_MSE.extensometer_gauge_length, name="extensometer_gauge_length", curie=DP_MSE.curie('extensometer_gauge_length'),
                   model_uri=DP_MSE.extensometer_gauge_length, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.extensometer_removal_point = Slot(uri=DP_MSE.extensometer_removal_point, name="extensometer_removal_point", curie=DP_MSE.curie('extensometer_removal_point'),
                   model_uri=DP_MSE.extensometer_removal_point, domain=None, range=Optional[str])

slots.original_gauge_length = Slot(uri=DP_MSE.original_gauge_length, name="original_gauge_length", curie=DP_MSE.curie('original_gauge_length'),
                   model_uri=DP_MSE.original_gauge_length, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.laboratory = Slot(uri=DP_MSE.laboratory, name="laboratory", curie=DP_MSE.curie('laboratory'),
                   model_uri=DP_MSE.laboratory, domain=None, range=Optional[Union[dict, Agent]])

slots.number_of_specimens = Slot(uri=DP_MSE.number_of_specimens, name="number_of_specimens", curie=DP_MSE.curie('number_of_specimens'),
                   model_uri=DP_MSE.number_of_specimens, domain=None, range=Optional[int])

slots.test_validity = Slot(uri=DP_MSE.test_validity, name="test_validity", curie=DP_MSE.curie('test_validity'),
                   model_uri=DP_MSE.test_validity, domain=None, range=Optional[Union[str, "TestValidityEnum"]])

slots.laboratory_temperature = Slot(uri=DP_MSE.laboratory_temperature, name="laboratory_temperature", curie=DP_MSE.curie('laboratory_temperature'),
                   model_uri=DP_MSE.laboratory_temperature, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.analysis_software = Slot(uri=DP_MSE.analysis_software, name="analysis_software", curie=DP_MSE.curie('analysis_software'),
                   model_uri=DP_MSE.analysis_software, domain=None, range=Optional[str])

slots.hot_measurement_conditions = Slot(uri=DP_MSE.hot_measurement_conditions, name="hot_measurement_conditions", curie=DP_MSE.curie('hot_measurement_conditions'),
                   model_uri=DP_MSE.hot_measurement_conditions, domain=None, range=Optional[Union[dict, HotMeasurementConditions]])

slots.residual_stress_results = Slot(uri=DP_MSE.residual_stress_results, name="residual_stress_results", curie=DP_MSE.curie('residual_stress_results'),
                   model_uri=DP_MSE.residual_stress_results, domain=None, range=Optional[Union[Union[dict, ResidualStressResult], list[Union[dict, ResidualStressResult]]]])

slots.test_level = Slot(uri=DP_MSE.test_level, name="test_level", curie=DP_MSE.curie('test_level'),
                   model_uri=DP_MSE.test_level, domain=None, range=Optional[Union[str, "TribologicalTestCategoryEnum"]])

slots.represented_component = Slot(uri=DP_MSE.represented_component, name="represented_component", curie=DP_MSE.curie('represented_component'),
                   model_uri=DP_MSE.represented_component, domain=None, range=Optional[str])

slots.transfer_rule = Slot(uri=DP_MSE.transfer_rule, name="transfer_rule", curie=DP_MSE.curie('transfer_rule'),
                   model_uri=DP_MSE.transfer_rule, domain=None, range=Optional[str])

slots.lubricant = Slot(uri=DP_MSE.lubricant, name="lubricant", curie=DP_MSE.curie('lubricant'),
                   model_uri=DP_MSE.lubricant, domain=None, range=Optional[Union[str, LubricantId]])

slots.lubrication_method = Slot(uri=DP_MSE.lubrication_method, name="lubrication_method", curie=DP_MSE.curie('lubrication_method'),
                   model_uri=DP_MSE.lubrication_method, domain=None, range=Optional[Union[str, "LubricationMethodEnum"]])

slots.lubricant_quantity = Slot(uri=DP_MSE.lubricant_quantity, name="lubricant_quantity", curie=DP_MSE.curie('lubricant_quantity'),
                   model_uri=DP_MSE.lubricant_quantity, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.load_stages = Slot(uri=DP_MSE.load_stages, name="load_stages", curie=DP_MSE.curie('load_stages'),
                   model_uri=DP_MSE.load_stages, domain=None, range=Optional[Union[Union[dict, LoadStage], list[Union[dict, LoadStage]]]])

slots.stop_criterion = Slot(uri=DP_MSE.stop_criterion, name="stop_criterion", curie=DP_MSE.curie('stop_criterion'),
                   model_uri=DP_MSE.stop_criterion, domain=None, range=Optional[str])

slots.termination_reason = Slot(uri=DP_MSE.termination_reason, name="termination_reason", curie=DP_MSE.curie('termination_reason'),
                   model_uri=DP_MSE.termination_reason, domain=None, range=Optional[Union[str, "TerminationReasonEnum"]])

slots.test_atmosphere = Slot(uri=DP_MSE.test_atmosphere, name="test_atmosphere", curie=DP_MSE.curie('test_atmosphere'),
                   model_uri=DP_MSE.test_atmosphere, domain=None, range=Optional[Union[Union[dict, QualitativeAttribute], list[Union[dict, QualitativeAttribute]]]])

slots.test_chamber_pressure = Slot(uri=DP_MSE.test_chamber_pressure, name="test_chamber_pressure", curie=DP_MSE.curie('test_chamber_pressure'),
                   model_uri=DP_MSE.test_chamber_pressure, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.specimen_conditioning = Slot(uri=DP_MSE.specimen_conditioning, name="specimen_conditioning", curie=DP_MSE.curie('specimen_conditioning'),
                   model_uri=DP_MSE.specimen_conditioning, domain=None, range=Optional[str])

slots.test_assembly = Slot(uri=DP_MSE.test_assembly, name="test_assembly", curie=DP_MSE.curie('test_assembly'),
                   model_uri=DP_MSE.test_assembly, domain=None, range=Optional[Union[dict, TestAssembly]])

slots.is_running_in = Slot(uri=DP_MSE.is_running_in, name="is_running_in", curie=DP_MSE.curie('is_running_in'),
                   model_uri=DP_MSE.is_running_in, domain=None, range=Optional[Union[bool, Bool]])

slots.stage_load = Slot(uri=DP_MSE.stage_load, name="stage_load", curie=DP_MSE.curie('stage_load'),
                   model_uri=DP_MSE.stage_load, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.stage_speed = Slot(uri=DP_MSE.stage_speed, name="stage_speed", curie=DP_MSE.curie('stage_speed'),
                   model_uri=DP_MSE.stage_speed, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.stage_duration = Slot(uri=DP_MSE.stage_duration, name="stage_duration", curie=DP_MSE.curie('stage_duration'),
                   model_uri=DP_MSE.stage_duration, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.evaluation_window = Slot(uri=DP_MSE.evaluation_window, name="evaluation_window", curie=DP_MSE.curie('evaluation_window'),
                   model_uri=DP_MSE.evaluation_window, domain=None, range=Optional[str])

slots.test_part = Slot(uri=DP_MSE.test_part, name="test_part", curie=DP_MSE.curie('test_part'),
                   model_uri=DP_MSE.test_part, domain=None, range=Optional[Union[str, WorkpieceId]])

slots.standard_parts = Slot(uri=DP_MSE.standard_parts, name="standard_parts", curie=DP_MSE.curie('standard_parts'),
                   model_uri=DP_MSE.standard_parts, domain=None, range=Optional[Union[str, list[str]]])

slots.part_modifications = Slot(uri=DP_MSE.part_modifications, name="part_modifications", curie=DP_MSE.curie('part_modifications'),
                   model_uri=DP_MSE.part_modifications, domain=None, range=Optional[str])

slots.mounting_position = Slot(uri=DP_MSE.mounting_position, name="mounting_position", curie=DP_MSE.curie('mounting_position'),
                   model_uri=DP_MSE.mounting_position, domain=None, range=Optional[str])

slots.hardness_scale = Slot(uri=DP_MSE.hardness_scale, name="hardness_scale", curie=DP_MSE.curie('hardness_scale'),
                   model_uri=DP_MSE.hardness_scale, domain=None, range=Optional[Union[str, "HardnessScaleEnum"]])

slots.test_force = Slot(uri=DP_MSE.test_force, name="test_force", curie=DP_MSE.curie('test_force'),
                   model_uri=DP_MSE.test_force, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.dwell_time = Slot(uri=DP_MSE.dwell_time, name="dwell_time", curie=DP_MSE.curie('dwell_time'),
                   model_uri=DP_MSE.dwell_time, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.indent_spacing = Slot(uri=DP_MSE.indent_spacing, name="indent_spacing", curie=DP_MSE.curie('indent_spacing'),
                   model_uri=DP_MSE.indent_spacing, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.indentation_pattern = Slot(uri=DP_MSE.indentation_pattern, name="indentation_pattern", curie=DP_MSE.curie('indentation_pattern'),
                   model_uri=DP_MSE.indentation_pattern, domain=None, range=Optional[Union[str, "IndentationPatternEnum"]])

slots.number_of_indents = Slot(uri=DP_MSE.number_of_indents, name="number_of_indents", curie=DP_MSE.curie('number_of_indents'),
                   model_uri=DP_MSE.number_of_indents, domain=None, range=Optional[int])

slots.indenter_type = Slot(uri=DP_MSE.indenter_type, name="indenter_type", curie=DP_MSE.curie('indenter_type'),
                   model_uri=DP_MSE.indenter_type, domain=None, range=Optional[Union[str, "IndenterTypeEnum"]])

slots.loading_type = Slot(uri=DP_MSE.loading_type, name="loading_type", curie=DP_MSE.curie('loading_type'),
                   model_uri=DP_MSE.loading_type, domain=None, range=Optional[Union[str, "LoadingTypeEnum"]])

slots.fatigue_control_mode = Slot(uri=DP_MSE.fatigue_control_mode, name="fatigue_control_mode", curie=DP_MSE.curie('fatigue_control_mode'),
                   model_uri=DP_MSE.fatigue_control_mode, domain=None, range=Optional[Union[str, "ControlTypeEnum"]])

slots.load_ratio = Slot(uri=DP_MSE.load_ratio, name="load_ratio", curie=DP_MSE.curie('load_ratio'),
                   model_uri=DP_MSE.load_ratio, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.test_frequency = Slot(uri=DP_MSE.test_frequency, name="test_frequency", curie=DP_MSE.curie('test_frequency'),
                   model_uri=DP_MSE.test_frequency, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.waveform = Slot(uri=DP_MSE.waveform, name="waveform", curie=DP_MSE.curie('waveform'),
                   model_uri=DP_MSE.waveform, domain=None, range=Optional[Union[str, "WaveformEnum"]])

slots.runout_limit = Slot(uri=DP_MSE.runout_limit, name="runout_limit", curie=DP_MSE.curie('runout_limit'),
                   model_uri=DP_MSE.runout_limit, domain=None, range=Optional[int])

slots.failure_criterion = Slot(uri=DP_MSE.failure_criterion, name="failure_criterion", curie=DP_MSE.curie('failure_criterion'),
                   model_uri=DP_MSE.failure_criterion, domain=None, range=Optional[str])

slots.stress_amplitude = Slot(uri=DP_MSE.stress_amplitude, name="stress_amplitude", curie=DP_MSE.curie('stress_amplitude'),
                   model_uri=DP_MSE.stress_amplitude, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.load_level_basis = Slot(uri=DP_MSE.load_level_basis, name="load_level_basis", curie=DP_MSE.curie('load_level_basis'),
                   model_uri=DP_MSE.load_level_basis, domain=None, range=Optional[str])

slots.notch_geometry = Slot(uri=DP_MSE.notch_geometry, name="notch_geometry", curie=DP_MSE.curie('notch_geometry'),
                   model_uri=DP_MSE.notch_geometry, domain=None, range=Optional[str])

slots.initial_crack_length = Slot(uri=DP_MSE.initial_crack_length, name="initial_crack_length", curie=DP_MSE.curie('initial_crack_length'),
                   model_uri=DP_MSE.initial_crack_length, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.crack_length_method = Slot(uri=DP_MSE.crack_length_method, name="crack_length_method", curie=DP_MSE.curie('crack_length_method'),
                   model_uri=DP_MSE.crack_length_method, domain=None, range=Optional[Union[str, "CrackLengthMethodEnum"]])

slots.sem_working_distance = Slot(uri=DP_MSE.sem_working_distance, name="sem_working_distance", curie=DP_MSE.curie('sem_working_distance'),
                   model_uri=DP_MSE.sem_working_distance, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.probe_current = Slot(uri=DP_MSE.probe_current, name="probe_current", curie=DP_MSE.curie('probe_current'),
                   model_uri=DP_MSE.probe_current, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.detector_type = Slot(uri=DP_MSE.detector_type, name="detector_type", curie=DP_MSE.curie('detector_type'),
                   model_uri=DP_MSE.detector_type, domain=None, range=Optional[Union[Union[str, "DetectorEnum"], list[Union[str, "DetectorEnum"]]]])

slots.magnification = Slot(uri=DP_MSE.magnification, name="magnification", curie=DP_MSE.curie('magnification'),
                   model_uri=DP_MSE.magnification, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.eds_quantification = Slot(uri=DP_MSE.eds_quantification, name="eds_quantification", curie=DP_MSE.curie('eds_quantification'),
                   model_uri=DP_MSE.eds_quantification, domain=None, range=Optional[str])

slots.ebsd_step_size = Slot(uri=DP_MSE.ebsd_step_size, name="ebsd_step_size", curie=DP_MSE.curie('ebsd_step_size'),
                   model_uri=DP_MSE.ebsd_step_size, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.ebsd_scan_area = Slot(uri=DP_MSE.ebsd_scan_area, name="ebsd_scan_area", curie=DP_MSE.curie('ebsd_scan_area'),
                   model_uri=DP_MSE.ebsd_scan_area, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.ebsd_binning = Slot(uri=DP_MSE.ebsd_binning, name="ebsd_binning", curie=DP_MSE.curie('ebsd_binning'),
                   model_uri=DP_MSE.ebsd_binning, domain=None, range=Optional[str])

slots.grain_boundary_threshold = Slot(uri=DP_MSE.grain_boundary_threshold, name="grain_boundary_threshold", curie=DP_MSE.curie('grain_boundary_threshold'),
                   model_uri=DP_MSE.grain_boundary_threshold, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.ebsd_cleanup = Slot(uri=DP_MSE.ebsd_cleanup, name="ebsd_cleanup", curie=DP_MSE.curie('ebsd_cleanup'),
                   model_uri=DP_MSE.ebsd_cleanup, domain=None, range=Optional[str])

slots.radiation_source = Slot(uri=DP_MSE.radiation_source, name="radiation_source", curie=DP_MSE.curie('radiation_source'),
                   model_uri=DP_MSE.radiation_source, domain=None, range=Optional[str])

slots.tube_voltage = Slot(uri=DP_MSE.tube_voltage, name="tube_voltage", curie=DP_MSE.curie('tube_voltage'),
                   model_uri=DP_MSE.tube_voltage, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.tube_current = Slot(uri=DP_MSE.tube_current, name="tube_current", curie=DP_MSE.curie('tube_current'),
                   model_uri=DP_MSE.tube_current, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.scan_range_2theta = Slot(uri=DP_MSE.scan_range_2theta, name="scan_range_2theta", curie=DP_MSE.curie('scan_range_2theta'),
                   model_uri=DP_MSE.scan_range_2theta, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.step_width = Slot(uri=DP_MSE.step_width, name="step_width", curie=DP_MSE.curie('step_width'),
                   model_uri=DP_MSE.step_width, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.counting_time = Slot(uri=DP_MSE.counting_time, name="counting_time", curie=DP_MSE.curie('counting_time'),
                   model_uri=DP_MSE.counting_time, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.beam_spot_size = Slot(uri=DP_MSE.beam_spot_size, name="beam_spot_size", curie=DP_MSE.curie('beam_spot_size'),
                   model_uri=DP_MSE.beam_spot_size, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.phase_quantification_method = Slot(uri=DP_MSE.phase_quantification_method, name="phase_quantification_method", curie=DP_MSE.curie('phase_quantification_method'),
                   model_uri=DP_MSE.phase_quantification_method, domain=None, range=Optional[Union[str, "PhaseQuantificationEnum"]])

slots.reference_database = Slot(uri=DP_MSE.reference_database, name="reference_database", curie=DP_MSE.curie('reference_database'),
                   model_uri=DP_MSE.reference_database, domain=None, range=Optional[str])

slots.texture_measurement_ranges = Slot(uri=DP_MSE.texture_measurement_ranges, name="texture_measurement_ranges", curie=DP_MSE.curie('texture_measurement_ranges'),
                   model_uri=DP_MSE.texture_measurement_ranges, domain=None, range=Optional[str])

slots.stress_measurement_method = Slot(uri=DP_MSE.stress_measurement_method, name="stress_measurement_method", curie=DP_MSE.curie('stress_measurement_method'),
                   model_uri=DP_MSE.stress_measurement_method, domain=None, range=Optional[str])

slots.measured_reflection = Slot(uri=DP_MSE.measured_reflection, name="measured_reflection", curie=DP_MSE.curie('measured_reflection'),
                   model_uri=DP_MSE.measured_reflection, domain=None, range=Optional[str])

slots.diffraction_elastic_constants = Slot(uri=DP_MSE.diffraction_elastic_constants, name="diffraction_elastic_constants", curie=DP_MSE.curie('diffraction_elastic_constants'),
                   model_uri=DP_MSE.diffraction_elastic_constants, domain=None, range=Optional[str])

slots.irradiated_area = Slot(uri=DP_MSE.irradiated_area, name="irradiated_area", curie=DP_MSE.curie('irradiated_area'),
                   model_uri=DP_MSE.irradiated_area, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.energy_dispersive_settings = Slot(uri=DP_MSE.energy_dispersive_settings, name="energy_dispersive_settings", curie=DP_MSE.curie('energy_dispersive_settings'),
                   model_uri=DP_MSE.energy_dispersive_settings, domain=None, range=Optional[Union[dict, EnergyDispersiveDiffractionSettings]])

slots.voxel_size = Slot(uri=DP_MSE.voxel_size, name="voxel_size", curie=DP_MSE.curie('voxel_size'),
                   model_uri=DP_MSE.voxel_size, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.detection_threshold = Slot(uri=DP_MSE.detection_threshold, name="detection_threshold", curie=DP_MSE.curie('detection_threshold'),
                   model_uri=DP_MSE.detection_threshold, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.inspected_volume = Slot(uri=DP_MSE.inspected_volume, name="inspected_volume", curie=DP_MSE.curie('inspected_volume'),
                   model_uri=DP_MSE.inspected_volume, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.segmentation_method = Slot(uri=DP_MSE.segmentation_method, name="segmentation_method", curie=DP_MSE.curie('segmentation_method'),
                   model_uri=DP_MSE.segmentation_method, domain=None, range=Optional[str])

slots.reconstruction_software = Slot(uri=DP_MSE.reconstruction_software, name="reconstruction_software", curie=DP_MSE.curie('reconstruction_software'),
                   model_uri=DP_MSE.reconstruction_software, domain=None, range=Optional[str])

slots.xray_prefilter = Slot(uri=DP_MSE.xray_prefilter, name="xray_prefilter", curie=DP_MSE.curie('xray_prefilter'),
                   model_uri=DP_MSE.xray_prefilter, domain=None, range=Optional[str])

slots.focal_spot_size = Slot(uri=DP_MSE.focal_spot_size, name="focal_spot_size", curie=DP_MSE.curie('focal_spot_size'),
                   model_uri=DP_MSE.focal_spot_size, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.number_of_projections = Slot(uri=DP_MSE.number_of_projections, name="number_of_projections", curie=DP_MSE.curie('number_of_projections'),
                   model_uri=DP_MSE.number_of_projections, domain=None, range=Optional[int])

slots.surface_determination_method = Slot(uri=DP_MSE.surface_determination_method, name="surface_determination_method", curie=DP_MSE.curie('surface_determination_method'),
                   model_uri=DP_MSE.surface_determination_method, domain=None, range=Optional[str])

slots.scale_correction = Slot(uri=DP_MSE.scale_correction, name="scale_correction", curie=DP_MSE.curie('scale_correction'),
                   model_uri=DP_MSE.scale_correction, domain=None, range=Optional[str])

slots.beam_hardening_correction = Slot(uri=DP_MSE.beam_hardening_correction, name="beam_hardening_correction", curie=DP_MSE.curie('beam_hardening_correction'),
                   model_uri=DP_MSE.beam_hardening_correction, domain=None, range=Optional[str])

slots.surrounding_material_thickness = Slot(uri=DP_MSE.surrounding_material_thickness, name="surrounding_material_thickness", curie=DP_MSE.curie('surrounding_material_thickness'),
                   model_uri=DP_MSE.surrounding_material_thickness, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.analysis_method = Slot(uri=DP_MSE.analysis_method, name="analysis_method", curie=DP_MSE.curie('analysis_method'),
                   model_uri=DP_MSE.analysis_method, domain=None, range=Optional[Union[str, "CompositionMethodEnum"]])

slots.quantification_basis = Slot(uri=DP_MSE.quantification_basis, name="quantification_basis", curie=DP_MSE.curie('quantification_basis'),
                   model_uri=DP_MSE.quantification_basis, domain=None, range=Optional[Union[str, "CompositionBasisEnum"]])

slots.analysed_elements = Slot(uri=DP_MSE.analysed_elements, name="analysed_elements", curie=DP_MSE.curie('analysed_elements'),
                   model_uri=DP_MSE.analysed_elements, domain=None, range=Optional[Union[str, list[str]]])

slots.workpiece_temperature_at_measurement = Slot(uri=DP_MSE.workpiece_temperature_at_measurement, name="workpiece_temperature_at_measurement", curie=DP_MSE.curie('workpiece_temperature_at_measurement'),
                   model_uri=DP_MSE.workpiece_temperature_at_measurement, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.time_after_previous_step = Slot(uri=DP_MSE.time_after_previous_step, name="time_after_previous_step", curie=DP_MSE.curie('time_after_previous_step'),
                   model_uri=DP_MSE.time_after_previous_step, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.refractive_index_field_handling = Slot(uri=DP_MSE.refractive_index_field_handling, name="refractive_index_field_handling", curie=DP_MSE.curie('refractive_index_field_handling'),
                   model_uri=DP_MSE.refractive_index_field_handling, domain=None, range=Optional[str])

slots.shrinkage_correction = Slot(uri=DP_MSE.shrinkage_correction, name="shrinkage_correction", curie=DP_MSE.curie('shrinkage_correction'),
                   model_uri=DP_MSE.shrinkage_correction, domain=None, range=Optional[str])

slots.stress_kind = Slot(uri=DP_MSE.stress_kind, name="stress_kind", curie=DP_MSE.curie('stress_kind'),
                   model_uri=DP_MSE.stress_kind, domain=None, range=Optional[Union[str, "ResidualStressKindEnum"]])

slots.stress_component = Slot(uri=DP_MSE.stress_component, name="stress_component", curie=DP_MSE.curie('stress_component'),
                   model_uri=DP_MSE.stress_component, domain=None, range=Optional[str])

slots.information_depth = Slot(uri=DP_MSE.information_depth, name="information_depth", curie=DP_MSE.curie('information_depth'),
                   model_uri=DP_MSE.information_depth, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.information_depth_definition = Slot(uri=DP_MSE.information_depth_definition, name="information_depth_definition", curie=DP_MSE.curie('information_depth_definition'),
                   model_uri=DP_MSE.information_depth_definition, domain=None, range=Optional[str])

slots.layer_removal_correction = Slot(uri=DP_MSE.layer_removal_correction, name="layer_removal_correction", curie=DP_MSE.curie('layer_removal_correction'),
                   model_uri=DP_MSE.layer_removal_correction, domain=None, range=Optional[str])

slots.prior_load_cycles = Slot(uri=DP_MSE.prior_load_cycles, name="prior_load_cycles", curie=DP_MSE.curie('prior_load_cycles'),
                   model_uri=DP_MSE.prior_load_cycles, domain=None, range=Optional[int])

slots.prior_stress_amplitude = Slot(uri=DP_MSE.prior_stress_amplitude, name="prior_stress_amplitude", curie=DP_MSE.curie('prior_stress_amplitude'),
                   model_uri=DP_MSE.prior_stress_amplitude, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.fixed_diffraction_angle = Slot(uri=DP_MSE.fixed_diffraction_angle, name="fixed_diffraction_angle", curie=DP_MSE.curie('fixed_diffraction_angle'),
                   model_uri=DP_MSE.fixed_diffraction_angle, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.beam_optics = Slot(uri=DP_MSE.beam_optics, name="beam_optics", curie=DP_MSE.curie('beam_optics'),
                   model_uri=DP_MSE.beam_optics, domain=None, range=Optional[str])

slots.energy_detector = Slot(uri=DP_MSE.energy_detector, name="energy_detector", curie=DP_MSE.curie('energy_detector'),
                   model_uri=DP_MSE.energy_detector, domain=None, range=Optional[str])

slots.detector_dead_time = Slot(uri=DP_MSE.detector_dead_time, name="detector_dead_time", curie=DP_MSE.curie('detector_dead_time'),
                   model_uri=DP_MSE.detector_dead_time, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.energy_calibration = Slot(uri=DP_MSE.energy_calibration, name="energy_calibration", curie=DP_MSE.curie('energy_calibration'),
                   model_uri=DP_MSE.energy_calibration, domain=None, range=Optional[str])

slots.evaluated_reflections = Slot(uri=DP_MSE.evaluated_reflections, name="evaluated_reflections", curie=DP_MSE.curie('evaluated_reflections'),
                   model_uri=DP_MSE.evaluated_reflections, domain=None, range=Optional[Union[str, list[str]]])

slots.rosette_type = Slot(uri=DP_MSE.rosette_type, name="rosette_type", curie=DP_MSE.curie('rosette_type'),
                   model_uri=DP_MSE.rosette_type, domain=None, range=Optional[str])

slots.gauge_application = Slot(uri=DP_MSE.gauge_application, name="gauge_application", curie=DP_MSE.curie('gauge_application'),
                   model_uri=DP_MSE.gauge_application, domain=None, range=Optional[str])

slots.hole_diameter = Slot(uri=DP_MSE.hole_diameter, name="hole_diameter", curie=DP_MSE.curie('hole_diameter'),
                   model_uri=DP_MSE.hole_diameter, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.drilling_tool = Slot(uri=DP_MSE.drilling_tool, name="drilling_tool", curie=DP_MSE.curie('drilling_tool'),
                   model_uri=DP_MSE.drilling_tool, domain=None, range=Optional[str])

slots.depth_increments = Slot(uri=DP_MSE.depth_increments, name="depth_increments", curie=DP_MSE.curie('depth_increments'),
                   model_uri=DP_MSE.depth_increments, domain=None, range=Optional[str])

slots.zero_depth_method = Slot(uri=DP_MSE.zero_depth_method, name="zero_depth_method", curie=DP_MSE.curie('zero_depth_method'),
                   model_uri=DP_MSE.zero_depth_method, domain=None, range=Optional[str])

slots.stress_evaluation_method = Slot(uri=DP_MSE.stress_evaluation_method, name="stress_evaluation_method", curie=DP_MSE.curie('stress_evaluation_method'),
                   model_uri=DP_MSE.stress_evaluation_method, domain=None, range=Optional[str])

slots.apparent_strain_compensation = Slot(uri=DP_MSE.apparent_strain_compensation, name="apparent_strain_compensation", curie=DP_MSE.curie('apparent_strain_compensation'),
                   model_uri=DP_MSE.apparent_strain_compensation, domain=None, range=Optional[str])

slots.ion_beam_voltage = Slot(uri=DP_MSE.ion_beam_voltage, name="ion_beam_voltage", curie=DP_MSE.curie('ion_beam_voltage'),
                   model_uri=DP_MSE.ion_beam_voltage, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.ion_beam_current = Slot(uri=DP_MSE.ion_beam_current, name="ion_beam_current", curie=DP_MSE.curie('ion_beam_current'),
                   model_uri=DP_MSE.ion_beam_current, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.milling_path = Slot(uri=DP_MSE.milling_path, name="milling_path", curie=DP_MSE.curie('milling_path'),
                   model_uri=DP_MSE.milling_path, domain=None, range=Optional[str])

slots.pillar_diameter = Slot(uri=DP_MSE.pillar_diameter, name="pillar_diameter", curie=DP_MSE.curie('pillar_diameter'),
                   model_uri=DP_MSE.pillar_diameter, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.trench_depth = Slot(uri=DP_MSE.trench_depth, name="trench_depth", curie=DP_MSE.curie('trench_depth'),
                   model_uri=DP_MSE.trench_depth, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.relief_measurement = Slot(uri=DP_MSE.relief_measurement, name="relief_measurement", curie=DP_MSE.curie('relief_measurement'),
                   model_uri=DP_MSE.relief_measurement, domain=None, range=Optional[str])

slots.switching_point = Slot(uri=DP_MSE.switching_point, name="switching_point", curie=DP_MSE.curie('switching_point'),
                   model_uri=DP_MSE.switching_point, domain=None, range=Optional[str])

slots.calibrated_model = Slot(uri=DP_MSE.calibrated_model, name="calibrated_model", curie=DP_MSE.curie('calibrated_model'),
                   model_uri=DP_MSE.calibrated_model, domain=None, range=Optional[str])

slots.calibrated_parameters = Slot(uri=DP_MSE.calibrated_parameters, name="calibrated_parameters", curie=DP_MSE.curie('calibrated_parameters'),
                   model_uri=DP_MSE.calibrated_parameters, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.calibration_experiment = Slot(uri=DP_MSE.calibration_experiment, name="calibration_experiment", curie=DP_MSE.curie('calibration_experiment'),
                   model_uri=DP_MSE.calibration_experiment, domain=None, range=Optional[Union[Union[str, DatasetId], list[Union[str, DatasetId]]]])

slots.fitting_method = Slot(uri=DP_MSE.fitting_method, name="fitting_method", curie=DP_MSE.curie('fitting_method'),
                   model_uri=DP_MSE.fitting_method, domain=None, range=Optional[str])

slots.uncertainty_method = Slot(uri=DP_MSE.uncertainty_method, name="uncertainty_method", curie=DP_MSE.curie('uncertainty_method'),
                   model_uri=DP_MSE.uncertainty_method, domain=None, range=Optional[str])

slots.model_kind = Slot(uri=DP_MSE.model_kind, name="model_kind", curie=DP_MSE.curie('model_kind'),
                   model_uri=DP_MSE.model_kind, domain=None, range=Optional[Union[dict, DefinedTerm]])

slots.simulation_software = Slot(uri=DP_MSE.simulation_software, name="simulation_software", curie=DP_MSE.curie('simulation_software'),
                   model_uri=DP_MSE.simulation_software, domain=None, range=Optional[str])

slots.discretisation = Slot(uri=DP_MSE.discretisation, name="discretisation", curie=DP_MSE.curie('discretisation'),
                   model_uri=DP_MSE.discretisation, domain=None, range=Optional[str])

slots.time_step = Slot(uri=DP_MSE.time_step, name="time_step", curie=DP_MSE.curie('time_step'),
                   model_uri=DP_MSE.time_step, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.heat_source_model = Slot(uri=DP_MSE.heat_source_model, name="heat_source_model", curie=DP_MSE.curie('heat_source_model'),
                   model_uri=DP_MSE.heat_source_model, domain=None, range=Optional[Union[dict, DefinedTerm]])

slots.heat_source_parameters = Slot(uri=DP_MSE.heat_source_parameters, name="heat_source_parameters", curie=DP_MSE.curie('heat_source_parameters'),
                   model_uri=DP_MSE.heat_source_parameters, domain=None, range=Optional[Union[Union[dict, Quantity], list[Union[dict, Quantity]]]])

slots.modelled_effects = Slot(uri=DP_MSE.modelled_effects, name="modelled_effects", curie=DP_MSE.curie('modelled_effects'),
                   model_uri=DP_MSE.modelled_effects, domain=None, range=Optional[str])

slots.boundary_conditions = Slot(uri=DP_MSE.boundary_conditions, name="boundary_conditions", curie=DP_MSE.curie('boundary_conditions'),
                   model_uri=DP_MSE.boundary_conditions, domain=None, range=Optional[str])

slots.initial_state = Slot(uri=DP_MSE.initial_state, name="initial_state", curie=DP_MSE.curie('initial_state'),
                   model_uri=DP_MSE.initial_state, domain=None, range=Optional[str])

slots.input_data_source = Slot(uri=DP_MSE.input_data_source, name="input_data_source", curie=DP_MSE.curie('input_data_source'),
                   model_uri=DP_MSE.input_data_source, domain=None, range=Optional[str])

slots.validation_kind = Slot(uri=DP_MSE.validation_kind, name="validation_kind", curie=DP_MSE.curie('validation_kind'),
                   model_uri=DP_MSE.validation_kind, domain=None, range=Optional[Union[dict[Union[str, DefinedTermId], Union[dict, DefinedTerm]], list[Union[dict, DefinedTerm]]]])

slots.validated_quantities = Slot(uri=DP_MSE.validated_quantities, name="validated_quantities", curie=DP_MSE.curie('validated_quantities'),
                   model_uri=DP_MSE.validated_quantities, domain=None, range=Optional[str])

slots.simulation_couplings = Slot(uri=DP_MSE.simulation_couplings, name="simulation_couplings", curie=DP_MSE.curie('simulation_couplings'),
                   model_uri=DP_MSE.simulation_couplings, domain=None, range=Optional[Union[Union[dict, SimulationCoupling], list[Union[dict, SimulationCoupling]]]])

slots.model_calibrations = Slot(uri=DP_MSE.model_calibrations, name="model_calibrations", curie=DP_MSE.curie('model_calibrations'),
                   model_uri=DP_MSE.model_calibrations, domain=None, range=Optional[Union[Union[str, ModelCalibrationId], list[Union[str, ModelCalibrationId]]]])

slots.upstream_result = Slot(uri=DP_MSE.upstream_result, name="upstream_result", curie=DP_MSE.curie('upstream_result'),
                   model_uri=DP_MSE.upstream_result, domain=None, range=Optional[Union[str, DatasetId]])

slots.transferred_quantity = Slot(uri=DP_MSE.transferred_quantity, name="transferred_quantity", curie=DP_MSE.curie('transferred_quantity'),
                   model_uri=DP_MSE.transferred_quantity, domain=None, range=Optional[Union[dict[Union[str, DefinedTermId], Union[dict, DefinedTerm]], list[Union[dict, DefinedTerm]]]])

slots.transfer_method = Slot(uri=DP_MSE.transfer_method, name="transfer_method", curie=DP_MSE.curie('transfer_method'),
                   model_uri=DP_MSE.transfer_method, domain=None, range=Optional[str])

slots.excitation_signal = Slot(uri=DP_MSE.excitation_signal, name="excitation_signal", curie=DP_MSE.curie('excitation_signal'),
                   model_uri=DP_MSE.excitation_signal, domain=None, range=Optional[str])

slots.operating_point = Slot(uri=DP_MSE.operating_point, name="operating_point", curie=DP_MSE.curie('operating_point'),
                   model_uri=DP_MSE.operating_point, domain=None, range=Optional[str])

slots.model_structure = Slot(uri=DP_MSE.model_structure, name="model_structure", curie=DP_MSE.curie('model_structure'),
                   model_uri=DP_MSE.model_structure, domain=None, range=Optional[Union[dict, DefinedTerm]])

slots.model_order = Slot(uri=DP_MSE.model_order, name="model_order", curie=DP_MSE.curie('model_order'),
                   model_uri=DP_MSE.model_order, domain=None, range=Optional[int])

slots.identification_mode = Slot(uri=DP_MSE.identification_mode, name="identification_mode", curie=DP_MSE.curie('identification_mode'),
                   model_uri=DP_MSE.identification_mode, domain=None, range=Optional[str])

slots.access_URL = Slot(uri=DCAT.accessURL, name="access_URL", curie=DCAT.curie('accessURL'),
                   model_uri=DP_MSE.access_URL, domain=None, range=Optional[str])

slots.access_rights = Slot(uri=DCTERMS.accessRights, name="access_rights", curie=DCTERMS.curie('accessRights'),
                   model_uri=DP_MSE.access_rights, domain=None, range=Optional[str])

slots.access_service = Slot(uri=DCAT.accessService, name="access_service", curie=DCAT.curie('accessService'),
                   model_uri=DP_MSE.access_service, domain=None, range=Optional[str])

slots.algorithm = Slot(uri=SPDX.algorithm, name="algorithm", curie=SPDX.curie('algorithm'),
                   model_uri=DP_MSE.algorithm, domain=None, range=Optional[str])

slots.applicable_legislation = Slot(uri=DCATAP.applicableLegislation, name="applicable_legislation", curie=DCATAP.curie('applicableLegislation'),
                   model_uri=DP_MSE.applicable_legislation, domain=None, range=Optional[str])

slots.application_profile = Slot(uri=DCTERMS.conformsTo, name="application_profile", curie=DCTERMS.curie('conformsTo'),
                   model_uri=DP_MSE.application_profile, domain=None, range=Optional[str])

slots.availability = Slot(uri=DCATAP.availability, name="availability", curie=DCATAP.curie('availability'),
                   model_uri=DP_MSE.availability, domain=None, range=Optional[str])

slots.bbox = Slot(uri=DCAT.bbox, name="bbox", curie=DCAT.curie('bbox'),
                   model_uri=DP_MSE.bbox, domain=None, range=Optional[str])

slots.beginning = Slot(uri=TIME.hasBeginning, name="beginning", curie=TIME.curie('hasBeginning'),
                   model_uri=DP_MSE.beginning, domain=None, range=Optional[str])

slots.byte_size = Slot(uri=DCAT.byteSize, name="byte_size", curie=DCAT.curie('byteSize'),
                   model_uri=DP_MSE.byte_size, domain=None, range=Optional[str])

slots.carried_out_by = Slot(uri=PROV.wasAssociatedWith, name="carried_out_by", curie=PROV.curie('wasAssociatedWith'),
                   model_uri=DP_MSE.carried_out_by, domain=None, range=Optional[Union[dict[Union[str, AgenticEntityId], Union[dict, AgenticEntity]], list[Union[dict, AgenticEntity]]]])

slots.catalogue = Slot(uri=DCAT.catalog, name="catalogue", curie=DCAT.curie('catalog'),
                   model_uri=DP_MSE.catalogue, domain=None, range=Optional[str])

slots.centroid = Slot(uri=DCAT.centroid, name="centroid", curie=DCAT.curie('centroid'),
                   model_uri=DP_MSE.centroid, domain=None, range=Optional[str])

slots.change_type = Slot(uri=ADMS.status, name="change_type", curie=ADMS.curie('status'),
                   model_uri=DP_MSE.change_type, domain=None, range=Optional[str])

slots.checksum = Slot(uri=SPDX.checksum, name="checksum", curie=SPDX.curie('checksum'),
                   model_uri=DP_MSE.checksum, domain=None, range=Optional[str])

slots.checksum_value = Slot(uri=SPDX.checksumValue, name="checksum_value", curie=SPDX.curie('checksumValue'),
                   model_uri=DP_MSE.checksum_value, domain=None, range=Optional[str])

slots.compression_format = Slot(uri=DCAT.compressFormat, name="compression_format", curie=DCAT.curie('compressFormat'),
                   model_uri=DP_MSE.compression_format, domain=None, range=Optional[str])

slots.conforms_to = Slot(uri=DCTERMS.conformsTo, name="conforms_to", curie=DCTERMS.curie('conformsTo'),
                   model_uri=DP_MSE.conforms_to, domain=None, range=Optional[str])

slots.contact_point = Slot(uri=DCAT.contactPoint, name="contact_point", curie=DCAT.curie('contactPoint'),
                   model_uri=DP_MSE.contact_point, domain=None, range=Optional[str])

slots.creator = Slot(uri=DCTERMS.creator, name="creator", curie=DCTERMS.curie('creator'),
                   model_uri=DP_MSE.creator, domain=None, range=Optional[str])

slots.dataset_distribution = Slot(uri=DCAT.distribution, name="dataset_distribution", curie=DCAT.curie('distribution'),
                   model_uri=DP_MSE.dataset_distribution, domain=None, range=Optional[str])

slots.description = Slot(uri=DCTERMS.description, name="description", curie=DCTERMS.curie('description'),
                   model_uri=DP_MSE.description, domain=None, range=Optional[str])

slots.documentation = Slot(uri=FOAF.page, name="documentation", curie=FOAF.curie('page'),
                   model_uri=DP_MSE.documentation, domain=None, range=Optional[str])

slots.download_URL = Slot(uri=DCAT.downloadURL, name="download_URL", curie=DCAT.curie('downloadURL'),
                   model_uri=DP_MSE.download_URL, domain=None, range=Optional[str])

slots.end = Slot(uri=TIME.hasEnd, name="end", curie=TIME.curie('hasEnd'),
                   model_uri=DP_MSE.end, domain=None, range=Optional[str])

slots.end_date = Slot(uri=DCAT.endDate, name="end_date", curie=DCAT.curie('endDate'),
                   model_uri=DP_MSE.end_date, domain=None, range=Optional[str])

slots.endpoint_URL = Slot(uri=DCAT.endpointURL, name="endpoint_URL", curie=DCAT.curie('endpointURL'),
                   model_uri=DP_MSE.endpoint_URL, domain=None, range=Optional[str])

slots.endpoint_description = Slot(uri=DCAT.endpointDescription, name="endpoint_description", curie=DCAT.curie('endpointDescription'),
                   model_uri=DP_MSE.endpoint_description, domain=None, range=Optional[str])

slots.evaluated_activity = Slot(uri=PROV.wasInformedBy, name="evaluated_activity", curie=PROV.curie('wasInformedBy'),
                   model_uri=DP_MSE.evaluated_activity, domain=None, range=Optional[Union[dict[Union[str, EvaluatedActivityId], Union[dict, EvaluatedActivity]], list[Union[dict, EvaluatedActivity]]]])

slots.evaluated_entity = Slot(uri=PROV.used, name="evaluated_entity", curie=PROV.curie('used'),
                   model_uri=DP_MSE.evaluated_entity, domain=None, range=Optional[Union[dict[Union[str, EvaluatedEntityId], Union[dict, EvaluatedEntity]], list[Union[dict, EvaluatedEntity]]]])

slots.format = Slot(uri=DCTERMS.format, name="format", curie=DCTERMS.curie('format'),
                   model_uri=DP_MSE.format, domain=None, range=Optional[str])

slots.frequency = Slot(uri=DCTERMS.accrualPeriodicity, name="frequency", curie=DCTERMS.curie('accrualPeriodicity'),
                   model_uri=DP_MSE.frequency, domain=None, range=Optional[str])

slots.geographical_coverage = Slot(uri=DCTERMS.spatial, name="geographical_coverage", curie=DCTERMS.curie('spatial'),
                   model_uri=DP_MSE.geographical_coverage, domain=None, range=Optional[str])

slots.geometry = Slot(uri=LOCN.geometry, name="geometry", curie=LOCN.curie('geometry'),
                   model_uri=DP_MSE.geometry, domain=None, range=Optional[str])

slots.had_input_activity = Slot(uri=PROV.wasInformedBy, name="had_input_activity", curie=PROV.curie('wasInformedBy'),
                   model_uri=DP_MSE.had_input_activity, domain=None, range=Optional[Union[dict[Union[str, ActivityId], Union[dict, Activity]], list[Union[dict, Activity]]]])

slots.had_input_entity = Slot(uri=PROV.used, name="had_input_entity", curie=PROV.curie('used'),
                   model_uri=DP_MSE.had_input_entity, domain=None, range=Optional[Union[dict[Union[str, EntityId], Union[dict, Entity]], list[Union[dict, Entity]]]])

slots.had_output_entity = Slot(uri=PROV.generated, name="had_output_entity", curie=PROV.curie('generated'),
                   model_uri=DP_MSE.had_output_entity, domain=None, range=Optional[Union[dict[Union[str, EntityId], Union[dict, Entity]], list[Union[dict, Entity]]]])

slots.had_role = Slot(uri=DCAT.hadRole, name="had_role", curie=DCAT.curie('hadRole'),
                   model_uri=DP_MSE.had_role, domain=None, range=Optional[str])

slots.has_dataset = Slot(uri=DCAT.dataset, name="has_dataset", curie=DCAT.curie('dataset'),
                   model_uri=DP_MSE.has_dataset, domain=None, range=Optional[str])

slots.has_part = Slot(uri=DCTERMS.hasPart, name="has_part", curie=DCTERMS.curie('hasPart'),
                   model_uri=DP_MSE.has_part, domain=None, range=Optional[Union[str, ActivityId]])

slots.has_policy = Slot(uri=ODRL.hasPolicy, name="has_policy", curie=ODRL.curie('hasPolicy'),
                   model_uri=DP_MSE.has_policy, domain=None, range=Optional[str])

slots.has_qualitative_attribute = Slot(uri=DCTERMS.relation, name="has_qualitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.has_qualitative_attribute, domain=None, range=Optional[Union[Union[dict, QualitativeAttribute], list[Union[dict, QualitativeAttribute]]]])

slots.has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.has_quantitative_attribute, domain=None, range=Optional[Union[Union[dict, QuantitativeAttribute], list[Union[dict, QuantitativeAttribute]]]])

slots.has_version = Slot(uri=DCAT.hasVersion, name="has_version", curie=DCAT.curie('hasVersion'),
                   model_uri=DP_MSE.has_version, domain=None, range=Optional[str])

slots.homepage = Slot(uri=FOAF.homepage, name="homepage", curie=FOAF.curie('homepage'),
                   model_uri=DP_MSE.homepage, domain=None, range=Optional[str])

slots.id = Slot(uri=DCATAP_PLUS.id, name="id", curie=DCATAP_PLUS.curie('id'),
                   model_uri=DP_MSE.id, domain=None, range=URIRef)

slots.identifier = Slot(uri=DCTERMS.identifier, name="identifier", curie=DCTERMS.curie('identifier'),
                   model_uri=DP_MSE.identifier, domain=None, range=Optional[str])

slots.in_series = Slot(uri=DCAT.inSeries, name="in_series", curie=DCAT.curie('inSeries'),
                   model_uri=DP_MSE.in_series, domain=None, range=Optional[str])

slots.is_about_activity = Slot(uri=DCTERMS.subject, name="is_about_activity", curie=DCTERMS.curie('subject'),
                   model_uri=DP_MSE.is_about_activity, domain=None, range=Optional[Union[dict[Union[str, EvaluatedActivityId], Union[dict, EvaluatedActivity]], list[Union[dict, EvaluatedActivity]]]])

slots.is_about_entity = Slot(uri=DCTERMS.subject, name="is_about_entity", curie=DCTERMS.curie('subject'),
                   model_uri=DP_MSE.is_about_entity, domain=None, range=Optional[Union[dict[Union[str, EvaluatedEntityId], Union[dict, EvaluatedEntity]], list[Union[dict, EvaluatedEntity]]]])

slots.is_referenced_by = Slot(uri=DCTERMS.isReferencedBy, name="is_referenced_by", curie=DCTERMS.curie('isReferencedBy'),
                   model_uri=DP_MSE.is_referenced_by, domain=None, range=Optional[str])

slots.keyword = Slot(uri=DCAT.keyword, name="keyword", curie=DCAT.curie('keyword'),
                   model_uri=DP_MSE.keyword, domain=None, range=Optional[str])

slots.landing_page = Slot(uri=DCAT.landingPage, name="landing_page", curie=DCAT.curie('landingPage'),
                   model_uri=DP_MSE.landing_page, domain=None, range=Optional[str])

slots.language = Slot(uri=DCTERMS.language, name="language", curie=DCTERMS.curie('language'),
                   model_uri=DP_MSE.language, domain=None, range=Optional[str])

slots.licence = Slot(uri=DCTERMS.license, name="licence", curie=DCTERMS.curie('license'),
                   model_uri=DP_MSE.licence, domain=None, range=Optional[str])

slots.linked_schemas = Slot(uri=DCTERMS.conformsTo, name="linked_schemas", curie=DCTERMS.curie('conformsTo'),
                   model_uri=DP_MSE.linked_schemas, domain=None, range=Optional[str])

slots.listing_date = Slot(uri=DCTERMS.issued, name="listing_date", curie=DCTERMS.curie('issued'),
                   model_uri=DP_MSE.listing_date, domain=None, range=Optional[str])

slots.media_type = Slot(uri=DCAT.mediaType, name="media_type", curie=DCAT.curie('mediaType'),
                   model_uri=DP_MSE.media_type, domain=None, range=Optional[str])

slots.modification_date = Slot(uri=DCTERMS.modified, name="modification_date", curie=DCTERMS.curie('modified'),
                   model_uri=DP_MSE.modification_date, domain=None, range=Optional[str])

slots.name = Slot(uri=FOAF.name, name="name", curie=FOAF.curie('name'),
                   model_uri=DP_MSE.name, domain=None, range=Optional[str])

slots.notation = Slot(uri=SKOS.notation, name="notation", curie=SKOS.curie('notation'),
                   model_uri=DP_MSE.notation, domain=None, range=Optional[str])

slots.occurred_in = Slot(uri=PROV.atLocation, name="occurred_in", curie=PROV.curie('atLocation'),
                   model_uri=DP_MSE.occurred_in, domain=None, range=Optional[Union[dict, Surrounding]])

slots.other_identifier = Slot(uri=ADMS.identifier, name="other_identifier", curie=ADMS.curie('identifier'),
                   model_uri=DP_MSE.other_identifier, domain=None, range=Optional[str])

slots.packaging_format = Slot(uri=DCAT.packageFormat, name="packaging_format", curie=DCAT.curie('packageFormat'),
                   model_uri=DP_MSE.packaging_format, domain=None, range=Optional[str])

slots.part_of = Slot(uri=DCTERMS.isPartOf, name="part_of", curie=DCTERMS.curie('isPartOf'),
                   model_uri=DP_MSE.part_of, domain=None, range=Optional[Union[str, ActivityId]])

slots.preferred_label = Slot(uri=SKOS.prefLabel, name="preferred_label", curie=SKOS.curie('prefLabel'),
                   model_uri=DP_MSE.preferred_label, domain=None, range=Optional[str])

slots.primary_topic = Slot(uri=FOAF.primaryTopic, name="primary_topic", curie=FOAF.curie('primaryTopic'),
                   model_uri=DP_MSE.primary_topic, domain=None, range=Optional[str])

slots.provenance = Slot(uri=DCTERMS.provenance, name="provenance", curie=DCTERMS.curie('provenance'),
                   model_uri=DP_MSE.provenance, domain=None, range=Optional[str])

slots.publisher = Slot(uri=DCTERMS.publisher, name="publisher", curie=DCTERMS.curie('publisher'),
                   model_uri=DP_MSE.publisher, domain=None, range=Optional[str])

slots.qualified_attribution = Slot(uri=PROV.qualifiedAttribution, name="qualified_attribution", curie=PROV.curie('qualifiedAttribution'),
                   model_uri=DP_MSE.qualified_attribution, domain=None, range=Optional[str])

slots.qualified_relation = Slot(uri=DCAT.qualifiedRelation, name="qualified_relation", curie=DCAT.curie('qualifiedRelation'),
                   model_uri=DP_MSE.qualified_relation, domain=None, range=Optional[str])

slots.rdf_type = Slot(uri=RDF.type, name="rdf_type", curie=RDF.curie('type'),
                   model_uri=DP_MSE.rdf_type, domain=None, range=Optional[Union[dict, DefinedTerm]])

slots.realized_plan = Slot(uri=PROV.used, name="realized_plan", curie=PROV.curie('used'),
                   model_uri=DP_MSE.realized_plan, domain=None, range=Optional[Union[dict, Plan]])

slots.record = Slot(uri=DCAT.record, name="record", curie=DCAT.curie('record'),
                   model_uri=DP_MSE.record, domain=None, range=Optional[str])

slots.related_resource = Slot(uri=DCTERMS.relation, name="related_resource", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.related_resource, domain=None, range=Optional[str])

slots.relation = Slot(uri=DCTERMS.relation, name="relation", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.relation, domain=None, range=Optional[str])

slots.release_date = Slot(uri=DCTERMS.issued, name="release_date", curie=DCTERMS.curie('issued'),
                   model_uri=DP_MSE.release_date, domain=None, range=Optional[str])

slots.rights = Slot(uri=DCTERMS.rights, name="rights", curie=DCTERMS.curie('rights'),
                   model_uri=DP_MSE.rights, domain=None, range=Optional[str])

slots.sample = Slot(uri=ADMS.sample, name="sample", curie=ADMS.curie('sample'),
                   model_uri=DP_MSE.sample, domain=None, range=Optional[str])

slots.serves_dataset = Slot(uri=DCAT.servesDataset, name="serves_dataset", curie=DCAT.curie('servesDataset'),
                   model_uri=DP_MSE.serves_dataset, domain=None, range=Optional[str])

slots.service = Slot(uri=DCAT.service, name="service", curie=DCAT.curie('service'),
                   model_uri=DP_MSE.service, domain=None, range=Optional[str])

slots.source = Slot(uri=DCTERMS.source, name="source", curie=DCTERMS.curie('source'),
                   model_uri=DP_MSE.source, domain=None, range=Optional[str])

slots.source_metadata = Slot(uri=DCTERMS.source, name="source_metadata", curie=DCTERMS.curie('source'),
                   model_uri=DP_MSE.source_metadata, domain=None, range=Optional[str])

slots.spatial_resolution = Slot(uri=DCAT.spatialResolutionInMeters, name="spatial_resolution", curie=DCAT.curie('spatialResolutionInMeters'),
                   model_uri=DP_MSE.spatial_resolution, domain=None, range=Optional[str])

slots.start_date = Slot(uri=DCAT.startDate, name="start_date", curie=DCAT.curie('startDate'),
                   model_uri=DP_MSE.start_date, domain=None, range=Optional[str])

slots.status = Slot(uri=ADMS.status, name="status", curie=ADMS.curie('status'),
                   model_uri=DP_MSE.status, domain=None, range=Optional[str])

slots.temporal_coverage = Slot(uri=DCTERMS.temporal, name="temporal_coverage", curie=DCTERMS.curie('temporal'),
                   model_uri=DP_MSE.temporal_coverage, domain=None, range=Optional[str])

slots.temporal_resolution = Slot(uri=DCAT.temporalResolution, name="temporal_resolution", curie=DCAT.curie('temporalResolution'),
                   model_uri=DP_MSE.temporal_resolution, domain=None, range=Optional[str])

slots.theme = Slot(uri=DCAT.theme, name="theme", curie=DCAT.curie('theme'),
                   model_uri=DP_MSE.theme, domain=None, range=Optional[str])

slots.themes = Slot(uri=DCAT.themeTaxonomy, name="themes", curie=DCAT.curie('themeTaxonomy'),
                   model_uri=DP_MSE.themes, domain=None, range=Optional[str])

slots.title = Slot(uri=DCTERMS.title, name="title", curie=DCTERMS.curie('title'),
                   model_uri=DP_MSE.title, domain=None, range=Optional[str])

slots.type = Slot(uri=DCTERMS.type, name="type", curie=DCTERMS.curie('type'),
                   model_uri=DP_MSE.type, domain=None, range=Optional[str])

slots.value = Slot(uri=PROV.value, name="value", curie=PROV.curie('value'),
                   model_uri=DP_MSE.value, domain=None, range=Optional[str])

slots.version = Slot(uri=DCAT.version, name="version", curie=DCAT.curie('version'),
                   model_uri=DP_MSE.version, domain=None, range=Optional[str])

slots.version_notes = Slot(uri=ADMS.versionNotes, name="version_notes", curie=ADMS.curie('versionNotes'),
                   model_uri=DP_MSE.version_notes, domain=None, range=Optional[str])

slots.was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DP_MSE.was_generated_by, domain=None, range=Optional[str])

slots.definedTerm__from_CV = Slot(uri=SCHEMA.inDefinedTermSet, name="definedTerm__from_CV", curie=SCHEMA.curie('inDefinedTermSet'),
                   model_uri=DP_MSE.definedTerm__from_CV, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.quantitativeAttribute__has_quantity_type = Slot(uri=QUDT.hasQuantityKind, name="quantitativeAttribute__has_quantity_type", curie=QUDT.curie('hasQuantityKind'),
                   model_uri=DP_MSE.quantitativeAttribute__has_quantity_type, domain=None, range=Union[str, DefinedTermId])

slots.quantitativeAttribute__unit = Slot(uri=QUDT.unit, name="quantitativeAttribute__unit", curie=QUDT.curie('unit'),
                   model_uri=DP_MSE.quantitativeAttribute__unit, domain=None, range=Optional[Union[str, DefinedTermId]])

slots.ProcessStepMixin_used_machine = Slot(uri=PROV.wasAssociatedWith, name="ProcessStepMixin_used_machine", curie=PROV.curie('wasAssociatedWith'),
                   model_uri=DP_MSE.ProcessStepMixin_used_machine, domain=None, range=Optional[Union[Union[str, MachineId], list[Union[str, MachineId]]]])

slots.ProcessStepMixin_used_tool = Slot(uri=PROV.wasAssociatedWith, name="ProcessStepMixin_used_tool", curie=PROV.curie('wasAssociatedWith'),
                   model_uri=DP_MSE.ProcessStepMixin_used_tool, domain=None, range=Optional[Union[Union[str, ToolId], list[Union[str, ToolId]]]])

slots.TemplateMixin_id = Slot(uri=DCATAP_PLUS.id, name="TemplateMixin_id", curie=DCATAP_PLUS.curie('id'),
                   model_uri=DP_MSE.TemplateMixin_id, domain=None, range=Union[str, TemplateMixinId])

slots.TemplateMixin_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="TemplateMixin_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.TemplateMixin_has_quantitative_attribute, domain=None, range=Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]])

slots.Machine_id = Slot(uri=DCATAP_PLUS.id, name="Machine_id", curie=DCATAP_PLUS.curie('id'),
                   model_uri=DP_MSE.Machine_id, domain=Machine, range=Union[str, MachineId])

slots.Machine_has_part = Slot(uri=DCTERMS.hasPart, name="Machine_has_part", curie=DCTERMS.curie('hasPart'),
                   model_uri=DP_MSE.Machine_has_part, domain=Machine, range=Optional[Union[Union[str, DeviceId], list[Union[str, DeviceId]]]])

slots.Machine_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="Machine_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.Machine_has_quantitative_attribute, domain=Machine, range=Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]])

slots.Machine_type = Slot(uri=DCTERMS.type, name="Machine_type", curie=DCTERMS.curie('type'),
                   model_uri=DP_MSE.Machine_type, domain=Machine, range=Optional[Union[dict, DefinedTerm]])

slots.Tool_id = Slot(uri=DCATAP_PLUS.id, name="Tool_id", curie=DCATAP_PLUS.curie('id'),
                   model_uri=DP_MSE.Tool_id, domain=Tool, range=Union[str, ToolId])

slots.Tool_part_of = Slot(uri=DCTERMS.isPartOf, name="Tool_part_of", curie=DCTERMS.curie('isPartOf'),
                   model_uri=DP_MSE.Tool_part_of, domain=Tool, range=Optional[Union[Union[str, DeviceId], list[Union[str, DeviceId]]]])

slots.Tool_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="Tool_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.Tool_has_quantitative_attribute, domain=Tool, range=Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]])

slots.Tool_type = Slot(uri=DCTERMS.type, name="Tool_type", curie=DCTERMS.curie('type'),
                   model_uri=DP_MSE.Tool_type, domain=Tool, range=Optional[Union[dict, DefinedTerm]])

slots.Procedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="Procedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.Procedure_based_on, domain=Procedure, range=Optional[Union[str, ProcedureId]])

slots.Procedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="Procedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.Procedure_previous_version, domain=Procedure, range=Optional[Union[str, ProcedureId]])

slots.DeviceConfiguration_based_on = Slot(uri=PROV.wasDerivedFrom, name="DeviceConfiguration_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.DeviceConfiguration_based_on, domain=DeviceConfiguration, range=Optional[Union[str, DeviceConfigurationId]])

slots.DeviceConfiguration_previous_version = Slot(uri=PROV.wasRevisionOf, name="DeviceConfiguration_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.DeviceConfiguration_previous_version, domain=DeviceConfiguration, range=Optional[Union[str, DeviceConfigurationId]])

slots.Material_id = Slot(uri=DCATAP_PLUS.id, name="Material_id", curie=DCATAP_PLUS.curie('id'),
                   model_uri=DP_MSE.Material_id, domain=Material, range=Union[str, MaterialId])

slots.Material_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="Material_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.Material_has_quantitative_attribute, domain=Material, range=Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]])

slots.Workpiece_id = Slot(uri=DCATAP_PLUS.id, name="Workpiece_id", curie=DCATAP_PLUS.curie('id'),
                   model_uri=DP_MSE.Workpiece_id, domain=Workpiece, range=Union[str, WorkpieceId])

slots.Workpiece_was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="Workpiece_was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DP_MSE.Workpiece_was_generated_by, domain=Workpiece, range=Optional[Union[str, list[str]]])

slots.Workpiece_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="Workpiece_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.Workpiece_has_quantitative_attribute, domain=Workpiece, range=Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]])

slots.Specimen_id = Slot(uri=DCATAP_PLUS.id, name="Specimen_id", curie=DCATAP_PLUS.curie('id'),
                   model_uri=DP_MSE.Specimen_id, domain=Specimen, range=Union[str, SpecimenId])

slots.Specimen_derived_from = Slot(uri=PROV.wasDerivedFrom, name="Specimen_derived_from", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.Specimen_derived_from, domain=Specimen, range=Optional[Union[str, EvaluatedEntityId]])

slots.Specimen_was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="Specimen_was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DP_MSE.Specimen_was_generated_by, domain=Specimen, range=Optional[Union[str, list[str]]])

slots.Specimen_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="Specimen_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.Specimen_has_quantitative_attribute, domain=Specimen, range=Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]])

slots.ManufacturingProcess_id = Slot(uri=DCATAP_PLUS.id, name="ManufacturingProcess_id", curie=DCATAP_PLUS.curie('id'),
                   model_uri=DP_MSE.ManufacturingProcess_id, domain=ManufacturingProcess, range=Union[str, ManufacturingProcessId])

slots.ManufacturingProcess_realized_plan = Slot(uri=PROV.used, name="ManufacturingProcess_realized_plan", curie=PROV.curie('used'),
                   model_uri=DP_MSE.ManufacturingProcess_realized_plan, domain=ManufacturingProcess, range=Optional[Union[dict, "Procedure"]])

slots.ManufacturingProcess_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="ManufacturingProcess_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.ManufacturingProcess_has_quantitative_attribute, domain=ManufacturingProcess, range=Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]])

slots.ManufacturingProcess_used_material = Slot(uri=PROV.used, name="ManufacturingProcess_used_material", curie=PROV.curie('used'),
                   model_uri=DP_MSE.ManufacturingProcess_used_material, domain=ManufacturingProcess, range=Optional[Union[Union[str, MaterialId], list[Union[str, MaterialId]]]])

slots.ManufacturingProcess_used_workpiece = Slot(uri=PROV.used, name="ManufacturingProcess_used_workpiece", curie=PROV.curie('used'),
                   model_uri=DP_MSE.ManufacturingProcess_used_workpiece, domain=ManufacturingProcess, range=Optional[Union[Union[str, EvaluatedEntityId], list[Union[str, EvaluatedEntityId]]]])

slots.ManufacturingProcess_generated_item = Slot(uri=PROV.generated, name="ManufacturingProcess_generated_item", curie=PROV.curie('generated'),
                   model_uri=DP_MSE.ManufacturingProcess_generated_item, domain=ManufacturingProcess, range=Optional[Union[Union[str, EvaluatedEntityId], list[Union[str, EvaluatedEntityId]]]])

slots.IntegratedSensor_type = Slot(uri=DCTERMS.type, name="IntegratedSensor_type", curie=DCTERMS.curie('type'),
                   model_uri=DP_MSE.IntegratedSensor_type, domain=IntegratedSensor, range=Optional[Union[dict, DefinedTerm]])

slots.IntegratedSensor_id = Slot(uri=DCATAP_PLUS.id, name="IntegratedSensor_id", curie=DCATAP_PLUS.curie('id'),
                   model_uri=DP_MSE.IntegratedSensor_id, domain=IntegratedSensor, range=Union[str, IntegratedSensorId])

slots.IntegratedSensor_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="IntegratedSensor_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.IntegratedSensor_has_quantitative_attribute, domain=IntegratedSensor, range=Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]])

slots.ExperimentalDesign_id = Slot(uri=DCATAP_PLUS.id, name="ExperimentalDesign_id", curie=DCATAP_PLUS.curie('id'),
                   model_uri=DP_MSE.ExperimentalDesign_id, domain=ExperimentalDesign, range=Union[str, ExperimentalDesignId])

slots.WAAMProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="WAAMProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.WAAMProcedure_based_on, domain=WAAMProcedure, range=Optional[Union[str, WAAMProcedureId]])

slots.WAAMProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="WAAMProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.WAAMProcedure_previous_version, domain=WAAMProcedure, range=Optional[Union[str, WAAMProcedureId]])

slots.DEDDeposition_realized_plan = Slot(uri=PROV.used, name="DEDDeposition_realized_plan", curie=PROV.curie('used'),
                   model_uri=DP_MSE.DEDDeposition_realized_plan, domain=DEDDeposition, range=Optional[Union[dict, "DEDProcedure"]])

slots.DEDProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="DEDProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.DEDProcedure_based_on, domain=DEDProcedure, range=Optional[Union[str, DEDProcedureId]])

slots.DEDProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="DEDProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.DEDProcedure_previous_version, domain=DEDProcedure, range=Optional[Union[str, DEDProcedureId]])

slots.LaserDEDProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="LaserDEDProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.LaserDEDProcedure_based_on, domain=LaserDEDProcedure, range=Optional[Union[str, LaserDEDProcedureId]])

slots.LaserDEDProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="LaserDEDProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.LaserDEDProcedure_previous_version, domain=LaserDEDProcedure, range=Optional[Union[str, LaserDEDProcedureId]])

slots.ElectronBeamDEDProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="ElectronBeamDEDProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.ElectronBeamDEDProcedure_based_on, domain=ElectronBeamDEDProcedure, range=Optional[Union[str, ElectronBeamDEDProcedureId]])

slots.ElectronBeamDEDProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="ElectronBeamDEDProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.ElectronBeamDEDProcedure_previous_version, domain=ElectronBeamDEDProcedure, range=Optional[Union[str, ElectronBeamDEDProcedureId]])

slots.MaterialExtrusionProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="MaterialExtrusionProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.MaterialExtrusionProcedure_based_on, domain=MaterialExtrusionProcedure, range=Optional[Union[str, MaterialExtrusionProcedureId]])

slots.MaterialExtrusionProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="MaterialExtrusionProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.MaterialExtrusionProcedure_previous_version, domain=MaterialExtrusionProcedure, range=Optional[Union[str, MaterialExtrusionProcedureId]])

slots.PBFProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="PBFProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.PBFProcedure_based_on, domain=PBFProcedure, range=Optional[Union[str, PBFProcedureId]])

slots.PBFProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="PBFProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.PBFProcedure_previous_version, domain=PBFProcedure, range=Optional[Union[str, PBFProcedureId]])

slots.FoamProductionProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="FoamProductionProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.FoamProductionProcedure_based_on, domain=FoamProductionProcedure, range=Optional[Union[str, FoamProductionProcedureId]])

slots.FoamProductionProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="FoamProductionProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.FoamProductionProcedure_previous_version, domain=FoamProductionProcedure, range=Optional[Union[str, FoamProductionProcedureId]])

slots.CoExtrusionProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="CoExtrusionProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.CoExtrusionProcedure_based_on, domain=CoExtrusionProcedure, range=Optional[Union[str, CoExtrusionProcedureId]])

slots.CoExtrusionProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="CoExtrusionProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.CoExtrusionProcedure_previous_version, domain=CoExtrusionProcedure, range=Optional[Union[str, CoExtrusionProcedureId]])

slots.HotFormingProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="HotFormingProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.HotFormingProcedure_based_on, domain=HotFormingProcedure, range=Optional[Union[str, HotFormingProcedureId]])

slots.HotFormingProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="HotFormingProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.HotFormingProcedure_previous_version, domain=HotFormingProcedure, range=Optional[Union[str, HotFormingProcedureId]])

slots.MachiningProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="MachiningProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.MachiningProcedure_based_on, domain=MachiningProcedure, range=Optional[Union[str, MachiningProcedureId]])

slots.MachiningProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="MachiningProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.MachiningProcedure_previous_version, domain=MachiningProcedure, range=Optional[Union[str, MachiningProcedureId]])

slots.GrindingProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="GrindingProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.GrindingProcedure_based_on, domain=GrindingProcedure, range=Optional[Union[str, GrindingProcedureId]])

slots.GrindingProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="GrindingProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.GrindingProcedure_previous_version, domain=GrindingProcedure, range=Optional[Union[str, GrindingProcedureId]])

slots.CuttingTool_is_consumable = Slot(uri=DP_MSE.is_consumable, name="CuttingTool_is_consumable", curie=DP_MSE.curie('is_consumable'),
                   model_uri=DP_MSE.CuttingTool_is_consumable, domain=CuttingTool, range=Optional[Union[bool, Bool]])

slots.DebindingSinteringProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="DebindingSinteringProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.DebindingSinteringProcedure_based_on, domain=DebindingSinteringProcedure, range=Optional[Union[str, DebindingSinteringProcedureId]])

slots.DebindingSinteringProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="DebindingSinteringProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.DebindingSinteringProcedure_previous_version, domain=DebindingSinteringProcedure, range=Optional[Union[str, DebindingSinteringProcedureId]])

slots.CentrifugalCastingProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="CentrifugalCastingProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.CentrifugalCastingProcedure_based_on, domain=CentrifugalCastingProcedure, range=Optional[Union[str, CentrifugalCastingProcedureId]])

slots.CentrifugalCastingProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="CentrifugalCastingProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.CentrifugalCastingProcedure_previous_version, domain=CentrifugalCastingProcedure, range=Optional[Union[str, CentrifugalCastingProcedureId]])

slots.PowderMetallurgyProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="PowderMetallurgyProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.PowderMetallurgyProcedure_based_on, domain=PowderMetallurgyProcedure, range=Optional[Union[str, PowderMetallurgyProcedureId]])

slots.PowderMetallurgyProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="PowderMetallurgyProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.PowderMetallurgyProcedure_previous_version, domain=PowderMetallurgyProcedure, range=Optional[Union[str, PowderMetallurgyProcedureId]])

slots.SurfaceTreatmentProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="SurfaceTreatmentProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.SurfaceTreatmentProcedure_based_on, domain=SurfaceTreatmentProcedure, range=Optional[Union[str, SurfaceTreatmentProcedureId]])

slots.SurfaceTreatmentProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="SurfaceTreatmentProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.SurfaceTreatmentProcedure_previous_version, domain=SurfaceTreatmentProcedure, range=Optional[Union[str, SurfaceTreatmentProcedureId]])

slots.FeedstockPreparationProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="FeedstockPreparationProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.FeedstockPreparationProcedure_based_on, domain=FeedstockPreparationProcedure, range=Optional[Union[str, FeedstockPreparationProcedureId]])

slots.FeedstockPreparationProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="FeedstockPreparationProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.FeedstockPreparationProcedure_previous_version, domain=FeedstockPreparationProcedure, range=Optional[Union[str, FeedstockPreparationProcedureId]])

slots.SpecimenPreparationProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="SpecimenPreparationProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.SpecimenPreparationProcedure_based_on, domain=SpecimenPreparationProcedure, range=Optional[Union[str, SpecimenPreparationProcedureId]])

slots.SpecimenPreparationProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="SpecimenPreparationProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.SpecimenPreparationProcedure_previous_version, domain=SpecimenPreparationProcedure, range=Optional[Union[str, SpecimenPreparationProcedureId]])

slots.HeatTreatmentProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="HeatTreatmentProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.HeatTreatmentProcedure_based_on, domain=HeatTreatmentProcedure, range=Optional[Union[str, HeatTreatmentProcedureId]])

slots.HeatTreatmentProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="HeatTreatmentProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.HeatTreatmentProcedure_previous_version, domain=HeatTreatmentProcedure, range=Optional[Union[str, HeatTreatmentProcedureId]])

slots.ProcessMonitoring_evaluated_activity = Slot(uri=PROV.wasInformedBy, name="ProcessMonitoring_evaluated_activity", curie=PROV.curie('wasInformedBy'),
                   model_uri=DP_MSE.ProcessMonitoring_evaluated_activity, domain=ProcessMonitoring, range=Optional[Union[dict[Union[str, ManufacturingProcessId], Union[dict, "ManufacturingProcess"]], list[Union[dict, "ManufacturingProcess"]]]])

slots.ProcessMonitoring_realized_plan = Slot(uri=PROV.used, name="ProcessMonitoring_realized_plan", curie=PROV.curie('used'),
                   model_uri=DP_MSE.ProcessMonitoring_realized_plan, domain=ProcessMonitoring, range=Optional[Union[dict, "Procedure"]])

slots.ProcessMonitoring_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="ProcessMonitoring_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.ProcessMonitoring_has_quantitative_attribute, domain=ProcessMonitoring, range=Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]])

slots.ProcessMonitoringDataset_was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="ProcessMonitoringDataset_was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DP_MSE.ProcessMonitoringDataset_was_generated_by, domain=ProcessMonitoringDataset, range=Optional[Union[dict[Union[str, ProcessMonitoringId], Union[dict, ProcessMonitoring]], list[Union[dict, ProcessMonitoring]]]])

slots.ProcessMonitoringDataset_is_about_activity = Slot(uri=DCTERMS.subject, name="ProcessMonitoringDataset_is_about_activity", curie=DCTERMS.curie('subject'),
                   model_uri=DP_MSE.ProcessMonitoringDataset_is_about_activity, domain=ProcessMonitoringDataset, range=Optional[Union[dict[Union[str, ManufacturingProcessId], Union[dict, "ManufacturingProcess"]], list[Union[dict, "ManufacturingProcess"]]]])

slots.SensorConfiguration_based_on = Slot(uri=PROV.wasDerivedFrom, name="SensorConfiguration_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.SensorConfiguration_based_on, domain=SensorConfiguration, range=Optional[Union[str, SensorConfigurationId]])

slots.SensorConfiguration_previous_version = Slot(uri=PROV.wasRevisionOf, name="SensorConfiguration_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.SensorConfiguration_previous_version, domain=SensorConfiguration, range=Optional[Union[str, SensorConfigurationId]])

slots.ServiceMonitoring_evaluated_entity = Slot(uri=PROV.used, name="ServiceMonitoring_evaluated_entity", curie=PROV.curie('used'),
                   model_uri=DP_MSE.ServiceMonitoring_evaluated_entity, domain=ServiceMonitoring, range=Optional[Union[dict[Union[str, WorkpieceId], Union[dict, "Workpiece"]], list[Union[dict, "Workpiece"]]]])

slots.ServiceMonitoring_realized_plan = Slot(uri=PROV.used, name="ServiceMonitoring_realized_plan", curie=PROV.curie('used'),
                   model_uri=DP_MSE.ServiceMonitoring_realized_plan, domain=ServiceMonitoring, range=Optional[Union[dict, "Procedure"]])

slots.ServiceMonitoring_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="ServiceMonitoring_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.ServiceMonitoring_has_quantitative_attribute, domain=ServiceMonitoring, range=Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]])

slots.TensileTestProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="TensileTestProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.TensileTestProcedure_based_on, domain=TensileTestProcedure, range=Optional[Union[str, TensileTestProcedureId]])

slots.TensileTestProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="TensileTestProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.TensileTestProcedure_previous_version, domain=TensileTestProcedure, range=Optional[Union[str, TensileTestProcedureId]])

slots.Characterization_evaluated_entity = Slot(uri=PROV.used, name="Characterization_evaluated_entity", curie=PROV.curie('used'),
                   model_uri=DP_MSE.Characterization_evaluated_entity, domain=Characterization, range=Optional[Union[dict[Union[str, EvaluatedEntityId], Union[dict, "EvaluatedEntity"]], list[Union[dict, "EvaluatedEntity"]]]])

slots.Characterization_realized_plan = Slot(uri=PROV.used, name="Characterization_realized_plan", curie=PROV.curie('used'),
                   model_uri=DP_MSE.Characterization_realized_plan, domain=Characterization, range=Optional[Union[dict, "Procedure"]])

slots.Characterization_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="Characterization_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.Characterization_has_quantitative_attribute, domain=Characterization, range=Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]])

slots.TensileTest_realized_plan = Slot(uri=PROV.used, name="TensileTest_realized_plan", curie=PROV.curie('used'),
                   model_uri=DP_MSE.TensileTest_realized_plan, domain=TensileTest, range=Optional[Union[dict, "TensileTestProcedure"]])

slots.CharacterizationDataset_was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="CharacterizationDataset_was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DP_MSE.CharacterizationDataset_was_generated_by, domain=CharacterizationDataset, range=Optional[Union[dict[Union[str, CharacterizationId], Union[dict, Characterization]], list[Union[dict, Characterization]]]])

slots.CharacterizationDataset_is_about_entity = Slot(uri=DCTERMS.subject, name="CharacterizationDataset_is_about_entity", curie=DCTERMS.curie('subject'),
                   model_uri=DP_MSE.CharacterizationDataset_is_about_entity, domain=CharacterizationDataset, range=Optional[Union[dict[Union[str, EvaluatedEntityId], Union[dict, "EvaluatedEntity"]], list[Union[dict, "EvaluatedEntity"]]]])

slots.TribologicalTestProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="TribologicalTestProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.TribologicalTestProcedure_based_on, domain=TribologicalTestProcedure, range=Optional[Union[str, TribologicalTestProcedureId]])

slots.TribologicalTestProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="TribologicalTestProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.TribologicalTestProcedure_previous_version, domain=TribologicalTestProcedure, range=Optional[Union[str, TribologicalTestProcedureId]])

slots.HardnessTestProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="HardnessTestProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.HardnessTestProcedure_based_on, domain=HardnessTestProcedure, range=Optional[Union[str, HardnessTestProcedureId]])

slots.HardnessTestProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="HardnessTestProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.HardnessTestProcedure_previous_version, domain=HardnessTestProcedure, range=Optional[Union[str, HardnessTestProcedureId]])

slots.FatigueTestProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="FatigueTestProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.FatigueTestProcedure_based_on, domain=FatigueTestProcedure, range=Optional[Union[str, FatigueTestProcedureId]])

slots.FatigueTestProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="FatigueTestProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.FatigueTestProcedure_previous_version, domain=FatigueTestProcedure, range=Optional[Union[str, FatigueTestProcedureId]])

slots.MicroscopyProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="MicroscopyProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.MicroscopyProcedure_based_on, domain=MicroscopyProcedure, range=Optional[Union[str, MicroscopyProcedureId]])

slots.MicroscopyProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="MicroscopyProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.MicroscopyProcedure_previous_version, domain=MicroscopyProcedure, range=Optional[Union[str, MicroscopyProcedureId]])

slots.DiffractionProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="DiffractionProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.DiffractionProcedure_based_on, domain=DiffractionProcedure, range=Optional[Union[str, DiffractionProcedureId]])

slots.DiffractionProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="DiffractionProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.DiffractionProcedure_previous_version, domain=DiffractionProcedure, range=Optional[Union[str, DiffractionProcedureId]])

slots.ComputedTomographyProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="ComputedTomographyProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.ComputedTomographyProcedure_based_on, domain=ComputedTomographyProcedure, range=Optional[Union[str, ComputedTomographyProcedureId]])

slots.ComputedTomographyProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="ComputedTomographyProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.ComputedTomographyProcedure_previous_version, domain=ComputedTomographyProcedure, range=Optional[Union[str, ComputedTomographyProcedureId]])

slots.CompositionAnalysisProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="CompositionAnalysisProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.CompositionAnalysisProcedure_based_on, domain=CompositionAnalysisProcedure, range=Optional[Union[str, CompositionAnalysisProcedureId]])

slots.CompositionAnalysisProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="CompositionAnalysisProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.CompositionAnalysisProcedure_previous_version, domain=CompositionAnalysisProcedure, range=Optional[Union[str, CompositionAnalysisProcedureId]])

slots.HoleDrillingProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="HoleDrillingProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.HoleDrillingProcedure_based_on, domain=HoleDrillingProcedure, range=Optional[Union[str, HoleDrillingProcedureId]])

slots.HoleDrillingProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="HoleDrillingProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.HoleDrillingProcedure_previous_version, domain=HoleDrillingProcedure, range=Optional[Union[str, HoleDrillingProcedureId]])

slots.RingCoreMillingProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="RingCoreMillingProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.RingCoreMillingProcedure_based_on, domain=RingCoreMillingProcedure, range=Optional[Union[str, RingCoreMillingProcedureId]])

slots.RingCoreMillingProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="RingCoreMillingProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.RingCoreMillingProcedure_previous_version, domain=RingCoreMillingProcedure, range=Optional[Union[str, RingCoreMillingProcedureId]])

slots.ModelCalibration_based_on = Slot(uri=PROV.wasDerivedFrom, name="ModelCalibration_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.ModelCalibration_based_on, domain=ModelCalibration, range=Optional[Union[str, ModelCalibrationId]])

slots.ModelCalibration_previous_version = Slot(uri=PROV.wasRevisionOf, name="ModelCalibration_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.ModelCalibration_previous_version, domain=ModelCalibration, range=Optional[Union[str, ModelCalibrationId]])

slots.SimulationProcedure_based_on = Slot(uri=PROV.wasDerivedFrom, name="SimulationProcedure_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.SimulationProcedure_based_on, domain=SimulationProcedure, range=Optional[Union[str, SimulationProcedureId]])

slots.SimulationProcedure_previous_version = Slot(uri=PROV.wasRevisionOf, name="SimulationProcedure_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.SimulationProcedure_previous_version, domain=SimulationProcedure, range=Optional[Union[str, SimulationProcedureId]])

slots.SystemIdentification_based_on = Slot(uri=PROV.wasDerivedFrom, name="SystemIdentification_based_on", curie=PROV.curie('wasDerivedFrom'),
                   model_uri=DP_MSE.SystemIdentification_based_on, domain=SystemIdentification, range=Optional[Union[str, SystemIdentificationId]])

slots.SystemIdentification_previous_version = Slot(uri=PROV.wasRevisionOf, name="SystemIdentification_previous_version", curie=PROV.curie('wasRevisionOf'),
                   model_uri=DP_MSE.SystemIdentification_previous_version, domain=SystemIdentification, range=Optional[Union[str, SystemIdentificationId]])

slots.Simulation_realized_plan = Slot(uri=PROV.used, name="Simulation_realized_plan", curie=PROV.curie('used'),
                   model_uri=DP_MSE.Simulation_realized_plan, domain=Simulation, range=Optional[Union[dict, "SimulationProcedure"]])

slots.Simulation_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="Simulation_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.Simulation_has_quantitative_attribute, domain=Simulation, range=Optional[Union[Union[dict, "Quantity"], list[Union[dict, "Quantity"]]]])

slots.SimulationDataset_was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="SimulationDataset_was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DP_MSE.SimulationDataset_was_generated_by, domain=SimulationDataset, range=Optional[Union[dict[Union[str, SimulationId], Union[dict, Simulation]], list[Union[dict, Simulation]]]])

slots.SimulationDataset_is_about_activity = Slot(uri=DCTERMS.subject, name="SimulationDataset_is_about_activity", curie=DCTERMS.curie('subject'),
                   model_uri=DP_MSE.SimulationDataset_is_about_activity, domain=SimulationDataset, range=Optional[Union[dict[Union[str, ManufacturingProcessId], Union[dict, "ManufacturingProcess"]], list[Union[dict, "ManufacturingProcess"]]]])

slots.SimulationDataset_is_about_entity = Slot(uri=DCTERMS.subject, name="SimulationDataset_is_about_entity", curie=DCTERMS.curie('subject'),
                   model_uri=DP_MSE.SimulationDataset_is_about_entity, domain=SimulationDataset, range=Optional[Union[dict[Union[str, EvaluatedEntityId], Union[dict, "EvaluatedEntity"]], list[Union[dict, "EvaluatedEntity"]]]])

slots.Activity_title = Slot(uri=DCTERMS.title, name="Activity_title", curie=DCTERMS.curie('title'),
                   model_uri=DP_MSE.Activity_title, domain=Activity, range=Optional[Union[str, list[str]]])

slots.Activity_description = Slot(uri=DCTERMS.description, name="Activity_description", curie=DCTERMS.curie('description'),
                   model_uri=DP_MSE.Activity_description, domain=Activity, range=Optional[Union[str, list[str]]])

slots.Activity_has_part = Slot(uri=DCTERMS.hasPart, name="Activity_has_part", curie=DCTERMS.curie('hasPart'),
                   model_uri=DP_MSE.Activity_has_part, domain=Activity, range=Optional[Union[dict[Union[str, ActivityId], Union[dict, "Activity"]], list[Union[dict, "Activity"]]]])

slots.Activity_part_of = Slot(uri=DCTERMS.isPartOf, name="Activity_part_of", curie=DCTERMS.curie('isPartOf'),
                   model_uri=DP_MSE.Activity_part_of, domain=Activity, range=Optional[Union[dict[Union[str, ActivityId], Union[dict, "Activity"]], list[Union[dict, "Activity"]]]])

slots.Activity_other_identifier = Slot(uri=ADMS.identifier, name="Activity_other_identifier", curie=ADMS.curie('identifier'),
                   model_uri=DP_MSE.Activity_other_identifier, domain=Activity, range=Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]])

slots.Activity_has_qualitative_attribute = Slot(uri=DCTERMS.relation, name="Activity_has_qualitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.Activity_has_qualitative_attribute, domain=Activity, range=Optional[Union[Union[dict, "QualitativeAttribute"], list[Union[dict, "QualitativeAttribute"]]]])

slots.Activity_has_quantitative_attribute = Slot(uri=DCTERMS.relation, name="Activity_has_quantitative_attribute", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.Activity_has_quantitative_attribute, domain=Activity, range=Optional[Union[Union[dict, "QuantitativeAttribute"], list[Union[dict, "QuantitativeAttribute"]]]])

slots.Activity_had_input_entity = Slot(uri=PROV.used, name="Activity_had_input_entity", curie=PROV.curie('used'),
                   model_uri=DP_MSE.Activity_had_input_entity, domain=Activity, range=Optional[Union[dict[Union[str, EntityId], Union[dict, "Entity"]], list[Union[dict, "Entity"]]]])

slots.Activity_had_output_entity = Slot(uri=PROV.generated, name="Activity_had_output_entity", curie=PROV.curie('generated'),
                   model_uri=DP_MSE.Activity_had_output_entity, domain=Activity, range=Optional[Union[dict[Union[str, EntityId], Union[dict, "Entity"]], list[Union[dict, "Entity"]]]])

slots.Activity_had_input_activity = Slot(uri=PROV.wasInformedBy, name="Activity_had_input_activity", curie=PROV.curie('wasInformedBy'),
                   model_uri=DP_MSE.Activity_had_input_activity, domain=Activity, range=Optional[Union[dict[Union[str, ActivityId], Union[dict, "Activity"]], list[Union[dict, "Activity"]]]])

slots.Activity_carried_out_by = Slot(uri=PROV.wasAssociatedWith, name="Activity_carried_out_by", curie=PROV.curie('wasAssociatedWith'),
                   model_uri=DP_MSE.Activity_carried_out_by, domain=Activity, range=Optional[Union[dict[Union[str, AgenticEntityId], Union[dict, "AgenticEntity"]], list[Union[dict, "AgenticEntity"]]]])

slots.Agent_name = Slot(uri=FOAF.name, name="Agent_name", curie=FOAF.curie('name'),
                   model_uri=DP_MSE.Agent_name, domain=Agent, range=Union[str, list[str]])

slots.Agent_type = Slot(uri=DCTERMS.type, name="Agent_type", curie=DCTERMS.curie('type'),
                   model_uri=DP_MSE.Agent_type, domain=Agent, range=Optional[Union[dict, "Concept"]])

slots.AgenticEntity_has_part = Slot(uri=DCTERMS.hasPart, name="AgenticEntity_has_part", curie=DCTERMS.curie('hasPart'),
                   model_uri=DP_MSE.AgenticEntity_has_part, domain=AgenticEntity, range=Optional[Union[dict[Union[str, AgenticEntityId], Union[dict, "AgenticEntity"]], list[Union[dict, "AgenticEntity"]]]])

slots.AgenticEntity_part_of = Slot(uri=DCTERMS.isPartOf, name="AgenticEntity_part_of", curie=DCTERMS.curie('isPartOf'),
                   model_uri=DP_MSE.AgenticEntity_part_of, domain=AgenticEntity, range=Optional[Union[dict[Union[str, AgenticEntityId], Union[dict, "AgenticEntity"]], list[Union[dict, "AgenticEntity"]]]])

slots.AgenticEntity_other_identifier = Slot(uri=ADMS.identifier, name="AgenticEntity_other_identifier", curie=ADMS.curie('identifier'),
                   model_uri=DP_MSE.AgenticEntity_other_identifier, domain=AgenticEntity, range=Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]])

slots.AnalysisDataset_was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="AnalysisDataset_was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DP_MSE.AnalysisDataset_was_generated_by, domain=AnalysisDataset, range=Optional[Union[dict[Union[str, DataAnalysisId], Union[dict, DataAnalysis]], list[Union[dict, DataAnalysis]]]])

slots.AnalysisSourceData_was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="AnalysisSourceData_was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DP_MSE.AnalysisSourceData_was_generated_by, domain=AnalysisSourceData, range=Optional[Union[dict[Union[str, DataGeneratingActivityId], Union[dict, DataGeneratingActivity]], list[Union[dict, DataGeneratingActivity]]]])

slots.Catalogue_applicable_legislation = Slot(uri=DCATAP.applicableLegislation, name="Catalogue_applicable_legislation", curie=DCATAP.curie('applicableLegislation'),
                   model_uri=DP_MSE.Catalogue_applicable_legislation, domain=Catalogue, range=Optional[Union[dict[Union[str, LegalResourceId], Union[dict, "LegalResource"]], list[Union[dict, "LegalResource"]]]])

slots.Catalogue_catalogue = Slot(uri=DCAT.catalog, name="Catalogue_catalogue", curie=DCAT.curie('catalog'),
                   model_uri=DP_MSE.Catalogue_catalogue, domain=Catalogue, range=Optional[Union[Union[dict, "Catalogue"], list[Union[dict, "Catalogue"]]]])

slots.Catalogue_creator = Slot(uri=DCTERMS.creator, name="Catalogue_creator", curie=DCTERMS.curie('creator'),
                   model_uri=DP_MSE.Catalogue_creator, domain=Catalogue, range=Optional[Union[dict, Agent]])

slots.Catalogue_description = Slot(uri=DCTERMS.description, name="Catalogue_description", curie=DCTERMS.curie('description'),
                   model_uri=DP_MSE.Catalogue_description, domain=Catalogue, range=Union[str, list[str]])

slots.Catalogue_geographical_coverage = Slot(uri=DCTERMS.spatial, name="Catalogue_geographical_coverage", curie=DCTERMS.curie('spatial'),
                   model_uri=DP_MSE.Catalogue_geographical_coverage, domain=Catalogue, range=Optional[Union[Union[dict, "Location"], list[Union[dict, "Location"]]]])

slots.Catalogue_has_dataset = Slot(uri=DCAT.dataset, name="Catalogue_has_dataset", curie=DCAT.curie('dataset'),
                   model_uri=DP_MSE.Catalogue_has_dataset, domain=Catalogue, range=Optional[Union[dict[Union[str, DatasetId], Union[dict, "Dataset"]], list[Union[dict, "Dataset"]]]])

slots.Catalogue_has_part = Slot(uri=DCTERMS.hasPart, name="Catalogue_has_part", curie=DCTERMS.curie('hasPart'),
                   model_uri=DP_MSE.Catalogue_has_part, domain=Catalogue, range=Optional[Union[Union[dict, "Catalogue"], list[Union[dict, "Catalogue"]]]])

slots.Catalogue_homepage = Slot(uri=FOAF.homepage, name="Catalogue_homepage", curie=FOAF.curie('homepage'),
                   model_uri=DP_MSE.Catalogue_homepage, domain=Catalogue, range=Optional[Union[dict, "Document"]])

slots.Catalogue_language = Slot(uri=DCTERMS.language, name="Catalogue_language", curie=DCTERMS.curie('language'),
                   model_uri=DP_MSE.Catalogue_language, domain=Catalogue, range=Optional[Union[Union[dict, "LinguisticSystem"], list[Union[dict, "LinguisticSystem"]]]])

slots.Catalogue_licence = Slot(uri=DCTERMS.license, name="Catalogue_licence", curie=DCTERMS.curie('license'),
                   model_uri=DP_MSE.Catalogue_licence, domain=Catalogue, range=Optional[Union[dict, "LicenseDocument"]])

slots.Catalogue_modification_date = Slot(uri=DCTERMS.modified, name="Catalogue_modification_date", curie=DCTERMS.curie('modified'),
                   model_uri=DP_MSE.Catalogue_modification_date, domain=Catalogue, range=Optional[Union[str, XSDDate]])

slots.Catalogue_publisher = Slot(uri=DCTERMS.publisher, name="Catalogue_publisher", curie=DCTERMS.curie('publisher'),
                   model_uri=DP_MSE.Catalogue_publisher, domain=Catalogue, range=Union[dict, Agent])

slots.Catalogue_record = Slot(uri=DCAT.record, name="Catalogue_record", curie=DCAT.curie('record'),
                   model_uri=DP_MSE.Catalogue_record, domain=Catalogue, range=Optional[Union[Union[dict, "CatalogueRecord"], list[Union[dict, "CatalogueRecord"]]]])

slots.Catalogue_release_date = Slot(uri=DCTERMS.issued, name="Catalogue_release_date", curie=DCTERMS.curie('issued'),
                   model_uri=DP_MSE.Catalogue_release_date, domain=Catalogue, range=Optional[Union[str, XSDDate]])

slots.Catalogue_rights = Slot(uri=DCTERMS.rights, name="Catalogue_rights", curie=DCTERMS.curie('rights'),
                   model_uri=DP_MSE.Catalogue_rights, domain=Catalogue, range=Optional[Union[dict, "RightsStatement"]])

slots.Catalogue_service = Slot(uri=DCAT.service, name="Catalogue_service", curie=DCAT.curie('service'),
                   model_uri=DP_MSE.Catalogue_service, domain=Catalogue, range=Optional[Union[Union[dict, "DataService"], list[Union[dict, "DataService"]]]])

slots.Catalogue_temporal_coverage = Slot(uri=DCTERMS.temporal, name="Catalogue_temporal_coverage", curie=DCTERMS.curie('temporal'),
                   model_uri=DP_MSE.Catalogue_temporal_coverage, domain=Catalogue, range=Optional[Union[Union[dict, "PeriodOfTime"], list[Union[dict, "PeriodOfTime"]]]])

slots.Catalogue_themes = Slot(uri=DCAT.themeTaxonomy, name="Catalogue_themes", curie=DCAT.curie('themeTaxonomy'),
                   model_uri=DP_MSE.Catalogue_themes, domain=Catalogue, range=Optional[Union[Union[dict, "ConceptScheme"], list[Union[dict, "ConceptScheme"]]]])

slots.Catalogue_title = Slot(uri=DCTERMS.title, name="Catalogue_title", curie=DCTERMS.curie('title'),
                   model_uri=DP_MSE.Catalogue_title, domain=Catalogue, range=Union[str, list[str]])

slots.CatalogueRecord_application_profile = Slot(uri=DCTERMS.conformsTo, name="CatalogueRecord_application_profile", curie=DCTERMS.curie('conformsTo'),
                   model_uri=DP_MSE.CatalogueRecord_application_profile, domain=CatalogueRecord, range=Optional[Union[Union[dict, "Standard"], list[Union[dict, "Standard"]]]])

slots.CatalogueRecord_change_type = Slot(uri=ADMS.status, name="CatalogueRecord_change_type", curie=ADMS.curie('status'),
                   model_uri=DP_MSE.CatalogueRecord_change_type, domain=CatalogueRecord, range=Optional[Union[dict, "Concept"]])

slots.CatalogueRecord_description = Slot(uri=DCTERMS.description, name="CatalogueRecord_description", curie=DCTERMS.curie('description'),
                   model_uri=DP_MSE.CatalogueRecord_description, domain=CatalogueRecord, range=Optional[Union[str, list[str]]])

slots.CatalogueRecord_language = Slot(uri=DCTERMS.language, name="CatalogueRecord_language", curie=DCTERMS.curie('language'),
                   model_uri=DP_MSE.CatalogueRecord_language, domain=CatalogueRecord, range=Optional[Union[Union[dict, "LinguisticSystem"], list[Union[dict, "LinguisticSystem"]]]])

slots.CatalogueRecord_listing_date = Slot(uri=DCTERMS.issued, name="CatalogueRecord_listing_date", curie=DCTERMS.curie('issued'),
                   model_uri=DP_MSE.CatalogueRecord_listing_date, domain=CatalogueRecord, range=Optional[Union[str, XSDDate]])

slots.CatalogueRecord_modification_date = Slot(uri=DCTERMS.modified, name="CatalogueRecord_modification_date", curie=DCTERMS.curie('modified'),
                   model_uri=DP_MSE.CatalogueRecord_modification_date, domain=CatalogueRecord, range=Union[str, XSDDate])

slots.CatalogueRecord_primary_topic = Slot(uri=FOAF.primaryTopic, name="CatalogueRecord_primary_topic", curie=FOAF.curie('primaryTopic'),
                   model_uri=DP_MSE.CatalogueRecord_primary_topic, domain=CatalogueRecord, range=Union[dict, Catalogue, str, DatasetId, "DatasetSeries", "DataService"])

slots.CatalogueRecord_source_metadata = Slot(uri=DCTERMS.source, name="CatalogueRecord_source_metadata", curie=DCTERMS.curie('source'),
                   model_uri=DP_MSE.CatalogueRecord_source_metadata, domain=CatalogueRecord, range=Optional[Union[dict, "CatalogueRecord"]])

slots.CatalogueRecord_title = Slot(uri=DCTERMS.title, name="CatalogueRecord_title", curie=DCTERMS.curie('title'),
                   model_uri=DP_MSE.CatalogueRecord_title, domain=CatalogueRecord, range=Optional[Union[str, list[str]]])

slots.Checksum_algorithm = Slot(uri=SPDX.algorithm, name="Checksum_algorithm", curie=SPDX.curie('algorithm'),
                   model_uri=DP_MSE.Checksum_algorithm, domain=Checksum, range=Union[dict, "ChecksumAlgorithm"])

slots.Checksum_checksum_value = Slot(uri=SPDX.checksumValue, name="Checksum_checksum_value", curie=SPDX.curie('checksumValue'),
                   model_uri=DP_MSE.Checksum_checksum_value, domain=Checksum, range=Union[str, HexBinary])

slots.ClassifierMixin_type = Slot(uri=DCTERMS.type, name="ClassifierMixin_type", curie=DCTERMS.curie('type'),
                   model_uri=DP_MSE.ClassifierMixin_type, domain=None, range=Optional[Union[dict, "DefinedTerm"]])

slots.Concept_preferred_label = Slot(uri=SKOS.prefLabel, name="Concept_preferred_label", curie=SKOS.curie('prefLabel'),
                   model_uri=DP_MSE.Concept_preferred_label, domain=Concept, range=Union[str, list[str]])

slots.ConceptScheme_title = Slot(uri=DCTERMS.title, name="ConceptScheme_title", curie=DCTERMS.curie('title'),
                   model_uri=DP_MSE.ConceptScheme_title, domain=ConceptScheme, range=Union[str, list[str]])

slots.DataAnalysis_evaluated_entity = Slot(uri=PROV.used, name="DataAnalysis_evaluated_entity", curie=PROV.curie('used'),
                   model_uri=DP_MSE.DataAnalysis_evaluated_entity, domain=DataAnalysis, range=Optional[Union[dict[Union[str, AnalysisSourceDataId], Union[dict, "AnalysisSourceData"]], list[Union[dict, "AnalysisSourceData"]]]])

slots.DataService_access_rights = Slot(uri=DCTERMS.accessRights, name="DataService_access_rights", curie=DCTERMS.curie('accessRights'),
                   model_uri=DP_MSE.DataService_access_rights, domain=DataService, range=Optional[Union[dict, "RightsStatement"]])

slots.DataService_applicable_legislation = Slot(uri=DCATAP.applicableLegislation, name="DataService_applicable_legislation", curie=DCATAP.curie('applicableLegislation'),
                   model_uri=DP_MSE.DataService_applicable_legislation, domain=DataService, range=Optional[Union[dict[Union[str, LegalResourceId], Union[dict, "LegalResource"]], list[Union[dict, "LegalResource"]]]])

slots.DataService_conforms_to = Slot(uri=DCTERMS.conformsTo, name="DataService_conforms_to", curie=DCTERMS.curie('conformsTo'),
                   model_uri=DP_MSE.DataService_conforms_to, domain=DataService, range=Optional[Union[Union[dict, "Standard"], list[Union[dict, "Standard"]]]])

slots.DataService_contact_point = Slot(uri=DCAT.contactPoint, name="DataService_contact_point", curie=DCAT.curie('contactPoint'),
                   model_uri=DP_MSE.DataService_contact_point, domain=DataService, range=Optional[Union[Union[dict, "Kind"], list[Union[dict, "Kind"]]]])

slots.DataService_description = Slot(uri=DCTERMS.description, name="DataService_description", curie=DCTERMS.curie('description'),
                   model_uri=DP_MSE.DataService_description, domain=DataService, range=Optional[Union[str, list[str]]])

slots.DataService_documentation = Slot(uri=FOAF.page, name="DataService_documentation", curie=FOAF.curie('page'),
                   model_uri=DP_MSE.DataService_documentation, domain=DataService, range=Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]])

slots.DataService_endpoint_URL = Slot(uri=DCAT.endpointURL, name="DataService_endpoint_URL", curie=DCAT.curie('endpointURL'),
                   model_uri=DP_MSE.DataService_endpoint_URL, domain=DataService, range=Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]])

slots.DataService_endpoint_description = Slot(uri=DCAT.endpointDescription, name="DataService_endpoint_description", curie=DCAT.curie('endpointDescription'),
                   model_uri=DP_MSE.DataService_endpoint_description, domain=DataService, range=Optional[Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]]])

slots.DataService_format = Slot(uri=DCTERMS.format, name="DataService_format", curie=DCTERMS.curie('format'),
                   model_uri=DP_MSE.DataService_format, domain=DataService, range=Optional[Union[Union[dict, "MediaTypeOrExtent"], list[Union[dict, "MediaTypeOrExtent"]]]])

slots.DataService_keyword = Slot(uri=DCAT.keyword, name="DataService_keyword", curie=DCAT.curie('keyword'),
                   model_uri=DP_MSE.DataService_keyword, domain=DataService, range=Optional[Union[str, list[str]]])

slots.DataService_landing_page = Slot(uri=DCAT.landingPage, name="DataService_landing_page", curie=DCAT.curie('landingPage'),
                   model_uri=DP_MSE.DataService_landing_page, domain=DataService, range=Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]])

slots.DataService_licence = Slot(uri=DCTERMS.license, name="DataService_licence", curie=DCTERMS.curie('license'),
                   model_uri=DP_MSE.DataService_licence, domain=DataService, range=Optional[Union[dict, "LicenseDocument"]])

slots.DataService_publisher = Slot(uri=DCTERMS.publisher, name="DataService_publisher", curie=DCTERMS.curie('publisher'),
                   model_uri=DP_MSE.DataService_publisher, domain=DataService, range=Optional[Union[dict, Agent]])

slots.DataService_serves_dataset = Slot(uri=DCAT.servesDataset, name="DataService_serves_dataset", curie=DCAT.curie('servesDataset'),
                   model_uri=DP_MSE.DataService_serves_dataset, domain=DataService, range=Optional[Union[dict[Union[str, DatasetId], Union[dict, "Dataset"]], list[Union[dict, "Dataset"]]]])

slots.DataService_theme = Slot(uri=DCAT.theme, name="DataService_theme", curie=DCAT.curie('theme'),
                   model_uri=DP_MSE.DataService_theme, domain=DataService, range=Optional[Union[Union[dict, "Concept"], list[Union[dict, "Concept"]]]])

slots.DataService_title = Slot(uri=DCTERMS.title, name="DataService_title", curie=DCTERMS.curie('title'),
                   model_uri=DP_MSE.DataService_title, domain=DataService, range=Union[str, list[str]])

slots.Dataset_access_rights = Slot(uri=DCTERMS.accessRights, name="Dataset_access_rights", curie=DCTERMS.curie('accessRights'),
                   model_uri=DP_MSE.Dataset_access_rights, domain=Dataset, range=Optional[Union[dict, "RightsStatement"]])

slots.Dataset_applicable_legislation = Slot(uri=DCATAP.applicableLegislation, name="Dataset_applicable_legislation", curie=DCATAP.curie('applicableLegislation'),
                   model_uri=DP_MSE.Dataset_applicable_legislation, domain=Dataset, range=Optional[Union[dict[Union[str, LegalResourceId], Union[dict, "LegalResource"]], list[Union[dict, "LegalResource"]]]])

slots.Dataset_conforms_to = Slot(uri=DCTERMS.conformsTo, name="Dataset_conforms_to", curie=DCTERMS.curie('conformsTo'),
                   model_uri=DP_MSE.Dataset_conforms_to, domain=Dataset, range=Optional[Union[Union[dict, "Standard"], list[Union[dict, "Standard"]]]])

slots.Dataset_contact_point = Slot(uri=DCAT.contactPoint, name="Dataset_contact_point", curie=DCAT.curie('contactPoint'),
                   model_uri=DP_MSE.Dataset_contact_point, domain=Dataset, range=Optional[Union[Union[dict, "Kind"], list[Union[dict, "Kind"]]]])

slots.Dataset_creator = Slot(uri=DCTERMS.creator, name="Dataset_creator", curie=DCTERMS.curie('creator'),
                   model_uri=DP_MSE.Dataset_creator, domain=Dataset, range=Optional[Union[Union[dict, Agent], list[Union[dict, Agent]]]])

slots.Dataset_dataset_distribution = Slot(uri=DCAT.distribution, name="Dataset_dataset_distribution", curie=DCAT.curie('distribution'),
                   model_uri=DP_MSE.Dataset_dataset_distribution, domain=Dataset, range=Optional[Union[Union[dict, "Distribution"], list[Union[dict, "Distribution"]]]])

slots.Dataset_description = Slot(uri=DCTERMS.description, name="Dataset_description", curie=DCTERMS.curie('description'),
                   model_uri=DP_MSE.Dataset_description, domain=Dataset, range=Union[str, list[str]])

slots.Dataset_documentation = Slot(uri=FOAF.page, name="Dataset_documentation", curie=FOAF.curie('page'),
                   model_uri=DP_MSE.Dataset_documentation, domain=Dataset, range=Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]])

slots.Dataset_frequency = Slot(uri=DCTERMS.accrualPeriodicity, name="Dataset_frequency", curie=DCTERMS.curie('accrualPeriodicity'),
                   model_uri=DP_MSE.Dataset_frequency, domain=Dataset, range=Optional[Union[dict, "Frequency"]])

slots.Dataset_geographical_coverage = Slot(uri=DCTERMS.spatial, name="Dataset_geographical_coverage", curie=DCTERMS.curie('spatial'),
                   model_uri=DP_MSE.Dataset_geographical_coverage, domain=Dataset, range=Optional[Union[Union[dict, "Location"], list[Union[dict, "Location"]]]])

slots.Dataset_has_version = Slot(uri=DCAT.hasVersion, name="Dataset_has_version", curie=DCAT.curie('hasVersion'),
                   model_uri=DP_MSE.Dataset_has_version, domain=Dataset, range=Optional[Union[dict[Union[str, DatasetId], Union[dict, "Dataset"]], list[Union[dict, "Dataset"]]]])

slots.Dataset_identifier = Slot(uri=DCTERMS.identifier, name="Dataset_identifier", curie=DCTERMS.curie('identifier'),
                   model_uri=DP_MSE.Dataset_identifier, domain=Dataset, range=Optional[Union[str, list[str]]])

slots.Dataset_in_series = Slot(uri=DCAT.inSeries, name="Dataset_in_series", curie=DCAT.curie('inSeries'),
                   model_uri=DP_MSE.Dataset_in_series, domain=Dataset, range=Optional[Union[Union[dict, "DatasetSeries"], list[Union[dict, "DatasetSeries"]]]])

slots.Dataset_is_referenced_by = Slot(uri=DCTERMS.isReferencedBy, name="Dataset_is_referenced_by", curie=DCTERMS.curie('isReferencedBy'),
                   model_uri=DP_MSE.Dataset_is_referenced_by, domain=Dataset, range=Optional[Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]]])

slots.Dataset_keyword = Slot(uri=DCAT.keyword, name="Dataset_keyword", curie=DCAT.curie('keyword'),
                   model_uri=DP_MSE.Dataset_keyword, domain=Dataset, range=Optional[Union[str, list[str]]])

slots.Dataset_landing_page = Slot(uri=DCAT.landingPage, name="Dataset_landing_page", curie=DCAT.curie('landingPage'),
                   model_uri=DP_MSE.Dataset_landing_page, domain=Dataset, range=Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]])

slots.Dataset_language = Slot(uri=DCTERMS.language, name="Dataset_language", curie=DCTERMS.curie('language'),
                   model_uri=DP_MSE.Dataset_language, domain=Dataset, range=Optional[Union[Union[dict, "LinguisticSystem"], list[Union[dict, "LinguisticSystem"]]]])

slots.Dataset_modification_date = Slot(uri=DCTERMS.modified, name="Dataset_modification_date", curie=DCTERMS.curie('modified'),
                   model_uri=DP_MSE.Dataset_modification_date, domain=Dataset, range=Optional[Union[str, XSDDate]])

slots.Dataset_other_identifier = Slot(uri=ADMS.identifier, name="Dataset_other_identifier", curie=ADMS.curie('identifier'),
                   model_uri=DP_MSE.Dataset_other_identifier, domain=Dataset, range=Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]])

slots.Dataset_provenance = Slot(uri=DCTERMS.provenance, name="Dataset_provenance", curie=DCTERMS.curie('provenance'),
                   model_uri=DP_MSE.Dataset_provenance, domain=Dataset, range=Optional[Union[Union[dict, "ProvenanceStatement"], list[Union[dict, "ProvenanceStatement"]]]])

slots.Dataset_publisher = Slot(uri=DCTERMS.publisher, name="Dataset_publisher", curie=DCTERMS.curie('publisher'),
                   model_uri=DP_MSE.Dataset_publisher, domain=Dataset, range=Optional[Union[dict, Agent]])

slots.Dataset_qualified_attribution = Slot(uri=PROV.qualifiedAttribution, name="Dataset_qualified_attribution", curie=PROV.curie('qualifiedAttribution'),
                   model_uri=DP_MSE.Dataset_qualified_attribution, domain=Dataset, range=Optional[Union[Union[dict, "Attribution"], list[Union[dict, "Attribution"]]]])

slots.Dataset_qualified_relation = Slot(uri=DCAT.qualifiedRelation, name="Dataset_qualified_relation", curie=DCAT.curie('qualifiedRelation'),
                   model_uri=DP_MSE.Dataset_qualified_relation, domain=Dataset, range=Optional[Union[Union[dict, "Relationship"], list[Union[dict, "Relationship"]]]])

slots.Dataset_related_resource = Slot(uri=DCTERMS.relation, name="Dataset_related_resource", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.Dataset_related_resource, domain=Dataset, range=Optional[Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]]])

slots.Dataset_release_date = Slot(uri=DCTERMS.issued, name="Dataset_release_date", curie=DCTERMS.curie('issued'),
                   model_uri=DP_MSE.Dataset_release_date, domain=Dataset, range=Optional[Union[str, XSDDate]])

slots.Dataset_sample = Slot(uri=ADMS.sample, name="Dataset_sample", curie=ADMS.curie('sample'),
                   model_uri=DP_MSE.Dataset_sample, domain=Dataset, range=Optional[Union[Union[dict, "Distribution"], list[Union[dict, "Distribution"]]]])

slots.Dataset_source = Slot(uri=DCTERMS.source, name="Dataset_source", curie=DCTERMS.curie('source'),
                   model_uri=DP_MSE.Dataset_source, domain=Dataset, range=Optional[Union[dict[Union[str, DatasetId], Union[dict, "Dataset"]], list[Union[dict, "Dataset"]]]])

slots.Dataset_spatial_resolution = Slot(uri=DCAT.spatialResolutionInMeters, name="Dataset_spatial_resolution", curie=DCAT.curie('spatialResolutionInMeters'),
                   model_uri=DP_MSE.Dataset_spatial_resolution, domain=Dataset, range=Optional[Decimal])

slots.Dataset_temporal_coverage = Slot(uri=DCTERMS.temporal, name="Dataset_temporal_coverage", curie=DCTERMS.curie('temporal'),
                   model_uri=DP_MSE.Dataset_temporal_coverage, domain=Dataset, range=Optional[Union[Union[dict, "PeriodOfTime"], list[Union[dict, "PeriodOfTime"]]]])

slots.Dataset_temporal_resolution = Slot(uri=DCAT.temporalResolution, name="Dataset_temporal_resolution", curie=DCAT.curie('temporalResolution'),
                   model_uri=DP_MSE.Dataset_temporal_resolution, domain=Dataset, range=Optional[Union[str, Duration]])

slots.Dataset_theme = Slot(uri=DCAT.theme, name="Dataset_theme", curie=DCAT.curie('theme'),
                   model_uri=DP_MSE.Dataset_theme, domain=Dataset, range=Optional[Union[Union[dict, "Concept"], list[Union[dict, "Concept"]]]])

slots.Dataset_title = Slot(uri=DCTERMS.title, name="Dataset_title", curie=DCTERMS.curie('title'),
                   model_uri=DP_MSE.Dataset_title, domain=Dataset, range=Union[str, list[str]])

slots.Dataset_type = Slot(uri=DCTERMS.type, name="Dataset_type", curie=DCTERMS.curie('type'),
                   model_uri=DP_MSE.Dataset_type, domain=Dataset, range=Optional[Union[Union[dict, "Concept"], list[Union[dict, "Concept"]]]])

slots.Dataset_version = Slot(uri=DCAT.version, name="Dataset_version", curie=DCAT.curie('version'),
                   model_uri=DP_MSE.Dataset_version, domain=Dataset, range=Optional[str])

slots.Dataset_version_notes = Slot(uri=ADMS.versionNotes, name="Dataset_version_notes", curie=ADMS.curie('versionNotes'),
                   model_uri=DP_MSE.Dataset_version_notes, domain=Dataset, range=Optional[Union[str, list[str]]])

slots.Dataset_was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="Dataset_was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DP_MSE.Dataset_was_generated_by, domain=Dataset, range=Union[dict[Union[str, DataGeneratingActivityId], Union[dict, DataGeneratingActivity]], list[Union[dict, DataGeneratingActivity]]])

slots.DatasetSeries_applicable_legislation = Slot(uri=DCATAP.applicableLegislation, name="DatasetSeries_applicable_legislation", curie=DCATAP.curie('applicableLegislation'),
                   model_uri=DP_MSE.DatasetSeries_applicable_legislation, domain=DatasetSeries, range=Optional[Union[dict[Union[str, LegalResourceId], Union[dict, "LegalResource"]], list[Union[dict, "LegalResource"]]]])

slots.DatasetSeries_contact_point = Slot(uri=DCAT.contactPoint, name="DatasetSeries_contact_point", curie=DCAT.curie('contactPoint'),
                   model_uri=DP_MSE.DatasetSeries_contact_point, domain=DatasetSeries, range=Optional[Union[Union[dict, "Kind"], list[Union[dict, "Kind"]]]])

slots.DatasetSeries_description = Slot(uri=DCTERMS.description, name="DatasetSeries_description", curie=DCTERMS.curie('description'),
                   model_uri=DP_MSE.DatasetSeries_description, domain=DatasetSeries, range=Union[str, list[str]])

slots.DatasetSeries_frequency = Slot(uri=DCTERMS.accrualPeriodicity, name="DatasetSeries_frequency", curie=DCTERMS.curie('accrualPeriodicity'),
                   model_uri=DP_MSE.DatasetSeries_frequency, domain=DatasetSeries, range=Optional[Union[dict, "Frequency"]])

slots.DatasetSeries_geographical_coverage = Slot(uri=DCTERMS.spatial, name="DatasetSeries_geographical_coverage", curie=DCTERMS.curie('spatial'),
                   model_uri=DP_MSE.DatasetSeries_geographical_coverage, domain=DatasetSeries, range=Optional[Union[Union[dict, "Location"], list[Union[dict, "Location"]]]])

slots.DatasetSeries_modification_date = Slot(uri=DCTERMS.modified, name="DatasetSeries_modification_date", curie=DCTERMS.curie('modified'),
                   model_uri=DP_MSE.DatasetSeries_modification_date, domain=DatasetSeries, range=Optional[Union[str, XSDDate]])

slots.DatasetSeries_publisher = Slot(uri=DCTERMS.publisher, name="DatasetSeries_publisher", curie=DCTERMS.curie('publisher'),
                   model_uri=DP_MSE.DatasetSeries_publisher, domain=DatasetSeries, range=Optional[Union[dict, Agent]])

slots.DatasetSeries_release_date = Slot(uri=DCTERMS.issued, name="DatasetSeries_release_date", curie=DCTERMS.curie('issued'),
                   model_uri=DP_MSE.DatasetSeries_release_date, domain=DatasetSeries, range=Optional[Union[str, XSDDate]])

slots.DatasetSeries_temporal_coverage = Slot(uri=DCTERMS.temporal, name="DatasetSeries_temporal_coverage", curie=DCTERMS.curie('temporal'),
                   model_uri=DP_MSE.DatasetSeries_temporal_coverage, domain=DatasetSeries, range=Optional[Union[Union[dict, "PeriodOfTime"], list[Union[dict, "PeriodOfTime"]]]])

slots.DatasetSeries_title = Slot(uri=DCTERMS.title, name="DatasetSeries_title", curie=DCTERMS.curie('title'),
                   model_uri=DP_MSE.DatasetSeries_title, domain=DatasetSeries, range=Union[str, list[str]])

slots.DefinedTerm_title = Slot(uri=SCHEMA.name, name="DefinedTerm_title", curie=SCHEMA.curie('name'),
                   model_uri=DP_MSE.DefinedTerm_title, domain=DefinedTerm, range=Optional[str])

slots.Device_has_part = Slot(uri=DCTERMS.hasPart, name="Device_has_part", curie=DCTERMS.curie('hasPart'),
                   model_uri=DP_MSE.Device_has_part, domain=Device, range=Optional[Union[dict[Union[str, DeviceId], Union[dict, "Device"]], list[Union[dict, "Device"]]]])

slots.Device_other_identifier = Slot(uri=ADMS.identifier, name="Device_other_identifier", curie=ADMS.curie('identifier'),
                   model_uri=DP_MSE.Device_other_identifier, domain=Device, range=Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]])

slots.Distribution_access_URL = Slot(uri=DCAT.accessURL, name="Distribution_access_URL", curie=DCAT.curie('accessURL'),
                   model_uri=DP_MSE.Distribution_access_URL, domain=Distribution, range=Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]])

slots.Distribution_access_service = Slot(uri=DCAT.accessService, name="Distribution_access_service", curie=DCAT.curie('accessService'),
                   model_uri=DP_MSE.Distribution_access_service, domain=Distribution, range=Optional[Union[Union[dict, DataService], list[Union[dict, DataService]]]])

slots.Distribution_applicable_legislation = Slot(uri=DCATAP.applicableLegislation, name="Distribution_applicable_legislation", curie=DCATAP.curie('applicableLegislation'),
                   model_uri=DP_MSE.Distribution_applicable_legislation, domain=Distribution, range=Optional[Union[dict[Union[str, LegalResourceId], Union[dict, "LegalResource"]], list[Union[dict, "LegalResource"]]]])

slots.Distribution_availability = Slot(uri=DCATAP.availability, name="Distribution_availability", curie=DCATAP.curie('availability'),
                   model_uri=DP_MSE.Distribution_availability, domain=Distribution, range=Optional[Union[dict, "Concept"]])

slots.Distribution_byte_size = Slot(uri=DCAT.byteSize, name="Distribution_byte_size", curie=DCAT.curie('byteSize'),
                   model_uri=DP_MSE.Distribution_byte_size, domain=Distribution, range=Optional[Union[int, NonNegativeInteger]])

slots.Distribution_checksum = Slot(uri=SPDX.checksum, name="Distribution_checksum", curie=SPDX.curie('checksum'),
                   model_uri=DP_MSE.Distribution_checksum, domain=Distribution, range=Optional[Union[dict, Checksum]])

slots.Distribution_compression_format = Slot(uri=DCAT.compressFormat, name="Distribution_compression_format", curie=DCAT.curie('compressFormat'),
                   model_uri=DP_MSE.Distribution_compression_format, domain=Distribution, range=Optional[Union[dict, "MediaType"]])

slots.Distribution_description = Slot(uri=DCTERMS.description, name="Distribution_description", curie=DCTERMS.curie('description'),
                   model_uri=DP_MSE.Distribution_description, domain=Distribution, range=Optional[Union[str, list[str]]])

slots.Distribution_documentation = Slot(uri=FOAF.page, name="Distribution_documentation", curie=FOAF.curie('page'),
                   model_uri=DP_MSE.Distribution_documentation, domain=Distribution, range=Optional[Union[dict[Union[str, DocumentId], Union[dict, "Document"]], list[Union[dict, "Document"]]]])

slots.Distribution_download_URL = Slot(uri=DCAT.downloadURL, name="Distribution_download_URL", curie=DCAT.curie('downloadURL'),
                   model_uri=DP_MSE.Distribution_download_URL, domain=Distribution, range=Optional[Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]]])

slots.Distribution_format = Slot(uri=DCTERMS.format, name="Distribution_format", curie=DCTERMS.curie('format'),
                   model_uri=DP_MSE.Distribution_format, domain=Distribution, range=Optional[Union[dict, "MediaTypeOrExtent"]])

slots.Distribution_has_policy = Slot(uri=ODRL.hasPolicy, name="Distribution_has_policy", curie=ODRL.curie('hasPolicy'),
                   model_uri=DP_MSE.Distribution_has_policy, domain=Distribution, range=Optional[Union[dict, "Policy"]])

slots.Distribution_language = Slot(uri=DCTERMS.language, name="Distribution_language", curie=DCTERMS.curie('language'),
                   model_uri=DP_MSE.Distribution_language, domain=Distribution, range=Optional[Union[Union[dict, "LinguisticSystem"], list[Union[dict, "LinguisticSystem"]]]])

slots.Distribution_licence = Slot(uri=DCTERMS.license, name="Distribution_licence", curie=DCTERMS.curie('license'),
                   model_uri=DP_MSE.Distribution_licence, domain=Distribution, range=Optional[Union[dict, "LicenseDocument"]])

slots.Distribution_linked_schemas = Slot(uri=DCTERMS.conformsTo, name="Distribution_linked_schemas", curie=DCTERMS.curie('conformsTo'),
                   model_uri=DP_MSE.Distribution_linked_schemas, domain=Distribution, range=Optional[Union[Union[dict, "Standard"], list[Union[dict, "Standard"]]]])

slots.Distribution_media_type = Slot(uri=DCAT.mediaType, name="Distribution_media_type", curie=DCAT.curie('mediaType'),
                   model_uri=DP_MSE.Distribution_media_type, domain=Distribution, range=Optional[Union[dict, "MediaType"]])

slots.Distribution_modification_date = Slot(uri=DCTERMS.modified, name="Distribution_modification_date", curie=DCTERMS.curie('modified'),
                   model_uri=DP_MSE.Distribution_modification_date, domain=Distribution, range=Optional[Union[str, XSDDate]])

slots.Distribution_packaging_format = Slot(uri=DCAT.packageFormat, name="Distribution_packaging_format", curie=DCAT.curie('packageFormat'),
                   model_uri=DP_MSE.Distribution_packaging_format, domain=Distribution, range=Optional[Union[dict, "MediaType"]])

slots.Distribution_release_date = Slot(uri=DCTERMS.issued, name="Distribution_release_date", curie=DCTERMS.curie('issued'),
                   model_uri=DP_MSE.Distribution_release_date, domain=Distribution, range=Optional[Union[str, XSDDate]])

slots.Distribution_rights = Slot(uri=DCTERMS.rights, name="Distribution_rights", curie=DCTERMS.curie('rights'),
                   model_uri=DP_MSE.Distribution_rights, domain=Distribution, range=Optional[Union[dict, "RightsStatement"]])

slots.Distribution_spatial_resolution = Slot(uri=DCAT.spatialResolutionInMeters, name="Distribution_spatial_resolution", curie=DCAT.curie('spatialResolutionInMeters'),
                   model_uri=DP_MSE.Distribution_spatial_resolution, domain=Distribution, range=Optional[Decimal])

slots.Distribution_status = Slot(uri=ADMS.status, name="Distribution_status", curie=ADMS.curie('status'),
                   model_uri=DP_MSE.Distribution_status, domain=Distribution, range=Optional[Union[dict, "Concept"]])

slots.Distribution_temporal_resolution = Slot(uri=DCAT.temporalResolution, name="Distribution_temporal_resolution", curie=DCAT.curie('temporalResolution'),
                   model_uri=DP_MSE.Distribution_temporal_resolution, domain=Distribution, range=Optional[Union[str, Duration]])

slots.Distribution_title = Slot(uri=DCTERMS.title, name="Distribution_title", curie=DCTERMS.curie('title'),
                   model_uri=DP_MSE.Distribution_title, domain=Distribution, range=Optional[Union[str, list[str]]])

slots.Entity_title = Slot(uri=DCTERMS.title, name="Entity_title", curie=DCTERMS.curie('title'),
                   model_uri=DP_MSE.Entity_title, domain=Entity, range=Optional[Union[str, list[str]]])

slots.Entity_description = Slot(uri=DCTERMS.description, name="Entity_description", curie=DCTERMS.curie('description'),
                   model_uri=DP_MSE.Entity_description, domain=Entity, range=Optional[str])

slots.Entity_other_identifier = Slot(uri=ADMS.identifier, name="Entity_other_identifier", curie=ADMS.curie('identifier'),
                   model_uri=DP_MSE.Entity_other_identifier, domain=Entity, range=Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]])

slots.Entity_has_part = Slot(uri=DCTERMS.hasPart, name="Entity_has_part", curie=DCTERMS.curie('hasPart'),
                   model_uri=DP_MSE.Entity_has_part, domain=Entity, range=Optional[Union[dict[Union[str, EntityId], Union[dict, "Entity"]], list[Union[dict, "Entity"]]]])

slots.Entity_part_of = Slot(uri=DCTERMS.isPartOf, name="Entity_part_of", curie=DCTERMS.curie('isPartOf'),
                   model_uri=DP_MSE.Entity_part_of, domain=Entity, range=Optional[Union[dict[Union[str, EntityId], Union[dict, "Entity"]], list[Union[dict, "Entity"]]]])

slots.EvaluatedActivity_other_identifier = Slot(uri=ADMS.identifier, name="EvaluatedActivity_other_identifier", curie=ADMS.curie('identifier'),
                   model_uri=DP_MSE.EvaluatedActivity_other_identifier, domain=EvaluatedActivity, range=Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]])

slots.EvaluatedEntity_title = Slot(uri=DCTERMS.title, name="EvaluatedEntity_title", curie=DCTERMS.curie('title'),
                   model_uri=DP_MSE.EvaluatedEntity_title, domain=EvaluatedEntity, range=Optional[Union[str, list[str]]])

slots.EvaluatedEntity_description = Slot(uri=DCTERMS.description, name="EvaluatedEntity_description", curie=DCTERMS.curie('description'),
                   model_uri=DP_MSE.EvaluatedEntity_description, domain=EvaluatedEntity, range=Optional[str])

slots.EvaluatedEntity_was_generated_by = Slot(uri=PROV.wasGeneratedBy, name="EvaluatedEntity_was_generated_by", curie=PROV.curie('wasGeneratedBy'),
                   model_uri=DP_MSE.EvaluatedEntity_was_generated_by, domain=EvaluatedEntity, range=Optional[Union[dict[Union[str, ActivityId], Union[dict, Activity]], list[Union[dict, Activity]]]])

slots.EvaluatedEntity_other_identifier = Slot(uri=ADMS.identifier, name="EvaluatedEntity_other_identifier", curie=ADMS.curie('identifier'),
                   model_uri=DP_MSE.EvaluatedEntity_other_identifier, domain=EvaluatedEntity, range=Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]])

slots.Identifier_notation = Slot(uri=SKOS.notation, name="Identifier_notation", curie=SKOS.curie('notation'),
                   model_uri=DP_MSE.Identifier_notation, domain=Identifier, range=str)

slots.LicenseDocument_type = Slot(uri=DCTERMS.type, name="LicenseDocument_type", curie=DCTERMS.curie('type'),
                   model_uri=DP_MSE.LicenseDocument_type, domain=LicenseDocument, range=Optional[Union[Union[dict, Concept], list[Union[dict, Concept]]]])

slots.Location_bbox = Slot(uri=DCAT.bbox, name="Location_bbox", curie=DCAT.curie('bbox'),
                   model_uri=DP_MSE.Location_bbox, domain=Location, range=Optional[str])

slots.Location_centroid = Slot(uri=DCAT.centroid, name="Location_centroid", curie=DCAT.curie('centroid'),
                   model_uri=DP_MSE.Location_centroid, domain=Location, range=Optional[str])

slots.Location_geometry = Slot(uri=LOCN.geometry, name="Location_geometry", curie=LOCN.curie('geometry'),
                   model_uri=DP_MSE.Location_geometry, domain=Location, range=Optional[Union[dict, "Geometry"]])

slots.PeriodOfTime_beginning = Slot(uri=TIME.hasBeginning, name="PeriodOfTime_beginning", curie=TIME.curie('hasBeginning'),
                   model_uri=DP_MSE.PeriodOfTime_beginning, domain=PeriodOfTime, range=Optional[Union[dict, "TimeInstant"]])

slots.PeriodOfTime_end = Slot(uri=TIME.hasEnd, name="PeriodOfTime_end", curie=TIME.curie('hasEnd'),
                   model_uri=DP_MSE.PeriodOfTime_end, domain=PeriodOfTime, range=Optional[Union[dict, "TimeInstant"]])

slots.PeriodOfTime_end_date = Slot(uri=DCAT.endDate, name="PeriodOfTime_end_date", curie=DCAT.curie('endDate'),
                   model_uri=DP_MSE.PeriodOfTime_end_date, domain=PeriodOfTime, range=Optional[Union[str, XSDDate]])

slots.PeriodOfTime_start_date = Slot(uri=DCAT.startDate, name="PeriodOfTime_start_date", curie=DCAT.curie('startDate'),
                   model_uri=DP_MSE.PeriodOfTime_start_date, domain=PeriodOfTime, range=Optional[Union[str, XSDDate]])

slots.QualitativeAttribute_value = Slot(uri=PROV.value, name="QualitativeAttribute_value", curie=PROV.curie('value'),
                   model_uri=DP_MSE.QualitativeAttribute_value, domain=QualitativeAttribute, range=str)

slots.QuantitativeAttribute_value = Slot(uri=PROV.value, name="QuantitativeAttribute_value", curie=PROV.curie('value'),
                   model_uri=DP_MSE.QuantitativeAttribute_value, domain=QuantitativeAttribute, range=float)

slots.Relationship_had_role = Slot(uri=DCAT.hadRole, name="Relationship_had_role", curie=DCAT.curie('hadRole'),
                   model_uri=DP_MSE.Relationship_had_role, domain=Relationship, range=Union[Union[dict, "Role"], list[Union[dict, "Role"]]])

slots.Relationship_relation = Slot(uri=DCTERMS.relation, name="Relationship_relation", curie=DCTERMS.curie('relation'),
                   model_uri=DP_MSE.Relationship_relation, domain=Relationship, range=Union[dict[Union[str, ResourceId], Union[dict, "Resource"]], list[Union[dict, "Resource"]]])

slots.Software_has_part = Slot(uri=DCTERMS.hasPart, name="Software_has_part", curie=DCTERMS.curie('hasPart'),
                   model_uri=DP_MSE.Software_has_part, domain=Software, range=Optional[Union[dict[Union[str, SoftwareId], Union[dict, "Software"]], list[Union[dict, "Software"]]]])

slots.Software_other_identifier = Slot(uri=ADMS.identifier, name="Software_other_identifier", curie=ADMS.curie('identifier'),
                   model_uri=DP_MSE.Software_other_identifier, domain=Software, range=Optional[Union[Union[dict, "Identifier"], list[Union[dict, "Identifier"]]]])
