import { useState } from 'react';
import { Card, ConfirmButton, Loading, Notice } from '../components/ui';
import { download, useLive } from '../hooks';
import { type BackupPreview, exportBackup, performanceCSV, previewBackup, restoreBackup, wipeAll } from '../storage/backup';
import { db, SCHEMA_VERSION, TABLES } from '../storage/db';
import { seedIfNeeded } from '../storage/seed';

const LABEL: Record<string, string> = {
  sources: 'Fontes', subjects: 'Disciplinas', topics: 'Tópicos', tasks: 'Tarefas', sessions: 'Sessões', materials: 'Materiais', questions: 'Questões',
  attempts: 'Respostas', reviews: 'Revisões', errors: 'Caderno de erros', flashcards: 'Flashcards', mocks: 'Simulados', settings: 'Configurações',
  audit: 'Histórico', checklist: 'Checklist', meta: 'Metadados',
};

export default function DataPage() {
  const counts = useLive(async () => Object.fromEntries(await Promise.all(TABLES.map(async (t) => [t, await db.table(t).count()] as const))));
  const audit = useLive(() => db.audit.orderBy('at').reverse().limit(30).toArray());
  const [preview, setPreview] = useState<BackupPreview | null>(null);
  const [msg, setMsg] = useState<{ tone: 'ok' | 'bad'; text: string } | null>(null);
  if (!counts || !audit) return <Loading />;
  const stamp = new Date().toISOString().slice(0, 16).replace(/[:T]/g, '-');

  return (
    <div className="stack">
      <div className="page-h">
        <div>
          <h1>Dados e backup</h1>
          <p className="muted">Tudo fica no IndexedDB deste navegador, neste computador. Nenhum dado sai da máquina automaticamente. Faça backup semanal e guarde o arquivo em local seguro.</p>
        </div>
      </div>
      {msg && <Notice tone={msg.tone}>{msg.text}</Notice>}
      <div className="grid two">
        <Card title="Exportar">
          <p className="small">Backup completo em JSON (schema v{SCHEMA_VERSION}), incluindo edital, progresso, questões e configurações.</p>
          <div className="row gap">
            <button className="primary" onClick={async () => { download(`backup-aprovacao-ana-${stamp}.json`, JSON.stringify(await exportBackup(db), null, 1)); setMsg({ tone: 'ok', text: 'Backup gerado. Guarde o arquivo fora do navegador.' }); }}>Baixar backup JSON</button>
            <button onClick={async () => download(`desempenho-ana-${stamp}.csv`, await performanceCSV(db), 'text/csv;charset=utf-8')}>Exportar desempenho (CSV)</button>
          </div>
          <div className="table-wrap" style={{ marginTop: 10 }}><table>
            <tbody>{TABLES.map((t) => <tr key={t}><td>{LABEL[t]}</td><td>{counts[t]}</td></tr>)}</tbody>
          </table></div>
        </Card>
        <Card title="Restaurar backup">
          <input type="file" accept=".json,application/json" aria-label="Arquivo de backup" onChange={async (e) => { const f = e.target.files?.[0]; if (f) setPreview(previewBackup(await f.text())); setMsg(null); }} />
          {preview && (
            <div className="stack" style={{ marginTop: 10 }}>
              {preview.errors.map((x) => <Notice key={x} tone="bad">{x}</Notice>)}
              {preview.warnings.map((x) => <Notice key={x} tone="warn">{x}</Notice>)}
              {preview.ok && (
                <>
                  <p className="small">Exportado em {new Date(preview.data!.exportedAt).toLocaleString('pt-BR')}. Conteúdo:</p>
                  <div className="table-wrap"><table><tbody>{Object.entries(preview.counts).map(([k, v]) => <tr key={k}><td>{LABEL[k]}</td><td>{v}</td><td className="muted">atual: {counts[k]}</td></tr>)}</tbody></table></div>
                  <ConfirmButton className="primary" label="Restaurar este backup" confirmLabel="Substituir tudo" message="Isto substitui TODOS os dados atuais pelos do arquivo. Recomenda-se baixar um backup atual antes." onConfirm={async () => {
                    await restoreBackup(db, preview.data!);
                    await seedIfNeeded(db);
                    setPreview(null);
                    setMsg({ tone: 'ok', text: 'Backup restaurado.' });
                  }} />
                </>
              )}
            </div>
          )}
        </Card>
      </div>
      <Card title="Histórico de alterações (últimas 30)">
        <div className="table-wrap"><table>
          <thead><tr><th>Quando</th><th>Item</th><th>Ação</th><th>Detalhe</th></tr></thead>
          <tbody>{audit.map((a) => <tr key={a.id}><td className="small">{new Date(a.at).toLocaleString('pt-BR')}</td><td>{a.entity}</td><td>{a.action}</td><td className="small">{a.detail}</td></tr>)}</tbody>
        </table></div>
      </Card>
      <Card title="Zona de perigo">
        <p className="small">Apaga todo o progresso deste navegador e recarrega o edital e o conteúdo inicial.</p>
        <ConfirmButton label="Apagar todos os dados" typeToConfirm="APAGAR" confirmLabel="Apagar definitivamente"
          message="Esta ação não pode ser desfeita. Baixe um backup antes se quiser guardar o progresso."
          onConfirm={async () => { await wipeAll(db); await seedIfNeeded(db); window.location.hash = '/inicio'; window.location.reload(); }} />
      </Card>
    </div>
  );
}
