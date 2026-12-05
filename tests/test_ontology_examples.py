import runpy
from pathlib import Path
from shutil import copyfile

import pytest
from rdflib import RDF, Graph, Namespace

ROOT = Path(__file__).resolve().parents[1]
MANAGER = ROOT / "OASIS-MAN" / "Python"
SWB = ROOT / "AO2022-addendum" / "UseCase"
OASIS = Namespace("http://www.dmi.unict.it/oasis.owl#")


@pytest.fixture
def ontology_dir(monkeypatch, tmp_path):
    files = {
        f"https://www.dmi.unict.it/santamaria/projects/oasis/sources/{name}": (
            ROOT / "OASIS-ontologies" / name
        )
        for name in ("oasis.owl", "oasis-abox.owl")
    }
    parse = Graph.parse

    def parse_with_local_ontologies(graph, source=None, *args, **kwargs):
        if isinstance(source, str) and source in files:
            source = files[source]
        return parse(graph, source, *args, **kwargs)

    monkeypatch.setattr(Graph, "parse", parse_with_local_ontologies)
    monkeypatch.chdir(tmp_path)
    destination = tmp_path / "ontologies"
    destination.mkdir()
    return destination


def test_behavior_manager_example(monkeypatch, ontology_dir):
    monkeypatch.syspath_prepend(str(MANAGER / "source"))
    runpy.run_path(str(MANAGER / "test" / "Test-BehaviorManager.py"))

    agent = Graph().parse(ontology_dir / "agent.owl", format="xml")
    namespace = Namespace("http://www.test.org/myOntology#")
    assert (namespace.MyAgent, RDF.type, OASIS.Agent) in agent
    for name in ("agentTemplate.owl", "agentAction.owl", "agentPlan.owl"):
        assert len(Graph().parse(ontology_dir / name, format="xml")) > 0


def test_smart_contract_example(monkeypatch, ontology_dir):
    monkeypatch.syspath_prepend(str(SWB))
    for name in ("ether-oasis.owl", "swb-cs.owl"):
        copyfile(SWB / "test" / "ontologies" / name, ontology_dir / name)

    runpy.run_path(str(SWB / "test" / "swb-cs.py"))

    graph = Graph().parse(ontology_dir / "swb-example.owl", format="xml")
    namespace = Namespace("http://www.dmi.unict.it/swb.owl#")
    assert (namespace.SWB_smart_contract_agent, RDF.type, OASIS.Agent) in graph
