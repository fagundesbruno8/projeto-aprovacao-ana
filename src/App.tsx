import { useEffect, useState } from 'react';
import { Loading, Notice } from './components/ui';
import { diffDays, fmtMinutes } from './domain/dates';
import { useHashRoute, useLive, useToday } from './hooks';
import Agenda from './pages/Agenda';
import Dashboard from './pages/Dashboard';
import DataPage from './pages/Data';
import Docs from './pages/Docs';
import Edital from './pages/Edital';
import Library from './pages/Library';
import Mocks from './pages/Mocks';
import Professor from './pages/Professor';
import Questions from './pages/Questions';
import ReviewPage from './pages/Review';
import Study from './pages/Study';
import SettingsPage from './pages/Settings';
import { db } from './storage/db';
import { autoSubmitExpired, generatePlan } from './storage/actions';
import { seedIfNeeded } from './storage/seed';

const NAV: [string, string, string][] = [
  ['inicio', 'Início', '⌂'],
  ['agenda', 'Agenda', '◷'],
  ['edital', 'Edital', '☰'],
  ['biblioteca', 'Biblioteca', '❏'],
  ['questoes', 'Questões', '?'],
  ['simulados', 'Simulados', '⧗'],
  ['revisao', 'Revisão e erros', '↻'],
  ['professor', 'Professor IA', '✎'],
  ['documentos', 'Documentação', '✓'],
  ['configuracoes', 'Configurações', '⚙'],
  ['dados', 'Dados e backup', '⇅'],
];

export default function App() {
  const [ready, setReady] = useState(false);
  const [err, setErr] = useState<string | null>(null);
  const [route, go] = useHashRoute();
  const today = useToday();
  const settings = useLive(() => db.settings.get('main'), [ready]);
  const overdue = useLive(async () => (await db.tasks.where('date').below(today).toArray()).filter((t) => t.status === 'planned'), [today, ready]);
  const [navOpen, setNavOpen] = useState(false);

  useEffect(() => {
    (async () => {
      try {
        await seedIfNeeded(db);
        await autoSubmitExpired(db);
        // replanejamento semanal automático (só redistribui o futuro)
        const s = await db.settings.get('main');
        const last = (await db.meta.get('lastPlan'))?.value as { at: string } | undefined;
        if (s?.onboarded && last && diffDays(last.at.slice(0, 10), today) >= 7) await generatePlan(db, today, 'replanejamento semanal automático');
        setReady(true);
      } catch (e) {
        setErr((e as Error).message);
      }
    })();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useEffect(() => {
    const t = settings?.theme ?? 'auto';
    if (t === 'auto') delete document.documentElement.dataset.theme;
    else document.documentElement.dataset.theme = t;
  }, [settings?.theme]);

  useEffect(() => setNavOpen(false), [route]);

  if (err)
    return (
      <main className="boot">
        <Notice tone="bad">
          Não foi possível abrir o banco local: {err}. Verifique se o navegador permite armazenamento (janela anônima pode bloquear) e recarregue.
        </Notice>
      </main>
    );
  if (!ready || !settings) return <main className="boot"><Loading /></main>;
  if (!settings.onboarded) return <main className="boot wide"><SettingsPage onboarding onDone={() => go('inicio')} /></main>;

  const page = route.split('/')[0];
  const overdueMin = (overdue ?? []).reduce((a, t) => a + t.plannedMinutes, 0);
  return (
    <div className="shell">
      <a className="skip" href="#conteudo">Pular para o conteúdo</a>
      <aside className={`side ${navOpen ? 'open' : ''}`}>
        <div className="brand">
          <span className="logo" aria-hidden>A</span>
          <div>
            <strong>Projeto Aprovação</strong>
            <small>Ana · IMA 2027</small>
          </div>
        </div>
        <nav aria-label="Principal">
          {NAV.map(([k, l, i]) => (
            <a key={k} href={`#/${k}`} aria-current={page === k ? 'page' : undefined}>
              <span aria-hidden className="ico">{i}</span>{l}
            </a>
          ))}
        </nav>
        <p className="side-foot">Dados salvos só neste navegador. Faça backup em <a href="#/dados">Dados</a>.</p>
      </aside>
      <div className="main">
        <header className="top">
          <button className="menu-btn" aria-label="Abrir menu" aria-expanded={navOpen} onClick={() => setNavOpen(!navOpen)}>☰</button>
          <span className="muted">Prova em <b>{Math.max(0, diffDays(today, settings.examDate))}</b> dias</span>
        </header>
        {overdueMin >= 120 && page !== 'agenda' && (
          <Notice tone="warn">
            Há {fmtMinutes(overdueMin)} de tarefas atrasadas. <a href="#/agenda">Replanejar na Agenda</a> redistribui só o futuro, sem apagar o histórico.
          </Notice>
        )}
        <main id="conteudo" tabIndex={-1}>
          {page === 'inicio' && <Dashboard />}
          {page === 'estudar' && <Study route={route} />}
          {page === 'agenda' && <Agenda />}
          {page === 'edital' && <Edital />}
          {page === 'biblioteca' && <Library route={route} />}
          {page === 'questoes' && <Questions route={route} />}
          {page === 'simulados' && <Mocks />}
          {page === 'revisao' && <ReviewPage />}
          {page === 'professor' && <Professor route={route} />}
          {page === 'documentos' && <Docs />}
          {page === 'configuracoes' && <SettingsPage />}
          {page === 'dados' && <DataPage />}
          {!NAV.some(([k]) => k === page) && page !== 'estudar' && <Notice tone="warn">Página não encontrada. <a href="#/inicio">Voltar ao início</a>.</Notice>}
        </main>
      </div>
    </div>
  );
}
