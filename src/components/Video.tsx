import { useState } from 'react';
import type { GuideVideo } from '../services/guides';

/** Vídeo do YouTube incorporado no app (carrega o player só ao clicar). */
export default function Video({ v }: { v: GuideVideo }) {
  const [play, setPlay] = useState(false);
  return (
    <figure className="video">
      <div className="video-box">
        {play ? (
          <iframe
            src={`https://www.youtube-nocookie.com/embed/${v.id}?autoplay=1&rel=0`}
            title={v.title}
            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
            allowFullScreen
          />
        ) : (
          <button className="video-poster" onClick={() => setPlay(true)} aria-label={`Assistir: ${v.title}`}>
            <img src={`https://i.ytimg.com/vi/${v.id}/hqdefault.jpg`} alt="" loading="lazy" />
            <span className="play" aria-hidden>▶</span>
          </button>
        )}
      </div>
      <figcaption className="small"><b>{v.title}</b><br /><span className="muted">{v.channel} · {v.minutes} min · dica: velocidade 1,25× ou 1,5× no ⚙ do player</span></figcaption>
    </figure>
  );
}
