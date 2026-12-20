/** Authored category text may outlive a brand feed. Keep its label, but only link to published brand routes. */
export function keepPublishedBrandLinks(html: string, published: ReadonlySet<string>): string {
  if (!html.includes('/znacka/')) return html;
  return html.replace(/<a\b([^<>]*)>([\s\S]*?)<\/a\s*>/gi, (anchor: string, attributes: string, label: string) => {
    const slug = attributes.match(/\shref\s*=\s*(["'])(?:https:\/\/sporteka\.cz)?\/znacka\/([a-z0-9-]+)\/?(?:[?#][^"'<>]*)?\1/i)?.[2];
    return slug && !published.has(slug) ? label : anchor;
  });
}
