/**
 * Small helpers shared by the app and the loaders.
 *
 * Edge styles follow the diagram legend of the use-case page: solid arrows are slots written in
 * the record (inlined objects), dashed arrows are references by IRI. Edges are curves (bezier).
 */
import { MarkerType } from '@xyflow/react';

export function edgeFor(source, slotName, target, kind) {
  const reference = kind === 'reference';
  return {
    id: `${source}--${slotName}--${target}`,
    source,
    target,
    sourceHandle: slotName,
    type: 'default',
    label: slotName,
    className: reference ? 'tr-edge tr-edge--reference' : 'tr-edge tr-edge--object',
    markerEnd: {
      type: MarkerType.ArrowClosed,
      width: 16,
      height: 16,
      color: reference ? 'var(--tr-edge-ref)' : 'var(--tr-edge-obj)',
    },
    reconnectable: 'target',
    data: { kind },
  };
}

export function newNodeId(className) {
  return `${className.toLowerCase()}-${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 6)}`;
}

/** Short label of a node: title, else the tail of its IRI, else the class name. */
export function nodeLabel(node, schema, iri = null) {
  const { className, values = {} } = node.data ?? {};
  const title = Array.isArray(values.title) ? values.title[0] : values.title;
  if (title && String(title).trim()) return String(title).trim();
  const idSlot = schema?.identifierOf(className) ?? 'id';
  const id = iri ?? values[idSlot];
  if (id && String(id).trim() && node.data?.idMode !== 'auto') {
    const tail = String(id).trim().split(/[/#:]/).filter(Boolean).pop();
    if (tail) return tail;
  }
  return className ?? 'node';
}
