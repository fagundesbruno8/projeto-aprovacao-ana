import { useState } from 'react';
import TaskCard from '../components/TaskCard';
import TutorChat from '../components/TutorChat';
import Video from '../components/Video';
import { Badge, Card, Empty, Loading, MindMap, Notice, PlainText, ValBadge } from '../components/ui';
import { fmtDate } from '../domain/dates';
import type { StudyTask } from '../domain/types';
import { useLive } from '../hooks';
import { guideSlice } from '../services/guides';
import { audit, toggleGuideItem } from '../storage/actions';
import { db, nowISO, uid } from '../storage/db';
import { Solver } from './Questions';
import ReviewPage from './Review';

/** Lista de itens do roteiro de uma tarefa (vídeos, leituras, material, prática, resumo). */
export function guideItems(task: StudyTask) {
  const g = guideSlice(task.topicId, task.part, task.parts);
  const items: { key: string; kind: 'video' | 'leitura' | 'pratica' | 'resumo' | 'teoria'; label: string; minutes?: number }[] = [];
  const studying = task.type === 'estudo';
  const practicing = task.type === 'questoes' || task.type === 'diagnostico';
  if (studying) items.push({ key: 'm', kind: 'teoria', label: 'Ler a teoria do tópico (aqui no app)' });
  if (studying || practicing) {
    (studying ? g.videos : g.videos.slice(0, 1)).forEach((v) => items.push({ key: `v:${v.id}`, kind: 'video', label: v.title, minutes: v.minutes }));
  }
  if (studying) g.readings.forEach((r, i) => items.push({ key: `r:${i}`, kind: 'leitura', label: r.title.includes(r.locator) ? r.title : `${r.title} — ${r.locator}` }));
  if (studying || practicing) items.push({ key: 'q', kind: 'pratica', label: studying ? 'Resolver as questões do tópico' : 'Resolver questões e classificar os erros' });
  if (studying && (task.part ?? 1) === (task.parts ?? 1)) items.push({ key: 's', kind: 'resumo', label: 'Escrever o resumo de memória do tópico' });
  return items;
}

const ICON = { video: '▶', leitura: '📖', pratica: '✎', resumo: '✍', teoria: '📘' };

export function GuideChecklist({ task }: { task: StudyTask }) {
  const items = guideItems(task);
  if (!items.length) return null;
  return (
    <ul className="guide-list">
      {items.map((it) => (
        <li key={it.key}>
          <label className="guide-item">
            <input type="checkbox" checked={!!task.checklist?.[it.key]} onChange={() => toggleGuideItem(db, task.id, it.key)} />
            <span><span aria-hidden>{ICON[it.kind]} </span>{it.label}{it.minutes ? <span className="muted"> · {it.minutes} min</span> : null}</span>
          </label>
        </li>
      ))}
    </ul>
  );
}

export default function Study({ route }: { route: string }) {
  const taskId = route.split('/')[1];
  const task = useLive(() => db.tasks.get(taskId), [taskId]);
  const topic = useLive(async () => (task?.topicId ? db.topics.get(task.topicId) : undefined), [task?.topicId]);
  const subject = useLive(async () => (task?.subjectId ? db.subjects.get(task.subjectId) : undefined), [task?.subjectId]);
  const subs = useLive(async () => (task?.topicId ? db.topics.where('parentId').equals(task.topicId).toArray() : []), [task?.topicId]);
  const mats = useLive(async () => (task?.topicId ? db.materials.where('topicId').equals(task.topicId).toArray() : []), [task?.topicId]);
  const pool = useLive(async () => {
    if (!task) return [];
    const qs = await db.questions.toArray();
    return qs.filter((q) => q.validation !== 'rejected' && (task.topicId ? q.topicIds.includes(task.topicId) : q.subjectId === task.subjectId));
  }, [task?.topicId, task?.subjectId]);
  const topics = useLive(() => db.topics.filter((t) => !t.parentId).toArray());
  const subjects = useLive(() => db.subjects.toArray());
  const [summary, setSummary] = useState('');
  const [saved, setSaved] = useState(false);
  if (task === undefined || !topics || !subjects || !pool || !mats) return <Loading />;
  if (!task) return <Notice tone="warn">Tarefa não encontrada (pode ter sido replanejada). <a href="#/inicio">Voltar ao início</a>.</Notice>;

  const g = guideSlice(task.topicId, task.part, task.parts);
  const lastPart = (task.part ?? 1) === (task.parts ?? 1);
  const done = (k: string) => !!task.checklist?.[k];
  const check = (k: string) => (
    <label className="row gap small check-done"><input type="checkbox" checked={done(k)} onChange={() => toggleGuideItem(db, task.id, k)} /> feito</label>
  );
  const items = guideItems(task);
  const progress = items.filter((i) => done(i.key)).length;

  if (task.type === 'revisao' || task.type === 'erros') {
    return (
      <div className="stack">
        <a href="#/inicio" className="small">← Voltar para hoje</a>
        <TaskCard task={task} hideLink />
        <ReviewPage />
      </div>
    );
  }
  if (task.type === 'simulado') {
    return (
      <div className="stack">
        <a href="#/inicio" className="small">← Voltar para hoje</a>
        <TaskCard task={task} hideLink />
        <Notice tone="info">Hoje é dia de simulado. Abra <a href="#/simulados">Simulados</a>, escolha o modo prova e resolva sem consultar nada. Depois corrija e classifique os erros.</Notice>
      </div>
    );
  }

  return (
    <div className="stack">
      <a href="#/inicio" className="small">← Voltar para hoje</a>
      <div className="page-h">
        <div>
          <div className="muted small">{fmtDate(task.date, true)} · {subject?.name}</div>
          <h1>{topic?.title ?? task.title}</h1>
          {items.length > 0 && <p className="muted">Roteiro: {progress} de {items.length} passos feitos.</p>}
        </div>
      </div>
      <TaskCard task={task} hideLink />
      {g.tip && <Notice tone="info"><b>Dica do professor:</b> {g.tip}</Notice>}
      {task.parts && task.parts > 1 && <Notice tone="info">Este tópico é grande e foi dividido em {task.parts} sessões. Hoje é a <b>parte {task.part}</b>: os vídeos e leituras abaixo são só os desta parte.</Notice>}

      {topic && (
        <Card title="O que o edital pede">
          <div className="official">{topic.officialText}</div>
          {subs && subs.length > 1 && <details className="small"><summary>Ver em itens ({subs.length})</summary><ul>{subs.map((s) => <li key={s.id}>{s.officialText}</li>)}</ul></details>}
          <p className="small muted">{topic.locator} do Edital 001/2026.</p>
        </Card>
      )}

      {task.type === 'estudo' && (
        <>
          {mats.length > 0 && (
            <Card title={<>📘 Teoria e resumos do tópico {check('m')}</>}>
              {mats.map((m) => (
                <details key={m.id} className="mat" open={m.kind === 'teoria'}>
                  <summary><b>{m.title}</b> <ValBadge v={m.validation} /></summary>
                  {m.kind === 'mapa' ? <MindMap text={m.body} /> : <PlainText text={m.body} />}
                </details>
              ))}
            </Card>
          )}

          <Card title={<>▶ Assista às aulas <span className="muted small">({g.videos.length})</span></>}>
            {g.videos.length === 0 ? <p className="muted small">Ainda não há vídeo selecionado para este tópico. Use o material abaixo e o professor IA.</p> : (
              <div className="grid two">
                {g.videos.map((v) => <div key={v.id}><Video v={v} />{v.minutes > task.plannedMinutes && <p className="small muted">Aula mais longa que a sessão: assista em 1,5× ou continue amanhã de onde parou.</p>}{check(`v:${v.id}`)}</div>)}
              </div>
            )}
          </Card>

          <Card title={<>📖 Leia na fonte oficial <span className="muted small">({g.readings.length})</span></>}>
            {g.readings.length === 0 ? <p className="muted small">Este tópico não depende de lei. Estude pelo vídeo, pelo material e pelas questões.</p> : (
              <ul className="reading-list">
                {g.readings.map((r, i) => (
                  <li key={i}>
                    <a href={r.url} target="_blank" rel="noreferrer"><b>{r.title}</b></a> <span className="muted small">— leia: {r.locator}</span>
                    {check(`r:${i}`)}
                  </li>
                ))}
              </ul>
            )}
            {g.readings.length > 0 && <p className="muted small">Abre o texto oficial (Planalto/ALESC) em outra aba, já no artigo indicado quando o site permite. Leia com calma, grife prazos e exceções.</p>}
          </Card>

        </>
      )}

      <Card title={<>✎ Questões do tópico {check('q')}</>}>
        {pool.length === 0 ? (
          <Empty title="Ainda não há questões deste tópico">Peça ao professor IA abaixo: “Me faça 3 questões…”, ou gere um lote em <a href={`#/professor/${task.topicId ?? ''}`}>Professor IA</a>.</Empty>
        ) : (
          <>
            {pool.some((q) => q.validation !== 'validated') && <p className="small"><Badge tone="warn">inclui questões não validadas</Badge> <span className="muted">— contam à parte nas métricas.</span></p>}
            <Solver pool={pool} topics={topics} subjects={subjects} />
          </>
        )}
      </Card>

      {task.type === 'estudo' && task.topicId && lastPart && (
        <Card title={<>✍ Resumo de memória {check('s')}</>}>
          <p className="small muted">Feche o material e escreva com suas palavras o que lembrar. É isso que fixa o conteúdo (ler não é dominar).</p>
          <textarea value={summary} onChange={(e) => { setSummary(e.target.value); setSaved(false); }} style={{ minHeight: 140, fontFamily: 'inherit' }} aria-label="Resumo de memória" />
          <div className="row gap end">
            {saved && <span className="small muted">Salvo na Biblioteca.</span>}
            <button disabled={!summary.trim()} onClick={async () => {
              const now = nowISO();
              await db.materials.put({ id: uid(), topicId: task.topicId!, kind: 'nota', title: `Resumo de memória — ${fmtDate(task.date)}`, body: summary.trim(), sourceRefs: [], validation: 'revisado', origin: 'usuario', createdAt: now, updatedAt: now });
              await audit(db, 'material', task.topicId!, 'resumo de memória', task.title);
              if (!task.checklist?.s) await toggleGuideItem(db, task.id, 's');
              setSaved(true); setSummary('');
            }}>Salvar resumo</button>
          </div>
        </Card>
      )}

      <Card title={'💬 Tire dúvidas com o professor IA'}>
        <TutorChat topicId={task.topicId} />
      </Card>
    </div>
  );
}
