// 서버 호출은 전부 이 파일을 거친다. 명세: docs/api.md
const USE_MOCK = import.meta.env.VITE_USE_MOCK === 'true'

async function getJson(url) {
  const res = await fetch(url)
  if (!res.ok) throw new Error(`${res.status} ${url}`)
  return res.json()
}

export function getRegions() {
  return getJson(USE_MOCK ? '/mock/regions.json' : '/api/regions')
}

export function getCategories() {
  return getJson(USE_MOCK ? '/mock/categories.json' : '/api/categories')
}

export async function getPlaces({ region, category, sort = 'recommend', limit = 20 }) {
  if (USE_MOCK) return mockPlaces({ category, sort, limit })

  const params = new URLSearchParams({ region, sort, limit })
  if (category) params.set('category', category)
  return getJson(`/api/places?${params}`)
}

// mock 모드: mock/places.json(간현권 기준 결과)을 카테고리·정렬만 흉내 낸다
async function mockPlaces({ category, sort, limit }) {
  let rows = await getJson('/mock/places.json')
  if (category) rows = rows.filter((p) => p.category === category)
  if (sort === 'distance') rows = [...rows].sort((a, b) => a.distanceKm - b.distanceKm)
  if (sort === 'popular') rows = [...rows].sort((a, b) => b.ratingCount - a.ratingCount)
  return rows.slice(0, limit)
}
