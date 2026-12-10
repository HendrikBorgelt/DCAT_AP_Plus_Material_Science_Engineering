/**
 * Entry point of the trainer bundle (docs/training/app/trainer.js).
 *
 * docs/js/trainer-loader.js imports this module on pages that contain
 *
 *     <div class="dpmse-trainer" data-pattern="<pattern id>" markdown>
 *       ...task text in Markdown...
 *     </div>
 *
 * and calls mount() for each such element. The rendered task text moves into the side panel of
 * the workspace. With Material's instant navigation, pages are swapped without a reload, so the
 * loader also calls unmountDetached() to free the workspaces of pages that are gone.
 */
import { createRoot } from 'react-dom/client';
import { ReactFlowProvider } from '@xyflow/react';
import '@xyflow/react/dist/style.css';
import './trainer.css';
import { TrainerApp } from './TrainerApp';
import { loadSchema } from './schema/model';
import { loadPatternFile, normalizePattern } from './pattern';
import { loadCatalog } from './catalog';

const APP_URL = new URL(/* @vite-ignore */ './', import.meta.url);
const SCHEMA_URL = new URL('../schema/dp_mse.json', APP_URL);
const CATALOG_URL = new URL('../schema/catalog.json', APP_URL);
const patternUrl = id => new URL(`../patterns/${encodeURIComponent(id)}.yaml`, APP_URL);

const roots = new Map(); // host element → React root

function Message({ children, error }) {
  return <div className={`dpmse-tr tr-message${error ? ' tr-message--error' : ''}`}>{children}</div>;
}

export async function mount(host) {
  if (roots.has(host)) return;
  const patternId = host.dataset.pattern;
  const taskHtml = host.innerHTML.trim();
  host.innerHTML = '';
  host.classList.add('dpmse-trainer--mounted');
  const root = createRoot(host);
  roots.set(host, root);
  root.render(<Message>Loading the workspace…</Message>);
  try {
    if (!patternId) throw new Error('The element has no data-pattern attribute.');
    const [schema, rawPattern, catalogRaw] = await Promise.all([
      loadSchema(SCHEMA_URL),
      loadPatternFile(patternUrl(patternId)),
      loadCatalog(CATALOG_URL),
    ]);
    if (!roots.has(host)) return; // page left while loading
    const pattern = normalizePattern(rawPattern, schema);
    root.render(
      <ReactFlowProvider>
        <TrainerApp schema={schema} pattern={pattern} catalogRaw={catalogRaw} taskHtml={taskHtml} host={host} />
      </ReactFlowProvider>,
    );
  } catch (err) {
    root.render(<Message error>The workspace could not be started: {String(err.message ?? err)}</Message>);
  }
}

export function unmountDetached() {
  for (const [host, root] of roots) {
    if (!host.isConnected) {
      root.unmount();
      roots.delete(host);
    }
  }
}
