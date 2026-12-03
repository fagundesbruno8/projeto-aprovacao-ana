import type { ReactNode } from 'react';

/** Texto de IA exibido com segurança: só **negrito** e quebras de linha; nunca HTML. */
export default function Rich({ text }: { text: string }) {
  const out: ReactNode[] = [];
  text.split(/(\*\*[^*]+\*\*)/g).forEach((part, i) => {
    if (part.startsWith('**') && part.endsWith('**') && part.length > 4) out.push(<strong key={i}>{part.slice(2, -2)}</strong>);
    else out.push(part.replace(/^#{1,6}\s+/gm, ''));
  });
  return <div className="plain">{out}</div>;
}
