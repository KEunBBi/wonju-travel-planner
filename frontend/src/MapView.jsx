import { useEffect, useRef, useState } from 'react'
import { loadKakaoMap } from './kakao'
import { CATEGORY_STYLE } from './constants'

const WONJU = { lat: 37.342, lng: 127.92 }

// 카카오맵 + 권역 중심 표시 + 장소 마커. 마커 클릭 시 onSelect(id)
export default function MapView({ center, places, selectedId, onSelect }) {
  const boxRef = useRef(null)
  const mapRef = useRef(null)
  const markersRef = useRef([]) // [{ id, el, overlay }]
  const [ready, setReady] = useState(false)
  const [error, setError] = useState(null)

  // 1) 지도 생성 (한 번)
  useEffect(() => {
    loadKakaoMap()
      .then((kakao) => {
        mapRef.current = new kakao.maps.Map(boxRef.current, {
          center: new kakao.maps.LatLng(WONJU.lat, WONJU.lng),
          level: 9,
        })
        setReady(true)
      })
      .catch((e) => setError(e.message))

    const relayout = () => mapRef.current?.relayout()
    window.addEventListener('resize', relayout)
    return () => window.removeEventListener('resize', relayout)
  }, [])

  // 2) 권역 중심·장소가 바뀌면 마커 다시 그림
  useEffect(() => {
    if (!ready) return
    const { kakao } = window
    const map = mapRef.current

    markersRef.current.forEach((m) => m.overlay.setMap(null))
    markersRef.current = []
    const bounds = new kakao.maps.LatLngBounds()

    if (center) {
      const pos = new kakao.maps.LatLng(center.centerLat, center.centerLng)
      const el = document.createElement('div')
      el.className = 'center-pin'
      el.textContent = `${center.name} 중심`
      const overlay = new kakao.maps.CustomOverlay({ position: pos, content: el, yAnchor: 0.5, zIndex: 0 })
      overlay.setMap(map)
      markersRef.current.push({ id: null, el, overlay })
      bounds.extend(pos)
    }

    places.forEach((p) => {
      const pos = new kakao.maps.LatLng(p.lat, p.lng)
      const style = CATEGORY_STYLE[p.category]
      const el = document.createElement('button')
      el.className = 'pin'
      el.style.setProperty('--c', style.color)
      const icon = document.createElement('span')
      icon.textContent = style.emoji
      const label = document.createElement('b')
      label.textContent = p.name
      el.append(icon, label)
      el.onclick = () => onSelect(p.id)

      const overlay = new kakao.maps.CustomOverlay({ position: pos, content: el, yAnchor: 1, zIndex: 1 })
      overlay.setMap(map)
      markersRef.current.push({ id: p.id, el, overlay })
      bounds.extend(pos)
    })

    if (places.length) map.setBounds(bounds, 60, 60, 60, 60)
    else if (center) map.setCenter(new kakao.maps.LatLng(center.centerLat, center.centerLng))
  }, [ready, center, places, onSelect])

  // 3) 선택된 장소 강조 + 이동
  useEffect(() => {
    if (!ready) return
    markersRef.current.forEach(({ id, el, overlay }) => {
      if (id === null) return
      const on = id === selectedId
      el.classList.toggle('active', on)
      overlay.setZIndex(on ? 10 : 1)
      if (on) mapRef.current.panTo(overlay.getPosition())
    })
  }, [ready, selectedId, places])

  return (
    <div className="map-wrap">
      <div ref={boxRef} className="map" />
      {error && (
        <div className="map-error">
          <p>🗺️ 지도를 표시할 수 없어요</p>
          <small>{error}</small>
        </div>
      )}
    </div>
  )
}
