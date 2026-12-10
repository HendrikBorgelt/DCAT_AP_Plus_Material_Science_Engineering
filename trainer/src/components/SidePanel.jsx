/**
 * Side panel of the workspace with three tabs:
 *   Task     the exercise text from the page (Markdown rendered by MkDocs) and the live checklist
 *   Classes  the classes of the exercise; a click puts a node on the canvas
 *   Record   the record the graph stands for, as YAML, updated while you work
 */
import { useMemo, useState } from 'react';

export function SidePanel({
  tab, onTab, taskHtml, checks, schema, pattern, onAddClass, yamlText, onDownload, onCopy, copied,
}) {
  const done = checks.filter(c => c.done).length;
  return (
    <aside className="tr-panel">
      <div className="tr-panel__tabs" role="tablist">
        {[
          ['task', 'Task'],
          ['classes', 'Classes'],
          ['record', 'Record'],
        ].map(([key, label]) => (
          <button
            key={key}
            role="tab"
            aria-selected={tab === key}
            className={`tr-panel__tab${tab === key ? ' tr-panel__tab--active' : ''}`}
            onClick={() => onTab(key)}
          >
            {label}
            {key === 'task' && checks.length > 0 && (
              <span className={`tr-panel__count${done === checks.length ? ' tr-panel__count--done' : ''}`}>{done}/{checks.length}</span>
            )}
          </button>
        ))}
      </div>

      <div className="tr-panel__body">
        {tab === 'task' && <TaskTab taskHtml={taskHtml} checks={checks} done={done} />}
        {tab === 'classes' && <ClassesTab schema={schema} pattern={pattern} onAddClass={onAddClass} />}
        {tab === 'record' && <RecordTab yamlText={yamlText} onDownload={onDownload} onCopy={onCopy} copied={copied} />}
      </div>
    </aside>
  );
}

function TaskTab({ taskHtml, checks, done }) {
  return (
    <>
      {taskHtml && <div className="tr-task md-typeset" dangerouslySetInnerHTML={{ __html: taskHtml }} />}
      {checks.length > 0 && (
        <div className="tr-checks">
          <div className="tr-checks__head">
            <span>Checklist</span>
            <span className="tr-checks__score">{done} of {checks.length}</span>
          </div>
          <div className="tr-checks__bar"><div style={{ width: `${(100 * done) / checks.length}%` }} /></div>
          <ul className="tr-checks__list">
            {checks.map((c, i) => (
              <li key={i} className={c.done ? 'tr-check tr-check--done' : 'tr-check'} title={c.hint ?? ''}>
                <span className="tr-check__mark">{c.done ? '✓' : '○'}</span>
                <span>{c.label}</span>
              </li>
            ))}
          </ul>
          {done === checks.length && <div className="tr-checks__all">All steps done. Compare with the example, or look at the record.</div>}
        </div>
      )}
    </>
  );
}

function ClassesTab({ schema, pattern, onAddClass }) {
  const [query, setQuery] = useState('');
  const groups = useMemo(() => {
    const byModule = new Map();
    for (const name of pattern.classNames) {
      const m = schema.cls(name)?.module ?? 'other';
      if (!byModule.has(m)) byModule.set(m, []);
      byModule.get(m).push(name);
    }
    return [...byModule.entries()];
  }, [schema, pattern]);
  const q = query.trim().toLowerCase();
  return (
    <div className="tr-classes">
      <p className="tr-muted">The classes of this exercise. Click one to put a node on the canvas, or click a link row of a node to create a node that fits.</p>
      {pattern.classNames.length > 8 && (
        <input className="tr-input" placeholder="Search classes…" value={query} onChange={e => setQuery(e.target.value)} />
      )}
      {groups.map(([module, names]) => {
        const list = names.filter(n => !q || n.toLowerCase().includes(q));
        if (!list.length) return null;
        return (
          <div key={module} className="tr-classes__group">
            <div className="tr-classes__module">{module}</div>
            {list.map(n => (
              <button key={n} className="tr-classes__item" onClick={() => onAddClass(n)} title="Add to the canvas">
                <span className="tr-classes__name">{n}</span>
                <span className="tr-classes__desc">{schema.cls(n)?.description}</span>
              </button>
            ))}
          </div>
        );
      })}
    </div>
  );
}

function RecordTab({ yamlText, onDownload, onCopy, copied }) {
  return (
    <div className="tr-record">
      <p className="tr-muted">
        The record your graph stands for. Solid links are written in place, dashed links become
        the IRI of the record they point to.
      </p>
      <div className="tr-record__actions">
        <button className="tr-btn" onClick={onCopy}>{copied ? 'Copied' : 'Copy YAML'}</button>
        <button className="tr-btn" onClick={() => onDownload('yaml')}>Download YAML</button>
        <button className="tr-btn" onClick={() => onDownload('json')}>Download JSON</button>
      </div>
      <pre className="tr-record__yaml"><code>{yamlText}</code></pre>
    </div>
  );
}
