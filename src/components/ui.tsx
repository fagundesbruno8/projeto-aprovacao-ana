import { type ReactNode, useEffect, useRef, useState } from 'react';
import type { ContentValidation, QuestionValidation, Validation } from '../domain/types';

export function Card({ title, actions, children, className = '' }: { title?: ReactNode; actions?: ReactNode; children: ReactNode; className?: string }) {
  return (
    <section className={`card ${className}`}>
      {(title || actions) && (
        <header className="card-h">
          {title && <h2>{title}</h2>}
          {actions && <div className="row gap">{actions}</div>}
        </header>
      )}
      {children}
    </section>
  );
}

export function Empty({ title, children }: { title: string; children?: ReactNode }) {
  return (
    <div className="empty">
      <strong>{title}</strong>
      {children && <div className="muted">{children}</div>}
    </div>
  );
}

export function Loading() {
  return <div className="loading" role="status">Carregando…</div>;
}

type Tone = 'ok' | 'warn' | 'bad' | 'info' | 'neutral';
export function Badge({ tone = 'neutral', children, title }: { tone?: Tone; children: ReactNode; title?: string }) {
  return <span className={`badge ${tone}`} title={title}>{children}</span>;
}

const VAL: Record<string, [Tone, string]> = {
  validated: ['ok', 'validado'], pending: ['warn', 'não validado'], conflict: ['bad', 'conflito'], reviewed: ['info', 'revisado'],
  rejected: ['bad', 'rejeitado'], rascunho: ['warn', 'rascunho'], revisado: ['info', 'revisado'], validado: ['ok', 'validado'],
};
export function ValBadge({ v }: { v: Validation | QuestionValidation | ContentValidation }) {
  const [tone, label] = VAL[v] ?? ['neutral', v];
  return <Badge tone={tone}>{label}</Badge>;
}

export const ORIGIN_LABEL: Record<string, string> = { real: 'prova real', adaptada: 'adaptada', ai_original: 'inédita (IA)', usuario: 'própria', oficial: 'oficial' };

export function Modal({ open, title, onClose, children, footer }: { open: boolean; title: string; onClose: () => void; children: ReactNode; footer?: ReactNode }) {
  const ref = useRef<HTMLDialogElement>(null);
  useEffect(() => {
    const d = ref.current;
    if (!d) return;
    if (open && !d.open) d.showModal();
    if (!open && d.open) d.close();
  }, [open]);
  return (
    <dialog ref={ref} className="modal" onClose={onClose} aria-labelledby="modal-title">
      <h2 id="modal-title">{title}</h2>
      <div className="modal-body">{children}</div>
      <div className="row gap end">{footer ?? <button onClick={onClose}>Fechar</button>}</div>
    </dialog>
  );
}

/** Botão que pede confirmação antes de uma ação destrutiva. */
export function ConfirmButton({ label, message, confirmLabel = 'Confirmar', onConfirm, className = 'danger', typeToConfirm, disabled }: {
  label: ReactNode; message: ReactNode; confirmLabel?: string; onConfirm: () => void | Promise<void>; className?: string; typeToConfirm?: string; disabled?: boolean;
}) {
  const [open, setOpen] = useState(false);
  const [typed, setTyped] = useState('');
  const ok = !typeToConfirm || typed.trim().toUpperCase() === typeToConfirm;
  return (
    <>
      <button className={className} onClick={() => setOpen(true)} disabled={disabled}>{label}</button>
      <Modal open={open} title="Confirmar ação" onClose={() => setOpen(false)} footer={
        <>
          <button onClick={() => setOpen(false)}>Cancelar</button>
          <button className="danger" disabled={!ok} onClick={async () => { await onConfirm(); setOpen(false); setTyped(''); }}>{confirmLabel}</button>
        </>
      }>
        <div>{message}</div>
        {typeToConfirm && (
          <label className="field">Digite <b>{typeToConfirm}</b> para confirmar
            <input value={typed} onChange={(e) => setTyped(e.target.value)} autoFocus />
          </label>
        )}
      </Modal>
    </>
  );
}

export function Notice({ tone = 'info', children }: { tone?: Tone; children: ReactNode }) {
  return <div className={`notice ${tone}`} role={tone === 'bad' ? 'alert' : undefined}>{children}</div>;
}

export function Progress({ value, max, label }: { value: number; max: number; label: string }) {
  const p = max ? Math.min(100, (value / max) * 100) : 0;
  return (
    <div className="progress" role="progressbar" aria-label={label} aria-valuenow={value} aria-valuemin={0} aria-valuemax={max}>
      <div style={{ width: `${p}%` }} />
    </div>
  );
}

export function Tabs<T extends string>({ value, onChange, items }: { value: T; onChange: (v: T) => void; items: [T, string][] }) {
  return (
    <div className="tabs" role="tablist">
      {items.map(([k, l]) => (
        <button key={k} role="tab" aria-selected={value === k} className={value === k ? 'on' : ''} onClick={() => onChange(k)}>{l}</button>
      ))}
    </div>
  );
}

/** Texto multilinha exibido como texto puro (nunca HTML). */
export function PlainText({ text }: { text: string }) {
  return <div className="plain">{text}</div>;
}

/** Mapa mental em texto indentado (2 espaços por nível) → árvore. */
export function MindMap({ text }: { text: string }) {
  interface Node { label: string; children: Node[] }
  const root: Node = { label: '', children: [] };
  const stack: { level: number; node: Node }[] = [{ level: -1, node: root }];
  for (const line of text.split('\n')) {
    if (!line.trim()) continue;
    const level = Math.floor((line.match(/^ */)![0].length) / 2);
    const node = { label: line.trim(), children: [] };
    while (stack.length > 1 && stack[stack.length - 1].level >= level) stack.pop();
    stack[stack.length - 1].node.children.push(node);
    stack.push({ level, node });
  }
  const render = (ns: Node[]): ReactNode => (
    <ul>{ns.map((n, i) => <li key={i}><span>{n.label}</span>{n.children.length > 0 && render(n.children)}</li>)}</ul>
  );
  return <div className="mindmap">{render(root.children)}</div>;
}
