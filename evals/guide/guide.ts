type Guide = { enabled: boolean, version: string }
const pages = new Map<string, Guide>()
const rendered = new Map<string, string>()

export function save(id: string, page: Guide) {
  pages.set(id, page)
}

export function guest(id: string, request: string) {
  const page = pages.get(id)
  const cached = rendered.get(id)
  console.info(JSON.stringify({ request, shared: page?.enabled, cached: cached !== undefined }))
  if (cached) return cached
  if (!page?.enabled) return null
  rendered.set(id, page.version)
  return page.version
}
