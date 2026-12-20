/** A landing's preset defines its identity. Query-string filters may only narrow it. */
export function facetFilters(preset: URLSearchParams, query: URLSearchParams) {
  const user = new URLSearchParams();
  const merged = new URLSearchParams(preset);
  for (const [key, value] of query) {
    if (preset.has(key)) continue;
    user.append(key, value);
    merged.append(key, value);
  }
  return { user, merged };
}
