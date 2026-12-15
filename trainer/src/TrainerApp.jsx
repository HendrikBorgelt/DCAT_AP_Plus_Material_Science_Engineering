/**
 * TrainerApp — the workspace of one exercise (one limited pattern).
 *
 * Adapted from App.jsx of React_flow_test: the same canvas, nodes, guided connections (ghost
 * node) and validation bar, but
 *   - only the classes and slots of the pattern are offered,
 *   - nodes grow with "+ add field" instead of hiding slots in collapsed sections,
 *   - the task, a live checklist and the live record sit in a side panel,
 *   - the workspace lives inside a documentation page and can switch to a focus mode that
 *     fills the window below the site header, with the site navigation one click away,
 *   - records that already exist (a simulated registry and the records of the other
 *     exercises, see catalog.js) can be picked by their IRI instead of being described again.
 */
import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import {
  ReactFlow, Background, Controls, MiniMap,
  applyEdgeChanges, applyNodeChanges, reconnectEdge, useReactFlow,
} from '@xyflow/react';
import { ClassNode } from './nodes/ClassNode';
import { GhostNode } from './nodes/GhostNode';
import { SidePanel } from './components/SidePanel';
import { ValidationBar } from './components/ValidationBar';
import { TrainerContext } from './TrainerContext';
import { initialShown, typeFamily } from './pattern';
import { isLinkSlot } from './schema/model';
import { edgeFor, newNodeId, nodeLabel } from './graph';
import { evaluateChecks, violationsOf } from './checks';
import { graphToRecords, recordsToJson, recordsToYaml } from './io/toRecord';
import { existingSubgraph, recordsToGraph } from './io/fromRecord';
import { computeIris, newAutoKey } from './iri';
import { STORAGE_PREFIX, createCatalog, readOwnRecords } from './catalog';

const nodeTypes = { classNode: ClassNode, ghostNode: GhostNode };
const NODE_W = 300;
const LINK_GAP = 150; // space between a node and a node created from one of its links

/** The first place at (x, y) or below it where a new node does not cover a node on the canvas. */
function freeSpot(nodes, x, y, w = NODE_W, h = 180) {
  const boxes = nodes.filter(n => n.type === 'classNode').map(n => ({
    x: n.position.x, y: n.position.y, w: n.measured?.width ?? NODE_W, h: n.measured?.height ?? 200,
  }));
  let top = y;
  for (let i = 0; i < 100; i += 1) {
    const hit = boxes.find(b => x < b.x + b.w + 24 && x + w + 24 > b.x && top < b.y + b.h + 32 && top + h + 32 > b.y);
    if (!hit) break;
    top = hit.y + hit.h + 48;
  }
  return { x, y: top };
}

/** Data of a new record: its IRI is generated (see iri.js). */
function newNodeData(pattern, schema, className, values = {}) {
  return {
    className,
    values: { ...values },
    shown: initialShown(pattern, schema, className),
    idMode: 'auto',
    autoKey: newAutoKey(),
  };
}

function startGraph(pattern, schema) {
  const nodes = (pattern.start?.nodes ?? [])
    .filter(n => schema.hasClass(n.class))
    .map((n, i) => ({
      id: newNodeId(n.class),
      type: 'classNode',
      position: { x: i * (NODE_W + 200), y: 0 },
      data: newNodeData(pattern, schema, n.class, n.values),
    }));
  return { nodes, edges: [] };
}

/** Nodes written inside `nodeId` (solid links, recursively) and the read-only parts it shows. */
function partsOf(nodeId, nodes, edges) {
  const out = new Set();
  const queue = [nodeId];
  while (queue.length) {
    const id = queue.shift();
    for (const e of edges) {
      if (e.source === id && e.data?.kind === 'object' && !out.has(e.target) && e.target !== nodeId) {
        out.add(e.target);
        queue.push(e.target);
      }
    }
  }
  for (const n of nodes) if (n.data?.lockedBy === nodeId) out.add(n.id);
  return out;
}

function loadSaved(pattern, schema) {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_PREFIX + pattern.id) ?? 'null');
    if (!saved || saved.v !== 1 || !Array.isArray(saved.nodes)) return null;
    const nodes = saved.nodes.filter(n => n.type === 'classNode' && schema.hasClass(n.data?.className));
    const ids = new Set(nodes.map(n => n.id));
    const edges = (saved.edges ?? []).filter(e => ids.has(e.source) && ids.has(e.target));
    return nodes.length ? { nodes, edges } : null;
  } catch {
    return null;
  }
}

function useMaterialColorMode() {
  const read = () => (document.body.getAttribute('data-md-color-scheme') === 'slate' ? 'dark' : 'light');
  const [mode, setMode] = useState(read);
  useEffect(() => {
    const mo = new MutationObserver(() => setMode(read()));
    mo.observe(document.body, { attributes: true, attributeFilter: ['data-md-color-scheme'] });
    return () => mo.disconnect();
  }, []);
  return mode;
}

function download(text, filename, mime) {
  const url = URL.createObjectURL(new Blob([text], { type: mime }));
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}

const MOBILE_NAV = '(max-width: 76.234375em)'; // below this width Material shows the nav as a drawer

export function TrainerApp({ schema, pattern, catalogRaw, taskHtml, host }) {
  const initial = useMemo(() => loadSaved(pattern, schema) ?? startGraph(pattern, schema), []); // eslint-disable-line react-hooks/exhaustive-deps
  // the registry, plus what was built in the other exercises (read once, when the page opens)
  const catalog = useMemo(() => createCatalog(catalogRaw, schema, readOwnRecords(schema, pattern.id)), []); // eslint-disable-line react-hooks/exhaustive-deps
  const [nodes, setNodes] = useState(initial.nodes);
  const [edges, setEdges] = useState(initial.edges);
  const [activeHandle, setActiveHandle] = useState(null); // { nodeId, handleId } | null
  const [view, setView] = useState('work'); // 'work' | 'example'
  const [panelOpen, setPanelOpen] = useState(true);
  const [tab, setTab] = useState('task');
  const [focus, setFocus] = useState(false);
  const [navOpen, setNavOpen] = useState(false);
  const [copied, setCopied] = useState(false);
  const [fitToken, setFitToken] = useState(0);
  const savedWork = useRef(null);
  const rootRef = useRef(null);
  const canvasRef = useRef(null);
  const violationCursor = useRef(0);
  const colorMode = useMaterialColorMode();
  const { screenToFlowPosition, fitView, getNodes, getEdges, getInternalNode } = useReactFlow();

  // ── Save the user's graph in the browser (per exercise) ───────────────────
  // The other exercises read it too: the records made here can be picked there.
  useEffect(() => {
    if (view !== 'work') return undefined;
    const t = setTimeout(() => {
      const ns = nodes.filter(n => n.type === 'classNode')
        .map(({ id, type, position, data, deletable }) => ({ id, type, position, data, ...(deletable === false ? { deletable } : {}) }));
      const es = edges.filter(e => !e.data?.isGhost);
      try {
        localStorage.setItem(STORAGE_PREFIX + pattern.id, JSON.stringify({ v: 1, title: pattern.title, nodes: ns, edges: es }));
      } catch { /* storage full or blocked */ }
    }, 400);
    return () => clearTimeout(t);
  }, [nodes, edges, view, pattern.id, pattern.title]);

  const iris = useMemo(() => computeIris(nodes, edges, schema), [nodes, edges, schema]);

  // ── Fit the view after loading a graph or changing the size of the workspace ─
  useEffect(() => {
    if (!fitToken) return undefined;
    const t = setTimeout(() => fitView({ padding: 0.15, maxZoom: 1, duration: 300 }), 80);
    return () => clearTimeout(t);
  }, [fitToken, fitView]);

  const onNodesChange = useCallback(ch => setNodes(ns => applyNodeChanges(ch, ns)), []);
  const onEdgesChange = useCallback(ch => setEdges(es => applyEdgeChanges(ch, es)), []);

  // ── Links ─────────────────────────────────────────────────────────────────
  const dismissGhost = useCallback(() => {
    setNodes(ns => (ns.some(n => n.type === 'ghostNode') ? ns.filter(n => n.type !== 'ghostNode') : ns));
    setEdges(es => (es.some(e => e.data?.isGhost) ? es.filter(e => !e.data?.isGhost) : es));
    setActiveHandle(null);
  }, []);

  const addLink = useCallback((source, slotName, target) => {
    const src = getNodes().find(n => n.id === source);
    const slot = src && schema.slot(src.data.className, slotName);
    if (!slot || !isLinkSlot(slot)) return;
    setEdges(es => {
      let next = es.filter(e => !e.data?.isGhost);
      if (!slot.multivalued) next = next.filter(e => !(e.source === source && e.sourceHandle === slotName));
      if (next.some(e => e.source === source && e.sourceHandle === slotName && e.target === target)) return next;
      return [...next, edgeFor(source, slotName, target, slot.kind)];
    });
    // keep the link row when the link is removed later
    setNodes(ns => ns.map(n => (n.id === source && !(n.data.shown ?? []).includes(slotName)
      ? { ...n, data: { ...n.data, shown: [...(n.data.shown ?? []), slotName] } }
      : n)));
  }, [getNodes, schema]);

  const linkTargetOk = useCallback((sourceClass, slotName, targetNode) => {
    const slot = schema.slot(sourceClass, slotName);
    if (!slot || !isLinkSlot(slot) || targetNode?.type !== 'classNode') return false;
    if (targetNode.data.lockedBy) return false; // a part of an existing record
    if (slot.kind === 'object' && targetNode.data.existing) return false; // existing: by IRI only
    return (slot.ranges ?? [slot.range]).some(r => schema.isA(targetNode.data.className, r));
  }, [schema]);

  const isValidConnection = useCallback(conn => {
    const all = getNodes();
    const src = all.find(n => n.id === conn.source);
    const tgt = all.find(n => n.id === conn.target);
    if (!src || !tgt || src.id === tgt.id) return false;
    if (src.data?.existing || src.data?.lockedBy) return false; // read-only
    if (src.type === 'ghostNode') {
      const real = all.find(n => n.id === src.data.sourceNodeId);
      return !!real && real.id !== tgt.id && linkTargetOk(real.data.className, src.data.slotName, tgt);
    }
    return linkTargetOk(src.data.className, conn.sourceHandle, tgt);
  }, [getNodes, linkTargetOk]);

  const onConnect = useCallback(params => {
    const src = getNodes().find(n => n.id === params.source);
    if (src?.type === 'ghostNode') addLink(src.data.sourceNodeId, src.data.slotName, params.target);
    else addLink(params.source, params.sourceHandle, params.target);
    dismissGhost();
  }, [getNodes, addLink, dismissGhost]);

  const onReconnect = useCallback((oldEdge, conn) => {
    if (!isValidConnection(conn)) return;
    setEdges(es => reconnectEdge(oldEdge, conn, es));
  }, [isValidConnection]);

  // Click on a link row: a ghost node opens next to the source node (React_flow_test GC-002)
  const onSlotClick = useCallback((nodeId, slotName) => {
    if (activeHandle?.nodeId === nodeId && activeHandle?.handleId === slotName) { dismissGhost(); return; }
    const src = getNodes().find(n => n.id === nodeId);
    if (!src) return;
    const slot = schema.slot(src.data.className, slotName);
    const width = getInternalNode(nodeId)?.measured?.width ?? NODE_W;
    const gId = `ghost-${Date.now()}`;
    setActiveHandle({ nodeId, handleId: slotName });
    setNodes(ns => [...ns.filter(n => n.type !== 'ghostNode'), {
      id: gId,
      type: 'ghostNode',
      position: freeSpot(getNodes(), src.position.x + width + LINK_GAP, src.position.y),
      data: { slotName, sourceNodeId: nodeId, kind: slot?.kind },
      selectable: false,
      deletable: false,
    }]);
    setEdges(es => [...es.filter(e => !e.data?.isGhost), {
      id: `ghost-edge-${gId}`,
      source: nodeId,
      sourceHandle: slotName,
      target: gId,
      type: 'straight',
      className: 'tr-edge tr-edge--ghost',
      selectable: false,
      deletable: false,
      data: { isGhost: true },
    }]);
  }, [activeHandle, dismissGhost, getNodes, getInternalNode, schema]);

  const compatible = useMemo(() => {
    const empty = { classes: [], nodeIds: new Set(), nodes: [], records: [] };
    if (!activeHandle) return empty;
    const src = nodes.find(n => n.id === activeHandle.nodeId);
    if (!src) return empty;
    const slot = schema.slot(src.data.className, activeHandle.handleId);
    const classes = schema.targetClasses(src.data.className, activeHandle.handleId, pattern.classNames);
    const fits = nodes.filter(n => n.id !== src.id && linkTargetOk(src.data.className, activeHandle.handleId, n));
    // existing records fit links by IRI only; the ones already on the canvas are listed as nodes
    const onCanvas = new Set(nodes.filter(n => n.data?.existing).map(n => iris.get(n.id)));
    const records = slot?.kind === 'reference'
      ? catalog.candidatesForSlot(src.data.className, activeHandle.handleId).filter(r => !onCanvas.has(r.iri))
      : [];
    return {
      classes,
      nodeIds: new Set(fits.map(n => n.id)),
      nodes: fits.map(n => ({ id: n.id, label: nodeLabel(n, schema, iris.get(n.id)), className: n.data.className })),
      records,
    };
  }, [activeHandle, nodes, schema, pattern.classNames, linkTargetOk, catalog, iris]);

  const ghostPosition = useCallback(() => {
    const ghost = getNodes().find(n => n.type === 'ghostNode');
    const src = getNodes().find(n => n.id === activeHandle?.nodeId);
    return ghost?.position ?? freeSpot(getNodes(), (src?.position.x ?? 0) + NODE_W + LINK_GAP, src?.position.y ?? 0);
  }, [activeHandle, getNodes]);

  const onCreateAndConnect = useCallback(className => {
    if (!activeHandle) return;
    const position = ghostPosition();
    const id = newNodeId(className);
    setNodes(ns => [...ns.filter(n => n.type !== 'ghostNode'), {
      id, type: 'classNode', position, data: newNodeData(pattern, schema, className),
    }]);
    addLink(activeHandle.nodeId, activeHandle.handleId, id);
    setActiveHandle(null);
  }, [activeHandle, addLink, ghostPosition, pattern, schema]);

  // Link to a record that already exists: it comes onto the canvas read-only
  const onConnectRecord = useCallback(entry => {
    if (!activeHandle) return;
    const position = ghostPosition();
    const id = newNodeId(entry.class);
    const sub = existingSubgraph(entry, schema, pattern, id, position);
    setNodes(ns => [...ns.filter(n => n.type !== 'ghostNode'),
      { id, type: 'classNode', position, data: sub.rootData }, ...sub.nodes]);
    setEdges(es => [...es, ...sub.edges]);
    addLink(activeHandle.nodeId, activeHandle.handleId, id);
    setActiveHandle(null);
  }, [activeHandle, addLink, ghostPosition, pattern, schema]);

  const onConnectExisting = useCallback(targetId => {
    if (!activeHandle) return;
    addLink(activeHandle.nodeId, activeHandle.handleId, targetId);
    dismissGhost();
  }, [activeHandle, addLink, dismissGhost]);

  const onRemoveSlotEdges = useCallback((nodeId, slotName) => {
    setEdges(es => es.filter(e => !(e.source === nodeId && e.sourceHandle === slotName)));
  }, []);

  // ── IRIs: pick an existing record, or make the node a new record ("auto") ─
  const onPickExisting = useCallback((nodeId, entry) => {
    const all = getNodes();
    const allEdges = getEdges();
    const node = all.find(n => n.id === nodeId);
    if (!node) return;
    const drop = partsOf(nodeId, all, allEdges);
    const currentIris = computeIris(all, allEdges, schema);
    const twin = all.find(n => n.id !== nodeId && n.data?.existing && currentIris.get(n.id) === entry.iri);
    if (twin) {
      // the record is on the canvas already: the links of this node go to it
      drop.add(nodeId);
      setNodes(ns => ns.filter(n => !drop.has(n.id)));
      setEdges(es => es
        .filter(e => !drop.has(e.source) && !(drop.has(e.target) && e.target !== nodeId))
        .map(e => (e.target === nodeId ? edgeFor(e.source, e.sourceHandle, twin.id, e.data?.kind) : e)));
      return;
    }
    const sub = existingSubgraph(entry, schema, pattern, nodeId, node.position);
    setNodes(ns => [
      ...ns.filter(n => !drop.has(n.id)).map(n => (n.id === nodeId ? { ...n, data: sub.rootData } : n)),
      ...sub.nodes,
    ]);
    setEdges(es => [
      ...es.filter(e => e.source !== nodeId && !drop.has(e.source) && !drop.has(e.target)),
      ...sub.edges,
    ]);
  }, [getNodes, getEdges, schema, pattern]);

  const onMakeAuto = useCallback(nodeId => {
    const all = getNodes();
    const node = all.find(n => n.id === nodeId);
    if (!node || node.data.idMode === 'auto') return;
    if (node.data.existing) {
      const drop = new Set(all.filter(n => n.data?.lockedBy === nodeId).map(n => n.id));
      setNodes(ns => ns.filter(n => !drop.has(n.id)).map(n => (n.id === nodeId
        ? { ...n, data: newNodeData(pattern, schema, node.data.className) }
        : n)));
      setEdges(es => es.filter(e => e.source !== nodeId && !drop.has(e.source) && !drop.has(e.target)));
      return;
    }
    // an IRI that came with the data: keep the values, generate the IRI
    const idSlot = schema.identifierOf(node.data.className);
    const values = { ...node.data.values };
    if (idSlot) delete values[idSlot];
    setNodes(ns => ns.map(n => (n.id === nodeId
      ? { ...n, data: { ...n.data, values, idMode: 'auto', autoKey: n.data.autoKey ?? newAutoKey() } }
      : n)));
  }, [getNodes, pattern, schema]);

  // ── Type of a node: switch it to another subclass in place ────────────────
  const slotAccepts = useCallback((sourceClass, slotName, className) => {
    const slot = schema.slot(sourceClass, slotName);
    return !!slot && (slot.ranges ?? [slot.range]).some(r => schema.isA(className, r));
  }, [schema]);

  const typesFor = useCallback((nodeId, className) => {
    const family = typeFamily(pattern, schema, className);
    if (!family) return null;
    // a type must fit the links that point to the node
    const classOf = new Map(getNodes().map(n => [n.id, n.data?.className]));
    const incoming = getEdges().filter(e => e.target === nodeId && !e.data?.isGhost);
    const types = family.types.filter(c => c === className
      || incoming.every(e => slotAccepts(classOf.get(e.source), e.sourceHandle, c)));
    return types.length > 1 ? { ...family, types } : null;
  }, [getNodes, getEdges, pattern, schema, slotAccepts]);

  const onChangeType = useCallback((nodeId, className) => {
    const classOf = new Map(getNodes().map(n => [n.id, n.data?.className]));
    // values of slots that the new type does not have stay on the node but are not written:
    // they are back when the user switches back
    setNodes(ns => ns.map(n => {
      if (n.id !== nodeId) return n;
      const shown = (n.data.shown ?? []).filter(s => schema.slot(className, s));
      return { ...n, data: { ...n.data, className, shown: [...new Set([...initialShown(pattern, schema, className), ...shown])] } };
    }));
    setEdges(es => es.filter(e => e.source !== nodeId || e.data?.isGhost
      || slotAccepts(className, e.sourceHandle, classOf.get(e.target))));
  }, [getNodes, pattern, schema, slotAccepts]);

  // Deleting an existing record also removes the read-only parts it shows
  const removeNodes = useCallback(ids => {
    const all = getNodes();
    const drop = new Set(ids);
    for (const n of all) if (drop.has(n.data?.lockedBy)) drop.add(n.id);
    setNodes(ns => ns.filter(n => !drop.has(n.id)));
    setEdges(es => es.filter(e => !drop.has(e.source) && !drop.has(e.target)));
  }, [getNodes]);

  const onDeleteNode = useCallback(id => removeNodes([id]), [removeNodes]);
  const onNodesDelete = useCallback(deleted => {
    if (deleted.some(n => n.data?.existing)) removeNodes(deleted.map(n => n.id));
  }, [removeNodes]);

  // ── Derived state ─────────────────────────────────────────────────────────
  const { edgesBySource, referencedIds, embeddedIds } = useMemo(() => {
    const bySource = new Map();
    const referenced = new Set();
    const embedded = new Set();
    for (const e of edges) {
      if (e.data?.isGhost) continue;
      if (!bySource.has(e.source)) bySource.set(e.source, []);
      bySource.get(e.source).push(e);
      (e.data?.kind === 'reference' ? referenced : embedded).add(e.target);
    }
    return { edgesBySource: bySource, referencedIds: referenced, embeddedIds: embedded };
  }, [edges]);

  const checks = useMemo(() => evaluateChecks(pattern.checks, nodes, edges, schema, iris), [pattern.checks, nodes, edges, schema, iris]);
  const violations = useMemo(() => violationsOf(nodes, edges, schema, iris, catalog), [nodes, edges, schema, iris, catalog]);

  const records = useMemo(
    () => ((panelOpen && tab === 'record') ? graphToRecords(nodes, edges, schema, iris) : null),
    [panelOpen, tab, nodes, edges, schema, iris],
  );
  const yamlText = useMemo(() => (records ? recordsToYaml(records) : ''), [records]);

  const ctxValue = useMemo(() => ({
    schema, pattern, catalog, iris, activeHandle,
    compatibleClasses: compatible.classes,
    compatibleNodeIds: compatible.nodeIds,
    compatibleNodes: compatible.nodes,
    compatibleRecords: compatible.records,
    edgesBySource, referencedIds, embeddedIds,
    onSlotClick, onDismissGhost: dismissGhost, onCreateAndConnect, onConnectExisting, onConnectRecord,
    onRemoveSlotEdges, onPickExisting, onMakeAuto, onDeleteNode, typesFor, onChangeType,
  }), [schema, pattern, catalog, iris, activeHandle, compatible, edgesBySource, referencedIds, embeddedIds,
    onSlotClick, dismissGhost, onCreateAndConnect, onConnectExisting, onConnectRecord, onRemoveSlotEdges,
    onPickExisting, onMakeAuto, onDeleteNode, typesFor, onChangeType]);

  // ── Actions ───────────────────────────────────────────────────────────────
  const addClassNode = useCallback(className => {
    const r = canvasRef.current?.getBoundingClientRect();
    const jitter = () => Math.round((Math.random() - 0.5) * 80);
    const position = r
      ? screenToFlowPosition({ x: r.left + r.width / 2 + jitter(), y: r.top + r.height / 3 + jitter() })
      : { x: 0, y: 0 };
    position.x -= NODE_W / 2;
    setNodes(ns => [...ns, {
      id: newNodeId(className), type: 'classNode', position, data: newNodeData(pattern, schema, className),
    }]);
  }, [pattern, schema, screenToFlowPosition]);

  const showExample = () => {
    if (!pattern.solution) return;
    savedWork.current = {
      nodes: nodes.filter(n => n.type === 'classNode'),
      edges: edges.filter(e => !e.data?.isGhost),
    };
    const entries = Array.isArray(pattern.solution) ? pattern.solution : [pattern.solution];
    const g = recordsToGraph(entries, schema, pattern, catalog);
    setActiveHandle(null);
    setNodes(g.nodes);
    setEdges(g.edges);
    setView('example');
    setFitToken(t => t + 1);
  };

  const backToWork = () => {
    const w = savedWork.current ?? { nodes: [], edges: [] };
    setNodes(w.nodes);
    setEdges(w.edges);
    setView('work');
    setFitToken(t => t + 1);
  };

  const reset = () => {
    // eslint-disable-next-line no-alert
    if (!window.confirm('Start this exercise again? Your graph will be removed.')) return;
    const g = startGraph(pattern, schema);
    setActiveHandle(null);
    setNodes(g.nodes);
    setEdges(g.edges);
    setFitToken(t => t + 1);
  };

  const onDownload = format => {
    const recs = graphToRecords(nodes, edges, schema, iris);
    if (format === 'json') download(recordsToJson(recs), `${pattern.id}.json`, 'application/json');
    else download(recordsToYaml(recs), `${pattern.id}.yaml`, 'text/yaml');
  };

  const onCopy = () => {
    navigator.clipboard?.writeText(yamlText).then(() => {
      setCopied(true);
      setTimeout(() => setCopied(false), 1500);
    });
  };

  const nextViolation = () => {
    if (!violations.length) return;
    const v = violations[violationCursor.current % violations.length];
    violationCursor.current += 1;
    fitView({ nodes: [{ id: v.nodeId }], duration: 400, maxZoom: 1.1, padding: 0.5 });
  };

  // ── Focus mode and site navigation ────────────────────────────────────────
  useEffect(() => {
    const html = document.documentElement;
    html.classList.toggle('dpmse-focus', focus);
    host.classList.toggle('dpmse-trainer--focus', focus);
    if (!focus) setNavOpen(false);
    setFitToken(t => t + 1);
    return () => {
      html.classList.remove('dpmse-focus', 'dpmse-nav-open');
      host.classList.remove('dpmse-trainer--focus');
    };
  }, [focus, host]);

  useEffect(() => {
    document.documentElement.classList.toggle('dpmse-nav-open', focus && navOpen);
  }, [focus, navOpen]);

  const toggleSiteNav = () => {
    if (window.matchMedia(MOBILE_NAV).matches) {
      const drawer = document.getElementById('__drawer'); // Material's own nav drawer
      if (drawer) drawer.checked = !drawer.checked;
      return;
    }
    setNavOpen(o => !o);
  };

  // Escape closes, in this order: site navigation, open link, focus mode
  useEffect(() => {
    const onKey = e => {
      if (e.key !== 'Escape') return;
      const drawer = document.getElementById('__drawer'); // narrow screens: Material's drawer
      if (drawer?.checked) drawer.checked = false;
      else if (navOpen) setNavOpen(false);
      else if (activeHandle) dismissGhost();
      else if (focus) setFocus(false);
    };
    document.addEventListener('keydown', onKey);
    return () => document.removeEventListener('keydown', onKey);
  }, [navOpen, activeHandle, focus, dismissGhost]);

  // Keys typed in the workspace are not site shortcuts (Material: n/p = next/previous page,
  // s, f, / = search). Material listens on window, so stopping at document is enough.
  useEffect(() => {
    const stop = e => { if (rootRef.current?.contains(e.target)) e.stopPropagation(); };
    document.addEventListener('keydown', stop);
    return () => document.removeEventListener('keydown', stop);
  }, []);

  const focusRoot = () => {
    if (!rootRef.current?.contains(document.activeElement)) rootRef.current?.focus({ preventScroll: true });
  };

  return (
    <div ref={rootRef} tabIndex={-1} className={`dpmse-tr tr-root tr-root--${colorMode}`} onPointerDownCapture={focusRoot}>
      <div className="tr-toolbar">
        <button
          className={`tr-tbtn${panelOpen ? ' tr-tbtn--on' : ''}`}
          onClick={() => setPanelOpen(o => !o)}
          title="Show or hide the task panel"
        >◧ Task panel</button>
        <span className="tr-toolbar__title">{pattern.title}</span>
        {pattern.module && <span className="tr-toolbar__module">{pattern.module}</span>}
        <span className="tr-toolbar__spacer" />
        {pattern.solution && (view === 'work'
          ? <button className="tr-tbtn" onClick={showExample} title="Load an example solution (your graph is kept)">Show example</button>
          : <button className="tr-tbtn tr-tbtn--on" onClick={backToWork}>Back to my graph</button>)}
        <button className="tr-tbtn" onClick={reset} disabled={view !== 'work'} title="Start the exercise again">Reset</button>
        <span className="tr-toolbar__sep" />
        {focus && (
          <button className={`tr-tbtn${navOpen ? ' tr-tbtn--on' : ''}`} onClick={toggleSiteNav} title="Show the site navigation">☰ Site</button>
        )}
        <button
          className="tr-tbtn tr-tbtn--primary"
          onClick={() => setFocus(f => !f)}
          title={focus ? 'Back to the page (Esc)' : 'Use the whole window below the header for the workspace'}
        >{focus ? '⤡ Exit focus' : '⤢ Focus mode'}</button>
      </div>

      <div className="tr-main">
        {panelOpen && (
          <SidePanel
            tab={tab}
            onTab={setTab}
            taskHtml={taskHtml}
            checks={checks}
            schema={schema}
            pattern={pattern}
            onAddClass={addClassNode}
            yamlText={yamlText}
            onDownload={onDownload}
            onCopy={onCopy}
            copied={copied}
          />
        )}
        <div className="tr-canvas" ref={canvasRef}>
          {view === 'example' && (
            <div className="tr-banner">
              Example solution. Your own graph is kept.
              <button className="tr-btn tr-btn--small" onClick={backToWork}>Back to my graph</button>
            </div>
          )}
          <TrainerContext.Provider value={ctxValue}>
            <ReactFlow
              nodes={nodes}
              edges={edges}
              nodeTypes={nodeTypes}
              onNodesChange={onNodesChange}
              onEdgesChange={onEdgesChange}
              onNodesDelete={onNodesDelete}
              onConnect={onConnect}
              isValidConnection={isValidConnection}
              onReconnect={onReconnect}
              onPaneClick={dismissGhost}
              colorMode={colorMode}
              fitView
              fitViewOptions={{ padding: 0.2, maxZoom: 1 }}
              minZoom={0.15}
              maxZoom={1.75}
              // On the page, the wheel scrolls the page (Ctrl + wheel zooms); in focus mode it zooms.
              zoomOnScroll={focus}
              preventScrolling={focus}
              attributionPosition="top-right"
            >
              <Background gap={22} size={1.2} />
              <Controls showInteractive={false} position="bottom-left" />
              <MiniMap pannable zoomable position="bottom-right" className="tr-minimap" />
            </ReactFlow>
          </TrainerContext.Provider>
          {!focus && <div className="tr-hint">Ctrl + wheel: zoom · drag: move</div>}
          <ValidationBar violations={violations} onNext={nextViolation} />
        </div>
      </div>
      {focus && navOpen && <div className="tr-nav-backdrop" onClick={() => setNavOpen(false)} />}
    </div>
  );
}
