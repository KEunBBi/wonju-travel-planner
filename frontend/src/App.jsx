import { useCallback, useEffect, useRef, useState } from 'react'
import { getCategories, getPlaces, getRegions } from './api'
import { CATEGORY_STYLE, DEFAULT_REGION, SORTS } from './constants'
import MapView from './MapView'
import PlaceCard from './PlaceCard'

export default function App() {
  const [regions, setRegions] = useState([])
  const [categories, setCategories] = useState([])
  const [region, setRegion] = useState(DEFAULT_REGION)
  const [category, setCategory] = useState('') // '' = 전체
  const [sort, setSort] = useState('recommend')
  const [places, setPlaces] = useState([])
  const [status, setStatus] = useState('loading') // loading | ok | error
  const [selectedId, setSelectedId] = useState(null)
  const cardRefs = useRef({})

  // 권역·카테고리 목록 (처음 한 번)
  useEffect(() => {
    Promise.all([getRegions(), getCategories()])
      .then(([r, c]) => {
        setRegions(r)
        setCategories(c)
      })
      .catch(() => setStatus('error'))
  }, [])

  // 조건이 바뀔 때마다 장소 다시 조회
  useEffect(() => {
    let stale = false
    setStatus('loading')
    setSelectedId(null)
    getPlaces({ region, category, sort, limit: 20 })
      .then((rows) => {
        if (stale) return
        setPlaces(rows)
        setStatus('ok')
      })
      .catch(() => !stale && setStatus('error'))
    return () => {
      stale = true
    }
  }, [region, category, sort])

  // 선택된 카드가 보이도록 스크롤
  useEffect(() => {
    cardRefs.current[selectedId]?.scrollIntoView({ block: 'nearest', behavior: 'smooth' })
  }, [selectedId])

  const handleSelect = useCallback((id) => setSelectedId(id), [])
  const center = regions.find((r) => r.code === region)
  const categoryName = Object.fromEntries(categories.map((c) => [c.code, c.name]))

  return (
    <div className="app">
      <aside className="panel">
        <div className="filter-bar">
          <header>
            <h1>🧭 원주 여행플래너</h1>
            <p>권역과 테마를 고르면 가까운 곳부터 추천해요</p>
          </header>

          <section>
            <h2>어디 근처?</h2>
            <div className="chips">
            {regions.map((r) => (
              <button key={r.code} className={r.code === region ? 'on' : ''} onClick={() => setRegion(r.code)}>
                {r.name}
              </button>
            ))}
          </div>
          </section>

          <section>
            <h2>무엇을?</h2>
            <div className="chips">
            <button className={category === '' ? 'on' : ''} onClick={() => setCategory('')}>
              전체
            </button>
            {categories.map((c) => (
              <button key={c.code} className={c.code === category ? 'on' : ''} onClick={() => setCategory(c.code)}>
                {CATEGORY_STYLE[c.code]?.emoji} {c.name}
              </button>
            ))}
          </div>
          </section>

          <nav className="tabs">
            {SORTS.map((s) => (
              <button key={s.code} className={s.code === sort ? 'on' : ''} onClick={() => setSort(s.code)}>
                {s.name}
              </button>
            ))}
          </nav>
        </div>

        <div className="results">
          {status === 'loading' && <p className="empty">불러오는 중…</p>}
          {status === 'error' && <p className="empty">서버에 연결할 수 없어요. 잠시 후 다시 시도해 주세요.</p>}
          {status === 'ok' && places.length === 0 && <p className="empty">조건에 맞는 장소가 없어요</p>}
          {status === 'ok' && places.length > 0 && (
            <ul>
              {places.map((p, i) => (
                <PlaceCard
                  key={p.id}
                  ref={(el) => (cardRefs.current[p.id] = el)}
                  place={p}
                  rank={i + 1}
                  categoryName={categoryName[p.category]}
                  active={p.id === selectedId}
                  onClick={() => setSelectedId(p.id)}
                />
              ))}
            </ul>
          )}
        </div>
      </aside>

      <main className="map-area">
        <MapView center={center} places={status === 'ok' ? places : []} selectedId={selectedId} onSelect={handleSelect} />
      </main>
    </div>
  )
}
