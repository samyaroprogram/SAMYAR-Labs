const source = document.querySelector<HTMLTextAreaElement>('#source')!;
const preview = document.querySelector<HTMLElement>('#preview')!;

function safeUrl(raw: string): string | null {
  try {
    const url = new URL(raw, window.location.href);
    return url.protocol === 'http:' || url.protocol === 'https:' ? url.href : null;
  } catch { return null; }
}

function inline(text: string, parent: HTMLElement): void {
  const pattern = /(`[^`]+`|\*\*[^*]+\*\*|\*[^*]+\*|\[[^\]]+\]\([^\s)]+\))/g;
  let position = 0;
  for (const match of text.matchAll(pattern)) {
    const token = match[0], index = match.index ?? 0;
    parent.append(document.createTextNode(text.slice(position, index)));
    let node: Node;
    if (token.startsWith('`')) { const code = document.createElement('code'); code.textContent = token.slice(1, -1); node = code; }
    else if (token.startsWith('**')) { const strong = document.createElement('strong'); strong.textContent = token.slice(2, -2); node = strong; }
    else if (token.startsWith('*')) { const em = document.createElement('em'); em.textContent = token.slice(1, -1); node = em; }
    else {
      const parts = /^\[([^\]]+)\]\(([^\s)]+)\)$/.exec(token);
      const url = parts ? safeUrl(parts[2]) : null;
      if (parts && url) { const link = document.createElement('a'); link.textContent = parts[1]; link.href = url; link.target = '_blank'; link.rel = 'noopener noreferrer'; node = link; }
      else node = document.createTextNode(token);
    }
    parent.append(node); position = index + token.length;
  }
  parent.append(document.createTextNode(text.slice(position)));
}

function render(): void {
  preview.replaceChildren();
  let list: HTMLUListElement | null = null;
  for (const line of source.value.split(/\r?\n/)) {
    if (!line.trim()) { list = null; continue; }
    const heading = /^(#{1,3})\s+(.+)$/.exec(line);
    if (heading) { list = null; const element = document.createElement(`h${heading[1].length}`); inline(heading[2], element); preview.append(element); continue; }
    const item = /^\s*[-*]\s+(.+)$/.exec(line);
    if (item) { if (!list) { list = document.createElement('ul'); preview.append(list); } const li = document.createElement('li'); inline(item[1], li); list.append(li); continue; }
    list = null; const paragraph = document.createElement('p'); inline(line, paragraph); preview.append(paragraph);
  }
}

source.addEventListener('input', render);
render();
