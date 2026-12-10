/**
 * ClassNode — one record (or part of a record) on the canvas.
 *
 * Unlike the SchemaNode of React_flow_test, slots are not hidden in collapsed sections. A node
 * shows only what matters right now:
 *   - its IRI: generated ("auto") or an existing record picked from a list (IdField),
 *   - the required slots,
 *   - the slots the exercise shows from the start,
 *   - every slot that has a value or a link,
 *   - and the slots the user added with "+ add field" at the bottom of the node.
 * A field the user added can be taken away again with its "×".
 *
 * Link slots are rows with a handle on the right. Clicking a row starts the guided connection
 * (ghost node with the classes and existing records that fit), dragging the handle connects to
 * a node directly.
 *
 * A record that already exists (picked by its IRI) is shown read-only: it is described once,
 * elsewhere, and is only referred to here. Its parts (e.g. the segments of a heat-treatment
 * SOP) are read-only nodes linked to it.
 */
import { useLayoutEffect, useMemo } from 'react';
import { Handle, Position, useReactFlow, useUpdateNodeInternals } from '@xyflow/react';
import { isLinkSlot } from '../schema/model';
import { allowedSlots } from '../pattern';
import { isEmpty } from '../io/toRecord';
import { useTrainer } from '../TrainerContext';
import { AddFieldMenu, FieldControl, IdField, KIND_ICON, KIND_LABEL, ReadOnlyFields } from './fields';

function orderSlots(slots, shown) {
  const rank = new Map();
  ['title', 'description', ...shown].forEach((n, i) => { if (n && !rank.has(n)) rank.set(n, i); });
  return [...slots].sort((a, b) => (rank.get(a.name) ?? 1e6) - (rank.get(b.name) ?? 1e6));
}

const ORIGIN_TAG = {
  registry: ['registry', 'This record already exists in the registry. It is only referred to by its IRI here; its values are shown for information.'],
  yours: ['yours', 'You made this record in another exercise. It is only referred to by its IRI here.'],
};

function LockedNode({ id, data, selected, ctx }) {
  const { schema, catalog } = ctx;
  const updateNodeInternals = useUpdateNodeInternals();
  const { className, values = {}, refs, parts, existing, lockedBy } = data;
  const info = schema.cls(className);
  const myEdges = ctx.edgesBySource.get(id) ?? [];
  const partSlots = [...new Set(myEdges.filter(e => e.data?.kind === 'object').map(e => e.sourceHandle))];
  const idSlot = schema.identifierOf(className);
  const title = Array.isArray(values.title) ? values.title[0] : values.title;
  const [tag, tagTitle] = existing ? (ORIGIN_TAG[existing.origin] ?? ORIGIN_TAG.registry) : ['part', 'A part of an existing record, read-only.'];
  const partKey = partSlots.join('|');
  useLayoutEffect(() => { updateNodeInternals(id); }, [id, partKey, updateNodeInternals]);

  return (
    <div className={['tr-node', 'tr-node--locked', existing ? 'tr-node--existing' : 'tr-node--part',
      selected ? 'tr-node--selected' : '',
      ctx.activeHandle && ctx.activeHandle.nodeId !== id && !ctx.compatibleNodeIds.has(id) ? 'tr-node--incompatible' : '',
      ctx.compatibleNodeIds.has(id) ? 'tr-node--compatible' : '',
    ].filter(Boolean).join(' ')}>
      <div className="tr-node__header" title={info?.description}>
        <Handle type="target" position={Position.Left} className="tr-handle tr-handle--in" />
        <div className="tr-node__titles">
          <span className="tr-node__class">{className}</span>
          {title && <span className="tr-node__subtitle">{title}</span>}
        </div>
        <span className={`tr-node__tag tr-node__tag--${tag}`} title={tagTitle}>{tag}</span>
        {existing && !lockedBy && (
          <button className="tr-node__delete nodrag" title="Remove from the canvas" onClick={() => ctx.onDeleteNode(id)}>×</button>
        )}
      </div>
      {existing && idSlot && (
        <div className="tr-node__id">
          <IdField
            iri={ctx.iris.get(id)}
            mode="existing"
            origin={existing.origin}
            embedded={false}
            candidates={catalog.candidates(className)}
            onPick={r => ctx.onPickExisting(id, r)}
            onAuto={() => ctx.onMakeAuto(id)}
          />
        </div>
      )}
      <ReadOnlyFields
        schema={schema}
        catalog={catalog}
        className={className}
        values={values}
        refs={refs}
        parts={parts}
        skip={new Set([idSlot, 'title', ...partSlots])}
      />
      {partSlots.length > 0 && (
        <div className="tr-node__links">
          {partSlots.map(name => (
            <div key={name} className="tr-link tr-link--object tr-link--locked">
              <span className="tr-kind tr-kind--object">{KIND_ICON.object}</span>
              <span className="tr-link__name">{name}</span>
              <span className="tr-link__count">{myEdges.filter(e => e.sourceHandle === name).length}</span>
              <Handle type="source" position={Position.Right} id={name} isConnectable={false} className="tr-handle tr-handle--out tr-handle--object" />
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export function ClassNode(props) {
  const ctx = useTrainer();
  if (props.data.existing || props.data.lockedBy) return <LockedNode {...props} ctx={ctx} />;
  return <EditableNode {...props} ctx={ctx} />;
}

function EditableNode({ id, data, selected, ctx }) {
  const { schema, pattern, catalog } = ctx;
  const { updateNodeData } = useReactFlow();
  const updateNodeInternals = useUpdateNodeInternals();
  const { className, values = {}, shown = [] } = data;
  const info = schema.cls(className);

  const myEdges = ctx.edgesBySource.get(id) ?? [];
  const linkedSlots = new Set(myEdges.map(e => e.sourceHandle));
  const idSlot = schema.identifierOf(className);

  const { fields, links, hidden } = useMemo(() => {
    const all = schema.slotsOf(className).filter(s => !s.designates_type && s.name !== idSlot);
    const allowed = allowedSlots(pattern, schema, className).filter(s => s.name !== idSlot);
    const visibleNames = new Set([
      ...shown,
      ...all.filter(s => s.required).map(s => s.name),
      ...linkedSlots,
      ...Object.keys(values).filter(k => !isEmpty(values[k])),
    ]);
    const visible = orderSlots(all.filter(s => visibleNames.has(s.name)), shown);
    return {
      fields: visible.filter(s => !isLinkSlot(s)),
      links: visible.filter(isLinkSlot),
      hidden: allowed.filter(s => !visibleNames.has(s.name)),
    };
  }, [schema, pattern, className, shown, values, [...linkedSlots].join('|'), idSlot]); // eslint-disable-line react-hooks/exhaustive-deps

  const linkKey = links.map(s => s.name).join('|');
  useLayoutEffect(() => { updateNodeInternals(id); }, [id, linkKey, fields.length, updateNodeInternals]);

  if (!info) return <div className="tr-node tr-node--error">Unknown class: {className}</div>;

  const setValue = (slotName, v) => updateNodeData(id, { values: { ...values, [slotName]: v } });
  const showSlot = slotName => updateNodeData(id, { shown: [...shown.filter(n => n !== slotName), slotName] });
  const hideSlot = slot => {
    const nextValues = { ...values };
    delete nextValues[slot.name];
    updateNodeData(id, { shown: shown.filter(n => n !== slot.name), values: nextValues });
    if (isLinkSlot(slot)) ctx.onRemoveSlotEdges(id, slot.name);
  };

  const missing = new Set([
    ...fields.filter(s => s.required && isEmpty(values[s.name])).map(s => s.name),
    ...links.filter(s => s.required && !linkedSlots.has(s.name)).map(s => s.name),
  ]);

  const isActiveSource = ctx.activeHandle?.nodeId === id;
  const isCompatible = !isActiveSource && ctx.compatibleNodeIds.has(id);
  const isIncompatible = !!ctx.activeHandle && !isActiveSource && !isCompatible;
  const referencedOnly = ctx.referencedIds.has(id) && !ctx.embeddedIds.has(id);
  const embedded = ctx.embeddedIds.has(id);
  const mode = data.idMode ?? 'given';

  const title = Array.isArray(values.title) ? values.title[0] : values.title;

  return (
    <div className={[
      'tr-node',
      selected ? 'tr-node--selected' : '',
      isActiveSource ? 'tr-node--active-source' : '',
      isCompatible ? 'tr-node--compatible' : '',
      isIncompatible ? 'tr-node--incompatible' : '',
      embedded ? 'tr-node--embedded' : '',
    ].filter(Boolean).join(' ')}>

      <div className="tr-node__header" title={info.description}>
        <Handle type="target" position={Position.Left} className="tr-handle tr-handle--in" />
        <div className="tr-node__titles">
          <span className="tr-node__class">{className}</span>
          {title && <span className="tr-node__subtitle">{title}</span>}
        </div>
        {referencedOnly && <span className="tr-node__tag" title="Other records point to this one by its IRI (dashed links). It is a record of its own.">by IRI</span>}
        {embedded && <span className="tr-node__tag tr-node__tag--inline" title="This node is written inside the record that links to it (solid link): a part of that record.">inlined</span>}
        {missing.size > 0 && <span className="tr-node__badge" title={`${missing.size} required slot(s) empty`}>{missing.size}</span>}
        <button className="tr-node__delete nodrag" title="Delete node" onClick={() => ctx.onDeleteNode(id)}>×</button>
      </div>

      {idSlot && (
        <div className="tr-node__id">
          <IdField
            iri={ctx.iris.get(id)}
            mode={mode}
            embedded={embedded}
            candidates={catalog.candidates(className)}
            onPick={r => ctx.onPickExisting(id, r)}
            onAuto={() => ctx.onMakeAuto(id)}
          />
        </div>
      )}

      {fields.length > 0 && (
        <div className="tr-node__fields">
          {fields.map(s => (
            <div key={s.name} className={`tr-field tr-field--${s.kind}`}>
              <div className="tr-field__head">
                <span className={`tr-kind tr-kind--${s.kind}`} title={KIND_LABEL[s.kind]}>{KIND_ICON[s.kind]}</span>
                <label className="tr-field__label" title={`${s.description}\n\nRange: ${s.range}${s.multivalued ? ' (list)' : ''}`}>
                  {s.name}{s.required && <span className="tr-req">*</span>}
                </label>
                {!s.required && (
                  <button className="tr-field__remove nodrag" title="Remove this field" onClick={() => hideSlot(s)}>×</button>
                )}
              </div>
              <FieldControl
                schema={schema}
                catalog={catalog}
                className={className}
                slot={s}
                value={values[s.name]}
                onChange={v => setValue(s.name, v)}
                invalid={missing.has(s.name)}
              />
            </div>
          ))}
        </div>
      )}

      {links.length > 0 && (
        <div className="tr-node__links">
          {links.map(s => {
            const targets = myEdges.filter(e => e.sourceHandle === s.name);
            const active = isActiveSource && ctx.activeHandle?.handleId === s.name;
            return (
              <div
                key={s.name}
                className={[
                  'tr-link', `tr-link--${s.kind}`,
                  active ? 'tr-link--active' : '',
                  missing.has(s.name) ? 'tr-link--invalid' : '',
                ].filter(Boolean).join(' ')}
                title={`${s.description}\n\n${KIND_LABEL[s.kind]} → ${s.range}${s.multivalued ? ' (list)' : ''}\nClick to connect.`}
                onClick={e => { e.stopPropagation(); ctx.onSlotClick(id, s.name); }}
              >
                <span className={`tr-kind tr-kind--${s.kind}`}>{KIND_ICON[s.kind]}</span>
                <span className="tr-link__name">{s.name}{s.required && <span className="tr-req">*</span>}</span>
                <span className="tr-link__count">
                  {targets.length ? `${targets.length}${s.multivalued ? '' : '/1'}` : s.range}
                </span>
                {!s.required && (
                  <button
                    className="tr-field__remove nodrag"
                    title="Remove this link slot and its links"
                    onClick={e => { e.stopPropagation(); hideSlot(s); }}
                  >×</button>
                )}
                <Handle type="source" position={Position.Right} id={s.name} className={`tr-handle tr-handle--out tr-handle--${s.kind}`} />
              </div>
            );
          })}
        </div>
      )}

      <div className="tr-node__footer">
        <AddFieldMenu options={hidden} onPick={showSlot} />
      </div>
    </div>
  );
}
